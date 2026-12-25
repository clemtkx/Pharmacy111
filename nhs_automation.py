"""Shared Playwright plumbing for the Pharmacy 111 automations."""

import threading

from playwright.sync_api import sync_playwright

BASE_URL = "https://111.nhs.uk"
DEFAULT_TIMEOUT_MS = 30_000
NAVIGATION_TIMEOUT_MS = 60_000

# Order of preference for the installed browser. No browser is bundled with
# the app: it uses the Chrome (or Edge) already on the pharmacy PC.
BROWSER_CHANNELS = ("chrome", "msedge")

# A browser kept open for review must stay referenced from Python. Otherwise
# the Playwright connection is garbage-collected when the automation thread
# finishes, which closes the browser window.
_kept_sessions = []
_kept_lock = threading.Lock()


class AutomationSession:
    """Opens a browser window and closes it again unless kept open."""

    def __init__(self):
        self._playwright = None
        self._browser = None
        self._context = None
        self.page = None
        self._kept = False
        self.channel = None

    def __enter__(self):
        self._playwright = sync_playwright().start()
        errors = []
        for channel in BROWSER_CHANNELS:
            try:
                self._browser = self._playwright.chromium.launch(
                    channel=channel,
                    headless=False,
                    args=["--start-minimized"],
                )
                self.channel = channel
                break
            except Exception as exc:
                errors.append(f"{channel}: {exc}")
        if self._browser is None:
            self._playwright.stop()
            self._playwright = None
            raise RuntimeError(
                "Could not open Google Chrome or Microsoft Edge. "
                "Please make sure one of them is installed.\n" + "\n".join(errors)
            )

        try:
            self._context = self._browser.new_context()
            self._context.set_default_timeout(DEFAULT_TIMEOUT_MS)
            self._context.set_default_navigation_timeout(NAVIGATION_TIMEOUT_MS)
            self.page = self._context.new_page()
        except Exception:
            self.close()
            raise
        return self

    def keep_open(self):
        """Leave the browser window open for staff to review."""
        try:
            self.page.bring_to_front()
        except Exception:
            pass
        with _kept_lock:
            _kept_sessions.append((self._playwright, self._browser, self._context))
        self._kept = True

    def __exit__(self, exc_type, exc, tb):
        if exc_type is not None and not self._kept:
            self._save_error_screenshot()
        if not self._kept:
            self.close()
        return False

    def _save_error_screenshot(self):
        """Save the page where the automation stopped, to help diagnose errors."""
        if self.page is None:
            return
        try:
            from nhs_config import SETTINGS_DIR

            SETTINGS_DIR.mkdir(parents=True, exist_ok=True)
            self.page.screenshot(
                path=str(SETTINGS_DIR / "last_error.png"), full_page=True
            )
        except Exception:
            pass

    def close(self):
        self._kept = False
        context, browser, playwright = self._context, self._browser, self._playwright
        self._context = self._browser = self._playwright = None
        if context is not None:
            try:
                context.close()
            except Exception:
                pass
        if browser is not None:
            try:
                browser.close()
            except Exception:
                pass
        if playwright is not None:
            try:
                playwright.stop()
            except Exception:
                pass


# ==================== PAGE HELPERS ====================

def next_step(page):
    """Click the NHS 'Next' button."""
    page.locator('[data-test-id="next-button"]').click()


def fill_field(page, test_id, value):
    """Fill a field by its data-test-id."""
    page.locator(f'[data-test-id="{test_id}"]').fill(str(value))


def fill_and_continue(page, test_id, value):
    fill_field(page, test_id, value)
    next_step(page)


def choose_sex(page, gender):
    """Select the sex-at-birth radio button and continue."""
    if str(gender).strip().lower().startswith("m"):
        page.locator('[data-test-id="Male-label"]').click()
        page.locator('[data-test-id="Male"]').check()
    else:
        page.locator('[data-test-id="Female-label"]').click()
        page.locator('[data-test-id="Female"]').check()
    next_step(page)


def start_triage(page, pharmacy, age, gender):
    """Open the triage start page, enter postcode, age and sex."""
    postcode = pharmacy.get("postcode") or pharmacy.get("triage_postcode", "")
    current_postcode = "".join(str(postcode).split())
    page.goto(f"{BASE_URL}/Location/TriageStart")
    fill_and_continue(page, "postcode-input", current_postcode)
    fill_and_continue(page, "age-input", str(age))
    choose_sex(page, gender)


# Matches the referral service list and clicks the start-referral button for
# the selected pharmacy. Returns diagnostics so the Python side can explain
# why no safe single match was found.
_FIND_SERVICE_JS = """
(buttons, args) => {
  const expected = args.name.toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  const postcode = args.postcode.toUpperCase().replace(/\\s+/g, '');
  const visible = el => !!(el.getClientRects().length && getComputedStyle(el).visibility === 'visible');
  const norm = text => (text || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
  return buttons.map((el, index) => {
    if (!visible(el)) return {index, visible: false};
    const label = norm(el.innerText || el.value || '');
    const card = el.closest('.nhsuk-card, [data-test-id^="service-details-"], li, article') || el.form;
    if (!card) return {index, visible: true, label, card: false};
    const single = card.querySelectorAll('[data-test-id="start-referral"]').length === 1;
    const codes = (card.innerText.toUpperCase().match(/\\b[A-Z]{1,2}\\d[A-Z\\d]?\\s*\\d[A-Z]{2}\\b/g) || [])
      .map(c => c.replace(/\\s+/g, ''));
    const primary = single
      && (label === expected || label === 'think pharmacy first ' + expected)
      && codes.length === 1 && codes[0] === postcode;
    const fallback = single
      && codes.includes(postcode)
      && norm(card.innerText).includes(expected);
    return {index, visible: true, label, single, codes, primary, fallback};
  });
}
"""


