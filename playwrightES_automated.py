from nhs_automation import (
    AutomationSession,
    BASE_URL,
    choose_sex,
    complete_referral_details,
    fill_and_continue,
    finish_session,
    next_step,
    select_pharmacy_service,
)


def run_with_params(pharmacy, forename, surname, gender, dob_day, dob_month, dob_year, age, home_postcode):
    """
    Run the NHS Emergency Prescription automation for the selected pharmacy.

    Args:
        pharmacy: Pharmacy record (name, address, town, postcode, phone)
        forename: Patient's first name
        surname: Patient's last name
        gender: "Male" or "Female"
        dob_day: Day of birth (1-31)
        dob_month: Month of birth (1-12)
        dob_year: Year of birth (YYYY)
        age: Calculated age
        home_postcode: Home postcode
    """
    with AutomationSession() as session:
        page = session.page

        # ==================== INITIAL NAVIGATION ====================
        page.goto(f"{BASE_URL}/emergency-prescription")
        page.locator('[data-test-id="start-triage-link"]').click()
        page.locator('[data-test-id="i-have-none-of-these-link"]').click()
        # "Before you start" page: click "I understand" to continue
        next_step(page)
        page.locator('[data-test-id="informant-type-self-label"]').click()
        page.locator('[data-test-id="Informant_Self"]').check()
        next_step(page)

        # ==================== CURRENT POSTCODE (pharmacy branch) ====================
        current_postcode = "".join(pharmacy["postcode"].split())
        fill_and_continue(page, "postcode-input", current_postcode)

        # ==================== AGE ====================
        fill_and_continue(page, "age-input", str(age))

        # ==================== GENDER ====================
        choose_sex(page, gender)

        # ==================== YES QUESTION ====================
        page.get_by_role("radio", name="Yes").check()
        page.locator('[data-test-id="answer-0"]').click()
        next_step(page)

        # ==================== APPROVAL QUESTION ====================
        page.get_by_role("radio", name="It's not been approved yet by").check()
        page.locator('[data-test-id="answer-0"]').click()
        next_step(page)

        # ==================== TIMING QUESTION ====================
        page.get_by_role("radio", name="In less than 6 hours").check()
        page.locator('[data-test-id="answer-0"]').click()
        next_step(page)

        # ==================== SERVICE SELECTION ====================
        page.get_by_text("This service needs more").click()
        page.locator('[data-test-id="EP-refer-link"]').click()
        page.locator('[data-test-id="available-service-text"]').click()
        # Find the chosen pharmacy in the NHS list instead of relying on a
        # hardcoded service ID, then click its "start referral" button.
        select_pharmacy_service(page, pharmacy)

        # ==================== REFERRAL FORM ====================
        # The emergency prescription pathway already asked who needs help.
        complete_referral_details(
            page,
            pharmacy,
            forename=forename,
            surname=surname,
            dob_day=dob_day,
            dob_month=dob_month,
            dob_year=dob_year,
            home_postcode=home_postcode,
            ask_informant=False,
            communication_test_id="none-label",
            communication_click_only=True,
        )

        finish_session(session, f"Emergency prescription referral completed for {pharmacy['name']}!")


if __name__ == "__main__":
    from nhs_config import get_pharmacy

    # Example usage
    run_with_params(
        pharmacy=get_pharmacy("FTF40"),
        forename="isaac",
        surname="newton",
        gender="Male",
        dob_day="10",
        dob_month="5",
        dob_year="1981",
        age=44,
        home_postcode="po123ru",
    )

    # Keep the script running so browser stays open
    input("\n⏸️  Press ENTER to close the browser and exit...")
    print("Closing browser...")
