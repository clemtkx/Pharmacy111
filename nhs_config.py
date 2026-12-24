"""Bundled pharmacy list and per-user local settings for Pharmacy 111."""

import os
from pathlib import Path

APP_NAME = "Pharmacy111"
APP_TITLE = "Pharmacy 111 - NHS Referral Assistant"

PHARMACIES = [
    {
        "code": "FHW24",
        "name": "Cattedown Pharmacy",
        "address": "4B & 4C Cattedown Road",
        "town": "Plymouth",
        "postcode": "PL4 0AY",
        "phone": "01752 427737",
    },
    {
        "code": "FTF40",
        "name": "Honicknowle Pharmacy",
        "address": "8 Honicknowle Green",
        "town": "Plymouth",
        "postcode": "PL5 3PY",
        "phone": "01752 773335",
    },
    {
        "code": "FPF45",
        "name": "Barton Hill Pharmacy",
        "address": "The Barton Surgery, Barton Terrace",
        "town": "Dawlish",
        "postcode": "EX7 9QH",
        "phone": "01626 863228",
    },
]

DEFAULT_PHARMACY_CODE = "FTF40"


def get_pharmacy(code):
    """Return the pharmacy dict for a branch code, or None."""
    for pharmacy in PHARMACIES:
        if pharmacy["code"] == code:
            return pharmacy
    return None


def _settings_dir():
    base = os.environ.get("LOCALAPPDATA") or os.environ.get("APPDATA")
    if base:
        return Path(base) / APP_NAME
    return Path.home() / f".{APP_NAME.lower()}"


SETTINGS_DIR = _settings_dir()
BRANCH_FILE = SETTINGS_DIR / "branch.txt"
ERROR_LOG = SETTINGS_DIR / "errors.log"


def load_last_pharmacy_code():
    """Return the saved pharmacy code, or None if missing/invalid."""
    try:
        code = BRANCH_FILE.read_text(encoding="utf-8").strip()
    except OSError:
        return None
    return code if get_pharmacy(code) else None


def save_last_pharmacy_code(code):
    """Remember the most recently used pharmacy for this Windows user."""
    if not get_pharmacy(code):
        return False
    try:
        SETTINGS_DIR.mkdir(parents=True, exist_ok=True)
        temp = BRANCH_FILE.with_name(BRANCH_FILE.name + f".{os.getpid()}.tmp")
        temp.write_text(code, encoding="utf-8")
        os.replace(temp, BRANCH_FILE)
        return True
    except OSError:
        return False
