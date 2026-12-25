Pharmacy 111 - NHS Referral Assistant
=====================================

Emergency Prescription referrals for:
  - Cattedown Pharmacy, 4B & 4C Cattedown Road, Plymouth, PL4 0AY  (01752 427737)
  - Honicknowle Pharmacy, 8 Honicknowle Green, Plymouth, PL5 3PY  (01752 773335)
  - Barton Hill Pharmacy, The Barton Surgery, Barton Terrace, Dawlish, EX7 9QH  (01626 863228)

Getting started
---------------
1. Extract the whole Pharmacy111 folder somewhere on the PC (for example Documents).
2. Double-click Pharmacy111.exe. Keep the _internal folder beside it.
3. If Windows shows "Windows protected your PC": click "More info", then "Run anyway".
4. Choose your pharmacy from the dropdown. The app remembers the last pharmacy
   used on this PC, so it opens on the same one next time.
5. Enter the patient's details, then click "Emergency Prescription" and confirm.
6. A Chrome window opens minimised and fills in the NHS 111 form. When it
   finishes, review the NHS page in the browser, submit it there as normal,
   then close the browser.

Updates
-------
Download the latest zip from the GitHub releases link, close the app and
replace the Pharmacy111 folder with the new one. The remembered pharmacy is
stored separately in %LOCALAPPDATA%\Pharmacy111, so it survives updates.

Requirements
------------
64-bit Windows 10 or 11 with Google Chrome (or Microsoft Edge) installed.
No Python installation is needed.

Troubleshooting
---------------
If an automation fails, the full error details are saved to
%LOCALAPPDATA%\Pharmacy111\errors.log and a screenshot of the page where it
stopped is saved as %LOCALAPPDATA%\Pharmacy111\last_error.png
