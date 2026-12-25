# Pharmacy 111 - NHS Referral Assistant

Desktop helper used by pharmacy staff to complete NHS 111 pharmacy referrals.

Currently enabled pathways: **Emergency Prescription**, **Earwax** and **Itchy Skin**.
The Constipation script is still in the repo but is hidden in the GUI for now.

Earwax and Itchy Skin automate the pharmacy (CPCS) referral route for the standard "no red-flag symptoms" answers. As with Emergency Prescription, the automation fills the form through to the NHS review page and leaves the browser open for staff to check and submit.

## Pharmacies included

| Pharmacy | Address | Postcode | Phone |
| --- | --- | --- | --- |
| Cattedown Pharmacy | 4B & 4C Cattedown Road, Plymouth | PL4 0AY | 01752 427737 |
| Honicknowle Pharmacy | 8 Honicknowle Green, Plymouth | PL5 3PY | 01752 773335 |
| Barton Hill Pharmacy | The Barton Surgery, Barton Terrace, Dawlish | EX7 9QH | 01626 863228 |

Pick a pharmacy from the dropdown at the top of the window. The last pharmacy used on a PC is remembered in `%LOCALAPPDATA%\Pharmacy111\branch.txt`.

The selected pharmacy is matched on the NHS service list by name + postcode rather than a fixed NHS service ID, so no per-branch IDs need maintaining.

## Browser

The app uses the Google Chrome already installed on the PC (falling back to Microsoft Edge). No browser is bundled or downloaded.

## Getting started on another PC (from GitHub)

Requires Python 3 (python.org installer, with Tkinter) and Google Chrome or Microsoft Edge.

**Option A - with Git:**

```powershell
git clone https://github.com/clemtkx/111HONPlayWright.git
cd 111HONPlayWright
setup.bat
launch_gui.bat
```

**Option B - without Git:** on the GitHub page click **Code -> Download ZIP**, extract it, then run `setup.bat` once and double-click `launch_gui.bat`.

`setup.bat` creates `.venv` and installs the `playwright` package (one-time, needs internet). `launch_gui.bat` starts the app.

## Running from source (development)

1. Run `setup.bat` once to create `.venv` and install `playwright`.
2. Run `launch_gui.bat`.

## Portable app build (Pharmacy111.exe)

Run `build_portable.bat` on a development PC. It uses PyInstaller to produce:

- `dist\Pharmacy111\Pharmacy111.exe` plus the `_internal` runtime folder
- `dist\Pharmacy111-Portable.zip` to hand to managers

Managers extract the zip and double-click `Pharmacy111.exe` - no Python installation needed. Updating = replace the folder; the remembered pharmacy in `%LOCALAPPDATA%\Pharmacy111\` is kept. Playwright's Node driver is bundled, but the browser is still the installed Chrome/Edge.

## Files

- `111_Triage_gui.py` - Desktop window (Tkinter)
- `nhs_config.py` - Bundled pharmacy list and local "last used pharmacy" setting
- `nhs_automation.py` - Shared Playwright browser session and page helpers
- `playwrightES_automated.py` - Emergency Prescription pathway
- `playwrightearwax_automated.py` - Earwax pathway
- `playwrightitchyskin_automated.py` - Itchy Skin pathway
- `playwrightconstipation_automated.py` - Future pathway (not shown in GUI yet)
- `setup.bat`, `launch_gui.bat` - Development setup and launcher
- `build_portable.bat`, `portable_README.txt` - Build the portable `Pharmacy111.exe` folder/zip and its staff README
- `itchyskinmale.py`, `itchyskinfemale.py` - Old recorded scripts, unused

## Troubleshooting

Errors are logged with full details to `%LOCALAPPDATA%\Pharmacy111\errors.log`. When an automation stops early on an unexpected NHS page, a screenshot of that page is saved as `%LOCALAPPDATA%\Pharmacy111\last_error.png`.
