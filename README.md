# Pharmacy 111 - NHS Referral Assistant

Desktop helper used by pharmacy staff to complete NHS 111 pharmacy referrals.

Currently enabled pathway: **Emergency Prescription**.
Earwax, Itchy Skin and Constipation scripts are still in the repo but are hidden in the GUI for now.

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

## Portable app build (planned)

The folder-based portable build (`Pharmacy111.exe` + runtime folder) will be produced with PyInstaller so managers can extract a folder and double-click the exe, with no Python installation needed. Updates = replace the folder; the remembered pharmacy in `%LOCALAPPDATA%\Pharmacy111\` is kept.

## Files

- `111_Triage_gui.py` - Desktop window (Tkinter)
- `nhs_config.py` - Bundled pharmacy list and local "last used pharmacy" setting
- `nhs_automation.py` - Shared Playwright browser session and page helpers
- `playwrightES_automated.py` - Emergency Prescription pathway
- `playwrightearwax_automated.py`, `playwrightitchyskin_automated.py`, `playwrightconstipation_automated.py` - Future pathways (not shown in GUI yet)
- `setup.bat`, `launch_gui.bat` - Development setup and launcher
- `itchyskinmale.py`, `itchyskinfemale.py` - Old recorded scripts, unused

## Troubleshooting

Errors are logged with full details to `%LOCALAPPDATA%\Pharmacy111\errors.log`.
