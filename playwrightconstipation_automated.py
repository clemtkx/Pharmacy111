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
    Run the NHS 111 Constipation triage automation with provided parameters.
    """
    with AutomationSession() as session:
        page = session.page
        config = session.config
        is_female = str(gender).strip().lower().startswith("f")

        # ==================== INITIAL NAVIGATION ====================
        start_triage(page, config, age, gender)

        # ==================== SEARCH FOR CONSTIPATION ====================
        page.locator('[data-test-id="top-search-link"]').click()
        page.locator('[data-test-id="search-box"]').click()
        page.locator('[data-test-id="search-box"]').fill("constipation")
        page.locator('[data-test-id="search-button"]').click()
        page.get_by_role("link", name="Constipation").click()

        # ==================== CONSENT ====================
        page.get_by_role("button", name="I understand").click()

        # ==================== TRIAGE QUESTIONS ====================
        # Question 1: Chest skin - I cannot check
        page.get_by_role("heading", name="Does the skin on your chest,").click()
        page.get_by_role("radio", name="I cannot check").check()
        if not is_female:
            page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Question 2: Skin pale/grey - No
        page.get_by_role("heading", name="Is your skin very pale, grey").click()
        page.get_by_role("radio", name="No").check()
        if not is_female:
            page.locator('[data-test-id="answer-1"]').click()
        next_step(page)

        # Question 3: Lips/tongue blue - No
        page.get_by_role("heading", name="Do your lips, tongue or gums").click()
        page.get_by_role("radio", name="No").check()
        if not is_female:
            page.locator('[data-test-id="answer-1"]').click()
        next_step(page)

        # Question 4: Been sick - No
        page.get_by_role("heading", name="Have you been sick (vomited)?").click()
        page.get_by_role("radio", name="No", exact=True).check()
        if not is_female:
            page.locator('[data-test-id="answer-2"]').click()
        next_step(page)

        # Question 5: Bleeding - No
        page.get_by_role("heading", name="Have you had any bleeding").click()
        page.get_by_role("radio", name="No", exact=True).check()
        if not is_female:
            page.locator('[data-test-id="answer-2"]').click()
            page.locator('[data-test-id="answer-2"]').click()  # Double click in original male script
        next_step(page)

        # ⚠️ CRITICAL: GENDER-SPECIFIC BRANCHING
        if is_female:
            # Question 6 (Female ONLY): "Is there a chance you're [pregnant]"
            page.get_by_role("heading", name="Is there a chance you're").click()
            page.get_by_role("radio", name="No", exact=True).check()
            next_step(page)

            # Question 7 (Female): Pain in tummy - No
            page.get_by_role("heading", name="Have you got any pain in your").click()
            page.get_by_role("radio", name="No", exact=True).check()
            next_step(page)

            # Question 8 (Female): Lump like red grape - No
            page.get_by_role("heading", name="Is there a lump like a red").click()
            page.get_by_role("radio", name="No", exact=True).check()
            next_step(page)

            # Question 9 (Female): Suddenly confused - No
            page.get_by_role("heading", name="Have you suddenly become").click()
            page.get_by_role("radio", name="No", exact=True).check()
            next_step(page)

            # Question 10 (Female): Either of following - No
            page.get_by_role("heading", name="Have you got either of the").click()
            page.get_by_role("radio", name="No", exact=True).check()
            next_step(page)

            # Question 11 (Female): Pain around back passage - No
            page.get_by_role("heading", name="Is there any pain inside or").click()
            page.get_by_role("radio", name="No", exact=True).check()
            next_step(page)

            # Question 12 (Female): New lump - No (Different from Male)
            page.get_by_role("heading", name="Have you got a new lump, sore").click()
            page.get_by_role("radio", name="No", exact=True).check()
            next_step(page)

            # Question 13 (Female): High temperature - No
            page.get_by_role("heading", name="Have you had a high").click()
            page.get_by_role("radio", name="No", exact=True).check()
            next_step(page)

            # Question 14 (Female): Either of these - No
            page.get_by_role("heading", name="Do you have either of these?").click()
            page.get_by_role("radio", name="No", exact=True).check()
            next_step(page)

            # Question 15 (Female): Drinking much less - No
            page.get_by_role("heading", name="Have you been drinking much").click()
            page.get_by_role("radio", name="No", exact=True).check()
            next_step(page)

            # Question 16 (Female): "I feel there's a lump coming out of my bottom"
            page.get_by_role("radio", name="I feel there's a lump coming out of my bottom").check()
            next_step(page)

        else:  # Male
            # Question 6 (Male): Pain in tummy - No
            page.get_by_role("heading", name="Have you got any pain in your").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator('[data-test-id="answer-2"]').click()
            next_step(page)

            # Question 7 (Male): Lump like red grape - No
            page.get_by_role("heading", name="Is there a lump like a red").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator('[data-test-id="answer-2"]').click()
            next_step(page)

            # Question 8 (Male): Suddenly confused - No
            page.get_by_role("heading", name="Have you suddenly become").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator('[data-test-id="answer-2"]').click()
            next_step(page)

            # Question 9 (Male): Either of following - No
            page.get_by_role("heading", name="Have you got either of the").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator('[data-test-id="answer-3"]').click()
            next_step(page)

            # Question 10 (Male): Pain around back passage - No
            page.get_by_role("heading", name="Is there any pain inside or").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator('[data-test-id="answer-2"]').click()
            next_step(page)

            # Question 11 (Male): New lump - YES (Different from Female)
            page.get_by_role("heading", name="Have you got a new lump, sore").click()
            page.get_by_role("radio", name="Yes").check()
            page.locator('[data-test-id="answer-0"]').click()
            next_step(page)

            # Question 12 (Male): High temperature - No
            page.get_by_role("heading", name="Have you had a high").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator('[data-test-id="answer-3"]').click()
            next_step(page)

            # Question 13 (Male): Either of these - No
            page.get_by_role("heading", name="Do you have either of these?").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator('[data-test-id="answer-3"]').click()
            next_step(page)

            # Question 14 (Male): Drinking much less - No
            page.get_by_role("heading", name="Have you been drinking much").click()
            page.get_by_role("radio", name="No", exact=True).check()
            page.locator('[data-test-id="answer-2"]').click()
            next_step(page)

        # ==================== PHARMACY REFERRAL ====================
        if is_female:
            page.locator('[data-test-id="recommended-or-other-services-header"]').click()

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

        finish_session(session, "Constipation referral completed successfully!")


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
        home_postcode="pl52sr",
    )

    # Keep the script running so browser stays open
    input("\n⏸️  Press ENTER to close the browser and exit...")
    print("Closing browser...")
