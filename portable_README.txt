Pharmacy 111 - NHS Referral Assistant
=====================================

Referral pathways: Emergency Prescription, Earwax and Itchy Skin.

Branches:
  - Cattedown Pharmacy, 4B & 4C Cattedown Road, Plymouth, PL4 0AY  (01752 427737)
  - Honicknowle Pharmacy, 8 Honicknowle Green, Plymouth, PL5 3PY  (01752 773335)
  - Barton Hill Pharmacy, The Barton Surgery, Barton Terrace, Dawlish, EX7 9QH  (01626 863228)

Getting started
---------------
1. Extract the whole Pharmacy111 folder somewhere on the PC (for example Documents).
2. Double-click Pharmacy111.exe. Keep the _internal folder beside it.
3. Choose your pharmacy from the dropdown. The app remembers the last pharmacy
   used on this PC, so it opens on the same one next time.
4. Enter the patient's details, then click the pathway button you need
   (Earwax, Itchy Skin or Emergency Prescription) and confirm.
5. A Chrome window opens minimised and fills in the NHS 111 form. When it
   finishes, review the NHS page in the browser and complete/check the final
   submission there. Close the browser when done.

Updates
-------
Replace the Pharmacy111 folder with the new one. The remembered pharmacy is
stored separately in %LOCALAPPDATA%\Pharmacy111, so it survives updates.

If Windows shows a security warning
-----------------------------------
Because the app is not commercially signed, Windows SmartScreen may show
"Windows protected your PC". Click "More info" then "Run anyway".

Requirements
------------
64-bit Windows 10 or 11 with Google Chrome (or Microsoft Edge) installed.
No Python installation is needed.

Troubleshooting
---------------
If an automation fails, the full error details are saved to
%LOCALAPPDATA%\Pharmacy111\errors.log and a screenshot of the page where it
stopped is saved as %LOCALAPPDATA%\Pharmacy111\last_error.png