def _pharmacy_name(pharmacy):
    return pharmacy.get("name") or pharmacy.get("pharmacy_name", "")


def _pharmacy_phone(pharmacy):
    return pharmacy.get("phone") or pharmacy.get("contact_phone", "")


def select_pharmacy_service(page, pharmacy, service_id_key=None):
    """Click 'start referral' for the selected pharmacy on the NHS list.

    New pharmacy records are matched by name + postcode. The legacy
    ``service_id_key`` form is kept for the unused older pathway scripts.
    """
    if service_id_key and not pharmacy.get("code"):
        service_id = pharmacy.get(service_id_key, "")
        page.locator(
            f'[data-test-id="service-details-{service_id}"] [data-test-id="start-referral"]'
        ).click()
        return

    buttons = page.locator('[data-test-id="start-referral"]')
    try:
        buttons.first.wait_for(state="visible", timeout=20_000)
    except Exception:
        raise RuntimeError(
            f"No pharmacy services are shown on the NHS 111 page. "
            f"{pharmacy['name']} may be closed or not offering referrals right now."
        )

    details = buttons.evaluate_all(
        _FIND_SERVICE_JS, {"name": pharmacy["name"], "postcode": pharmacy["postcode"]}
    )
    primary = [item for item in details if item.get("primary")]
    fallback = [item for item in details if item.get("fallback")]

    if len(primary) == 1:
        chosen = primary[0]
    elif len(primary) > 1:
        raise RuntimeError(
            f"More than one NHS service matched {pharmacy['name']}. "
            "Please check the pharmacy list in the browser."
        )
    elif len(fallback) == 1:
        chosen = fallback[0]
    elif len(fallback) > 1:
        raise RuntimeError(
            f"More than one NHS service matched {pharmacy['name']} ({pharmacy['postcode']}). "
            "Please check the pharmacy list in the browser."
        )
    else:
        names = [
            item.get("label") or "(unnamed)"
            for item in details
            if item.get("visible")
        ]
        available = "; ".join(names) if names else "none"
        raise RuntimeError(
            f"Could not find {pharmacy['name']} ({pharmacy['postcode']}) in the NHS 111 "
            f"service list. It may be closed or unavailable right now. "
            f"Visible services: {available}"
        )

    buttons.nth(chosen["index"]).click()


def choose_referral_pharmacy(page, pharmacy):
    """Click the pharmacy button inside the referral form (after phone step)."""
    buttons = page.get_by_role("button", name=_pharmacy_name(pharmacy))
    try:
        buttons.first.wait_for(state="visible", timeout=20_000)
    except Exception:
        raise RuntimeError(
            f"Could not find the pharmacy button for {_pharmacy_name(pharmacy)} on the referral form."
        )

    count = buttons.count()
    if count == 1:
        buttons.first.click()
        return

    postcode = pharmacy["postcode"].replace(" ", "").upper()
    address_start = pharmacy["address"].split(",")[0].strip().lower()
    for i in range(count):
        button = buttons.nth(i)
        try:
            text = button.inner_text()
        except Exception:
            continue
        compact = text.replace(" ", "").upper()
        if postcode in compact or address_start in text.lower():
            button.click()
            return
    buttons.first.click()


def complete_referral_details(
    page,
    pharmacy,
    *,
    forename,
    surname,
    dob_day,
    dob_month,
    dob_year,
    home_postcode,
    ask_informant=True,
    communication_test_id="communicationTypeNone",
    communication_click_only=False,
):
    """Fill in the patient details part of the NHS pharmacy referral form."""
    if ask_informant:
        # Who needs help? -> Me
        page.locator('[data-test-id="informant-type-self-label"]').click()
        page.locator('[data-test-id="Informant_Self"]').check()
        next_step(page)

    # What is your name?
    fill_field(page, "patient-forename-input", forename)
    fill_field(page, "patient-surname-input", surname)
    next_step(page)

    # Date of birth
    fill_field(page, "dob-day-input", dob_day)
    fill_field(page, "dob-month-input", dob_month)
    fill_field(page, "dob-year-input", dob_year)
    next_step(page)

    # Contact phone number (the selected pharmacy's phone number)
    fill_and_continue(page, "telephonenumber-input", _pharmacy_phone(pharmacy))

    # Pharmacy selection
    choose_referral_pharmacy(page, pharmacy)

    # Is the pharmacy postcode your home postcode? -> No
    page.locator('[data-test-id="home-address-no-input"]').check()
    page.locator('[data-test-id="home-address-no-label"]').click()
    next_step(page)

    # Home postcode
    fill_and_continue(page, "home-postcode-input", home_postcode)

    # How should we send your referral confirmation? -> None
    communication = page.locator(f'[data-test-id="{communication_test_id}"]')
    if communication_click_only:
        communication.click()
    else:
        communication.check()
    next_step(page)


def finish_session(session, success_message):
    """Report success and leave the browser open for review."""
    print(f"\n✅ {success_message}")
    session.keep_open()
    print("\n📋 Browser window remains open for review purposes.")
    print("Close the browser window manually when done.")
