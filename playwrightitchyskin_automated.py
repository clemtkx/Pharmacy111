from nhs_automation import (
    AutomationSession,
    complete_referral_details,
    finish_session,
    next_step,
    select_pharmacy_service,
    start_triage,
)


def run_with_params(pharmacy, forename, surname, gender, dob_day, dob_month, dob_year, age, home_postcode):
    """
    Run the NHS 111 Itchy Skin pathway automation for the selected pharmacy.

    Handles both Male and Female pathways (Female has 1 extra pregnancy question).
    """
    with AutomationSession() as session:
        page = session.page
        is_female = str(gender).strip().lower().startswith("f")

        # ==================== TRIAGE START ====================
        start_triage(page, pharmacy, age, gender)

        # ==================== CATEGORY SELECTION ====================
        page.get_by_role("link", name="Skin, hair and nails").click()
        page.get_by_role("link", name="Any problem affecting the skin").click()

        # ==================== CONSENT ====================
        # "Before you start" page: click "I understand"
        next_step(page)

        # ==================== TRIAGE QUESTIONS ====================
        # Chest skin - I cannot check
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Pale/grey skin - No
        page.locator('[data-test-id="answer-1"]').click()
        next_step(page)

        # Lips/tongue/gums blue - No
        page.locator('[data-test-id="answer-1"]').click()
        next_step(page)

        # Main problem - Something else
        page.locator('[data-test-id="answer-5"]').click()
        next_step(page)

        # Problem one of these - None of these
        page.locator('[data-test-id="answer-5"]').click()
        next_step(page)

        # Is it one of the following - Something else
        page.locator('[data-test-id="answer-1"]').click()
        next_step(page)

        # Skin blistered - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Appeared in last 4 weeks - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Stopping daily activities - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Caused by injury - No
        page.locator('[data-test-id="answer-4"]').click()
        next_step(page)

        # Looks like blood spots - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Suddenly become confused - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Breathing harder - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Doctor said weakened immune system - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # More than 3 of symptoms - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Skin peeling off - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Large area painful - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # One area or multiple - Few different areas
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # High temperature - No
        page.locator('[data-test-id="answer-3"]').click()
        next_step(page)

        # Problem began after holiday abroad - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # GENDER-SPECIFIC STEP - Only for Female
        if is_female:
            # Chance you're pregnant - No
            page.locator('[data-test-id="answer-2"]').click()
            next_step(page)

        # Contact with chickenpox/shingles - No
        page.locator('[data-test-id="answer-3"]').click()
        next_step(page)

        # White of eyes yellow - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Spots or patches of different colours - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Contact with measles - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Had symptoms in last 2 weeks - No
        page.locator('[data-test-id="answer-4"]').click()
        next_step(page)

        # Doctor told HIV/AIDS - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Itching all over - Yes
        page.locator('[data-test-id="answer-0"]').click()
        next_step(page)

        # Problem so bad it's unbearable - No
        page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # ==================== PHARMACY REFERRAL ====================
        page.locator('[data-test-id="CPCS-refer-link"]').click()
        # Find the chosen pharmacy in the NHS list by name + postcode.
        select_pharmacy_service(page, pharmacy)

        # ==================== REFERRAL FORM ====================
        complete_referral_details(
            page,
            pharmacy,
            forename=forename,
            surname=surname,
            dob_day=dob_day,
            dob_month=dob_month,
            dob_year=dob_year,
            home_postcode=home_postcode,
        )

        finish_session(session, f"Itchy Skin referral completed for {pharmacy['name']}!")


if __name__ == "__main__":
    from nhs_config import get_pharmacy

    # Example usage
    run_with_params(
        pharmacy=get_pharmacy("FTF40"),
        forename="Isaac",
        surname="Newton",
        gender="Male",
        dob_day="10",
        dob_month="5",
        dob_year="1981",
        age=44,
        home_postcode="pl52sr",
    )
