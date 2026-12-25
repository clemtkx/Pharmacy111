# Pharmacy 111 - NHS Referral Assistant

A portable Windows desktop app for pharmacy staff at **Cattedown Pharmacy**,
**Honicknowle Pharmacy** and **Barton Hill Pharmacy**. It speeds up **NHS 111
Emergency Prescription** referrals: it opens the installed Chrome (or Edge),
answers the NHS 111 online triage questions, picks the selected pharmacy from
the NHS service list, and fills in the referral form up to the NHS review page
so staff can check and submit it.

**Enabled pathway: Emergency Prescription.**

The Earwax, Itchy Skin and Constipation scripts are kept in this repo for
future use but are hidden in the app. NHS 111 online currently ends those
pathways at self-care / pharmacist / GP advice pages with no pharmacy referral
link, so they cannot raise a referral to a pharmacy.

## Pharmacies included

| Pharmacy | Address | Postcode | Phone |
| --- | --- | --- | --- |
| Cattedown Pharmacy | 4B & 4C Cattedown Road, Plymouth | PL4 0AY | 01752 427737 |
| Honicknowle Pharmacy | 8 Honicknowle Green, Plymouth | PL5 3PY | 01752 773335 |
| Barton Hill Pharmacy | The Barton Surgery, Barton Terrace, Dawlish | EX7 9QH | 01626 863228 |

Pick a pharmacy from the dropdown at the top of the window. The last pharmacy
used on a PC is remembered per Windows user in
`%LOCALAPPDATA%\Pharmacy111\branch.txt`, so replacing the app folder never
resets it.

The selected pharmacy is matched on the NHS service list by name + postcode
rather than a fixed NHS service ID, so no per-branch IDs need maintaining.

## Download and install (pharmacy managers)

1. Open **https://github.com/clemtkx/Pharmacy111/releases/latest** and download
   the latest `Pharmacy111-vX.X.zip`.
2. Extract the zip to a folder on the PC (for example Documents). You get a
   `Pharmacy111` folder containing `Pharmacy111.exe`, `_internal\` and
   `README.txt`.
3. Open the folder and double-click **`Pharmacy111.exe`** - keep the
   `_internal` folder beside it.
4. If Windows shows "Windows protected your PC", click **More info** then
   **Run anyway** (the app is not code-signed).
5. Choose your pharmacy in the dropdown. It is remembered next time.

No Python installation is needed. Requires 64-bit Windows 10 or 11 with Google
Chrome (falling back to Microsoft Edge) installed.

## Using the app

1. Check the pharmacy in the dropdown.
2. Enter the patient's forename, surname, gender, date of birth and home
   postcode. The age is calculated automatically.
3. Click **Emergency Prescription** and confirm the details.
4. A Chrome window opens minimised and completes the NHS 111 form. When it
   finishes, review the NHS page in the browser, complete/submit there as
   normal, then close the browser.

## Updating to a new version

Download the latest zip from the same releases link, close the app, and
replace the `Pharmacy111` folder with the new one. The remembered pharmacy in
`%LOCALAPPDATA%\Pharmacy111\` is kept. Older versions stay available under
the repo's Releases page if you need to roll back.

## For developers - continuing work on this repo

### Get the code

```powershell
git clone https://github.com/clemtkx/Pharmacy111.git
cd Pharmacy111
setup.bat
launch_gui.bat
```

Without Git: on the GitHub page click **Code -> Download ZIP**, extract it,
run `setup.bat` once, then double-click `launch_gui.bat`.

`setup.bat` creates `.venv` and installs `playwright` (one-time, needs
internet and Python 3). The app itself does not bundle a browser; it uses the
installed Chrome/Edge.

### Where things live

- `111_Triage_gui.py` - Tkinter window, `PATHWAYS` dict, buttons, validation
- `nhs_config.py` - bundled pharmacy list + last-used pharmacy setting
- `nhs_automation.py` - Playwright browser session and shared page helpers
  (triage start, sex choice, pharmacy-list matching, referral form)
- `playwrightES_automated.py` - Emergency Prescription pathway
- `playwrightearwax_automated.py`, `playwrightitchyskin_automated.py`,
  `playwrightconstipation_automated.py` - dormant pathways, not shown in the GUI
- `itchyskinmale.py`, `itchyskinfemale.py` - old recorded scripts, unused

To re-enable a hidden pathway: add its import and `PATHWAYS` entry and button
in `111_Triage_gui.py` (see git history for how Earwax and Itchy Skin were
wired in).

Errors are logged with full traceback to `%LOCALAPPDATA%\Pharmacy111\errors.log`.
When an automation stops early on an unexpected NHS page, a screenshot is
saved as `%LOCALAPPDATA%\Pharmacy111\last_error.png`.

### Building the portable app

Run **`build_portable.bat`** (installs PyInstaller into `.venv` automatically
if missing). It produces:

- `dist\Pharmacy111\Pharmacy111.exe` + `_internal\` + `README.txt`
- `dist\Pharmacy111-Portable.zip`

The build uses `portable_README.txt` as the staff `README.txt`. `.venv\`,
`build\`, `dist\` and `*.zip` are git-ignored - only source is kept on GitHub.

### Publishing a release for managers

1. Make and test changes with `launch_gui.bat`.
2. Run `build_portable.bat`.
3. Commit and push:
   ```powershell
   git add -A
   git commit -m "Describe the change"
   git push
   ```
4. Copy the zip to a versioned name and create the GitHub release with it
   attached (one-time `gh auth login` needed):
   ```powershell
   Copy-Item dist\Pharmacy111-Portable.zip dist\Pharmacy111-v1.1.zip
   gh release create v1.1 "dist\Pharmacy111-v1.1.zip" --title "Pharmacy 111 v1.1" --notes "What changed"
   ```

Managers always use **https://github.com/clemtkx/Pharmacy111/releases/latest**,
so they never need a new link - just "download and replace the folder".

## Troubleshooting

- **"Windows protected your PC"** on first run: click More info -> Run anyway.
- **"Could not open Google Chrome or Microsoft Edge"**: install Chrome or Edge
  and try again.
- **"Could not find [pharmacy] in the NHS 111 service list"**: the error lists
  the services that were shown - the pharmacy may be closed or not offering
  referrals at that time.
- **Anything else**: full details are in
  `%LOCALAPPDATA%\Pharmacy111\errors.log`, with a page screenshot in
  `%LOCALAPPDATA%\Pharmacy111\last_error.png`.
