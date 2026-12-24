from nhs_automation import (
    AutomationSession,
    complete_referral_details,
    finish_session,
    next_step,
    select_pharmacy_service,
    start_triage,
)


def run_with_params(forename, surname, gender, dob_day, dob_month, dob_year, age, home_postcode):
    """
    Run the NHS 111 Earwax triage automation with provided parameters.

    Args:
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
        config = session.config

        # ==================== INITIAL NAVIGATION ====================
        start_triage(page, config, age, gender)

        # ==================== CATEGORY SELECTION ====================
        page.get_by_role("link", name="Head, face and neck").click()
        page.get_by_role("link", name="Fluid or wax coming from the").click()

        # ==================== CONSENT ====================
        page.get_by_role("button", name="I understand").click()

        # ==================== TRIAGE QUESTIONS ====================
        # Question 1: Answer "No" (answer-1)
        page.locator('[data-test-id="answer-1"]').click()
        page.get_by_role("radio", name="No", exact=True).check()
        next_step(page)

        # Question 2: Answer "No" (answer-2)
        page.locator('[data-test-id="answer-2"]').click()
        page.locator('[data-test-id="answer-2"]').check()
        next_step(page)

        # Question 3: Answer "I'm not sure" (answer-1)
        page.locator('[data-test-id="answer-1"]').click()
        page.get_by_role("radio", name="I'm not sure").check()
        next_step(page)

        # Question 4: Answer "No" (answer-2)
        page.locator('[data-test-id="answer-2"]').click()
        page.locator('[data-test-id="answer-2"]').check()
        next_step(page)

        # Question 5: Answer "No" (answer-2)
        page.locator('[data-test-id="answer-2"]').click()
        page.locator('[data-test-id="answer-2"]').check()
        next_step(page)

        # Question 6: Answer "No" (answer-2)
        page.locator('[data-test-id="answer-2"]').click()
        page.locator('[data-test-id="answer-2"]').check()
        next_step(page)

        # Question 7: Answer "No" (answer-2)
        page.locator('[data-test-id="answer-2"]').click()
        page.locator('[data-test-id="answer-2"]').check()
        next_step(page)

        # Question 8: Answer "No" (answer-3)
        page.locator('[data-test-id="answer-3"]').click()
        page.locator('[data-test-id="answer-3"]').check()
        next_step(page)

        # Question 9: Answer "No" (answer-2)
        page.locator('[data-test-id="answer-2"]').click()
        page.locator('[data-test-id="answer-2"]').check()
        next_step(page)

        # Question 10: Answer "No" (answer-2)
        page.locator('[data-test-id="answer-2"]').click()
        page.locator('[data-test-id="answer-2"]').check()
        next_step(page)

        # ==================== PHARMACY REFERRAL ====================
        page.locator('[data-test-id="CPCS-refer-link"]').click()
        select_pharmacy_service(page, config, "pharmacy_service_id")

        # ==================== REFERRAL FORM ====================
        complete_referral_details(
            page,
            config,
            forename=forename,
            surname=surname,
            dob_day=dob_day,
            dob_month=dob_month,
            dob_year=dob_year,
            home_postcode=home_postcode,
        )

        finish_session(session, "Earwax referral completed successfully!")


if __name__ == "__main__":
    # Example usage
    run_with_params(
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
