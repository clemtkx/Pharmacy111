import datetime
import os
import sys
import threading
import traceback
import tkinter as tk
from tkinter import messagebox, ttk

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from nhs_config import (
    APP_TITLE,
    DEFAULT_PHARMACY_CODE,
    ERROR_LOG,
    PHARMACIES,
    get_pharmacy,
    load_last_pharmacy_code,
    save_last_pharmacy_code,
)
from playwrightES_automated import run_with_params as run_emergency_prescription
from playwrightearwax_automated import run_with_params as run_earwax
from playwrightitchyskin_automated import run_with_params as run_itchy_skin


# Enabled pathways. Constipation can be added here later once tested.
PATHWAYS = {
    "earwax": {
        "title": "Earwax",
        "runner": run_earwax,
        "confirm": "Proceed with EARWAX referral submission?",
    },
    "itchyskin": {
        "title": "Itchy Skin",
        "runner": run_itchy_skin,
        "confirm": "Proceed with ITCHY SKIN referral submission?",
    },
    "emergency": {
        "title": "Emergency Prescription",
        "runner": run_emergency_prescription,
        "confirm": "Proceed with EMERGENCY PRESCRIPTION submission?",
    },
}


class Pharmacy111GUI:
    def __init__(self, root):
        self.root = root
        self.busy = False
        self.action_buttons = []

        saved_code = load_last_pharmacy_code() or DEFAULT_PHARMACY_CODE
        self.selected_pharmacy = get_pharmacy(saved_code) or PHARMACIES[0]

        self.root.title(APP_TITLE)
        self.root.geometry("760x890")
        self.root.resizable(False, False)

        # Color scheme - Greenish theme
        self.bg_color = "#F5FFF9"  # Very pale green - almost white
        self.header_bg = "#E8F5E9"  # Very faded light green
        self.accent_color = "#66BB6A"  # Soft green

        # Configure root background
        self.root.configure(bg=self.bg_color)

        # Style configuration
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TButton",
            background=self.accent_color,
            foreground="white",
            font=("Arial", 10, "bold"),
            padding=8,
        )
        style.map("TButton", background=[("active", "#4CAF50")])

        style.configure(
            "Accent.TButton",
            background=self.accent_color,
            foreground="white",
            font=("Arial", 10, "bold"),
            padding=8,
        )
        style.map("Accent.TButton", background=[("active", "#4CAF50")])

        # Main frame with padding
        main_frame = ttk.Frame(root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        main_frame.configure(style="TFrame")

        # Header frame with medical symbol and title
        header_frame = tk.Frame(main_frame, bg=self.header_bg, relief=tk.RAISED, bd=2)
        header_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))

        symbol_label = tk.Label(
            header_frame,
            text="⚕️ ➕",
            font=("Arial", 24),
            bg=self.header_bg,
            fg=self.accent_color,
        )
        symbol_label.pack(side=tk.LEFT, padx=10, pady=5)

        title = tk.Label(
            header_frame,
            text="Pharmacy 111 - NHS Referral Assistant",
            font=("Arial", 17, "bold"),
            bg=self.header_bg,
            fg="#2C3E50",
        )
        title.pack(side=tk.LEFT, padx=10, pady=5)

        # Progress indicator placeholder
        self.progress_frame = tk.Frame(main_frame, bg=self.bg_color)
        self.progress_frame.grid(row=1, column=0, columnspan=2, pady=8)

        # Canvas for spinner animation (hidden by default)
        self.progress_canvas = tk.Canvas(
            self.progress_frame, width=120, height=120, bg=self.bg_color, highlightthickness=0
        )
        self.progress_label = tk.Label(
            self.progress_frame,
            text="",
            font=("Arial", 10, "bold"),
            bg=self.bg_color,
            fg=self.accent_color,
        )

        # Spinner animation state
        self.spinner_active = False
        self.spinner_state = 0
        self.spinner_chars = ["|", "/", "—", "\\"]

        row = 2

        # ==================== PHARMACY SELECTION ====================
        section_label = tk.Label(
            main_frame,
            text="Pharmacy",
            font=("Arial", 12, "bold"),
            bg=self.bg_color,
            fg=self.accent_color,
        )
        section_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(6, 5))
        row += 1

        tk.Label(main_frame, text="Select Pharmacy:", bg=self.bg_color).grid(
            row=row, column=0, sticky=tk.W, pady=5
        )
        self.pharmacy_var = tk.StringVar(value=self.selected_pharmacy["name"])
        self.pharmacy_combo = ttk.Combobox(
            main_frame,
            textvariable=self.pharmacy_var,
            values=[p["name"] for p in PHARMACIES],
            state="readonly",
            width=28,
        )
        self.pharmacy_combo.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        self.pharmacy_combo.bind("<<ComboboxSelected>>", self._on_pharmacy_selected)
        row += 1

        self.pharmacy_info_var = tk.StringVar()
        self.pharmacy_info_label = tk.Label(
            main_frame,
            textvariable=self.pharmacy_info_var,
            font=("Arial", 9),
            bg=self.bg_color,
            fg="#5D6D7E",
            justify=tk.LEFT,
            anchor="w",
        )
        self.pharmacy_info_label.grid(row=row, column=1, sticky=tk.W, pady=(0, 4))
        row += 1
        self._update_pharmacy_info()

        # ==================== PERSONAL INFORMATION ====================
        section_label = tk.Label(
            main_frame,
            text="Personal Information",
            font=("Arial", 12, "bold"),
            bg=self.bg_color,
            fg=self.accent_color,
        )
        section_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(12, 5))
        row += 1

        row = self._add_entry(main_frame, row, "Forename:", "forename_var")
        row = self._add_entry(main_frame, row, "Surname:", "surname_var")

        # Gender - Dropdown
        tk.Label(main_frame, text="Gender:", bg=self.bg_color).grid(
            row=row, column=0, sticky=tk.W, pady=5
        )
        self.gender_var = tk.StringVar(value="Male")
        gender_combo = ttk.Combobox(
            main_frame,
            textvariable=self.gender_var,
            values=["Male", "Female"],
            state="readonly",
            width=28,
        )
        gender_combo.grid(row=row, column=1, sticky=(tk.W, tk.E), pady=5)
        row += 1

        # ==================== DATE OF BIRTH ====================
        section_label = tk.Label(
            main_frame,
            text="Date of Birth",
            font=("Arial", 12, "bold"),
            bg=self.bg_color,
            fg=self.accent_color,
        )
        section_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(12, 5))
        row += 1

        row = self._add_entry(main_frame, row, "Day (1-31):", "dob_day_var")
        row = self._add_entry(main_frame, row, "Month (1-12):", "dob_month_var")
        row = self._add_entry(main_frame, row, "Year (YYYY):", "dob_year_var")

        # Calculated Age (Display only)
        tk.Label(main_frame, text="Calculated Age:", bg=self.bg_color).grid(
            row=row, column=0, sticky=tk.W, pady=5
        )
        self.age_display = tk.Label(
            main_frame,
            text="--",
            font=("Arial", 11, "bold"),
            foreground="blue",
            bg=self.bg_color,
        )
        self.age_display.grid(row=row, column=1, sticky=tk.W, pady=5)
        row += 1

        # Auto-update calculated age whenever the date of birth changes
        for var in (self.dob_day_var, self.dob_month_var, self.dob_year_var):
            var.trace_add("write", lambda *_: self.calculate_age(show_errors=False))

        # ==================== POSTCODE ====================
        section_label = tk.Label(
            main_frame,
            text="Postcode Information",
            font=("Arial", 12, "bold"),
            bg=self.bg_color,
            fg=self.accent_color,
        )
        section_label.grid(row=row, column=0, columnspan=2, sticky=tk.W, pady=(12, 5))
        row += 1

        row = self._add_entry(main_frame, row, "Home Postcode:", "home_postcode_var")

        # ==================== BUTTONS ====================
        button_frame = tk.Frame(main_frame, bg=self.bg_color)
        button_frame.grid(row=row, column=0, columnspan=2, pady=(20, 0), sticky=(tk.W, tk.E))

        self._add_action_button(button_frame, "Clear", self.clear_fields, "#95A5A6")
        self._add_action_button(
            button_frame,
            "Earwax",
            lambda: self.submit("earwax"),
            "#16A085",
        )
        self._add_action_button(
            button_frame,
            "Itchy Skin",
            lambda: self.submit("itchyskin"),
            "#E67E22",
        )
        self._add_action_button(
            button_frame,
            "💊 Emergency Prescription",
            lambda: self.submit("emergency"),
            "#E74C3C",
        )

        # ==================== FOOTER ====================
        footer_label = tk.Label(
            main_frame,
            text="Pharmacy 111 - for use by pharmacy staff",
            font=("Arial", 9, "italic"),
            bg=self.bg_color,
            fg="#7F8C8D",
        )
        footer_label.grid(row=row + 1, column=0, columnspan=2, pady=(20, 0))

        # Configure grid weights for responsiveness
        main_frame.columnconfigure(1, weight=1)

    def _add_entry(self, parent, row, label_text, var_name):
        tk.Label(parent, text=label_text, bg=self.bg_color).grid(
            row=row, column=0, sticky=tk.W, pady=5
        )
        var = tk.StringVar()
        setattr(self, var_name, var)
        tk.Entry(parent, textvariable=var, width=30, font=("Arial", 10)).grid(
            row=row, column=1, sticky=(tk.W, tk.E), pady=5
        )
        return row + 1

    def _add_action_button(self, parent, text, command, bg, side=tk.LEFT):
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg="white",
            font=("Arial", 10, "bold"),
            padx=15,
            pady=8,
            relief=tk.RAISED,
            bd=3,
        )
        btn.pack(side=side, padx=5)
        self.action_buttons.append(btn)
        return btn

    # ==================== PHARMACY SELECTION ====================

    def _update_pharmacy_info(self):
        p = self.selected_pharmacy
        self.pharmacy_info_var.set(
            f"{p['address']}, {p['town']}, {p['postcode']}  ·  {p['phone']}"
        )

    def _on_pharmacy_selected(self, _event=None):
        pharmacy = get_pharmacy_by_name(self.pharmacy_var.get())
        if pharmacy is None:
            return
        self.selected_pharmacy = pharmacy
        self._update_pharmacy_info()
        save_last_pharmacy_code(pharmacy["code"])

    # ==================== PROGRESS SPINNER ====================

    def draw_spinner(self):
        """Draw spinning tablet animation"""
        self.progress_canvas.delete("all")

        center_x, center_y = 60, 60
        self.progress_canvas.create_text(
            center_x, center_y - 20, text="💊", font=("Arial", 32)
        )

        spinner_char = self.spinner_chars[self.spinner_state % len(self.spinner_chars)]
        self.progress_canvas.create_text(
            center_x,
            center_y + 25,
            text=spinner_char,
            font=("Arial", 24, "bold"),
            fill=self.accent_color,
        )

    def animate_spinner(self):
        """Animate the spinner (called repeatedly)"""
        if self.spinner_active:
            self.spinner_state += 1
            self.draw_spinner()
            self.root.after(200, self.animate_spinner)

    def show_progress(self, message="Processing..."):
        """Show the spinner animation (main thread only)"""
        self.progress_label.config(text=message)
        self.progress_canvas.pack()
        self.progress_label.pack()
        self.spinner_active = True
        self.spinner_state = 0
        self.draw_spinner()
        self.root.after(200, self.animate_spinner)

    def hide_progress(self):
        """Hide the spinner animation (main thread only)"""
        self.spinner_active = False
        self.progress_canvas.pack_forget()
        self.progress_label.pack_forget()

    # ==================== VALIDATION ====================

    def calculate_age(self, show_errors=False):
        """Calculate age from date of birth"""
        day_text = self.dob_day_var.get().strip()
        month_text = self.dob_month_var.get().strip()
        year_text = self.dob_year_var.get().strip()

        if not (day_text and month_text and year_text):
            self.age_display.config(text="--", foreground="blue")
            return None

        try:
            if not (day_text.isdigit() and month_text.isdigit() and year_text.isdigit()):
                raise ValueError("Day, month and year must be numbers")

            day = int(day_text)
            month = int(month_text)
            year = int(year_text)
            today = datetime.date.today()

            if not (1900 <= year <= today.year):
                raise ValueError(f"Year must be between 1900 and {today.year}")

            dob = datetime.date(year, month, day)

            if dob > today:
                raise ValueError("Date of birth is in the future")

            age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
            self.age_display.config(text=str(age), foreground="green")
            return age

        except ValueError as e:
            if show_errors:
                messagebox.showerror("Invalid Date", f"Error calculating age: {e}")
            self.age_display.config(text="Invalid", foreground="red")
            return None

    def _validate_and_collect(self):
        """Validate the form and return the patient data, or None on error."""
        forename = self.forename_var.get().strip()
        if not forename:
            messagebox.showerror("Validation Error", "Please enter a forename")
            return None

        surname = self.surname_var.get().strip()
        if not surname:
            messagebox.showerror("Validation Error", "Please enter a surname")
            return None

        dob_day = self.dob_day_var.get().strip()
        dob_month = self.dob_month_var.get().strip()
        dob_year = self.dob_year_var.get().strip()
        if not (dob_day and dob_month and dob_year):
            messagebox.showerror("Validation Error", "Please enter complete date of birth")
            return None

        age = self.calculate_age(show_errors=True)
        if age is None:
            return None

        home_postcode = self.home_postcode_var.get().strip()
        if not home_postcode:
            messagebox.showerror("Validation Error", "Please enter home postcode")
            return None

        if self.selected_pharmacy is None:
            messagebox.showerror("Validation Error", "Please select a pharmacy")
            return None

        return {
            "pharmacy": self.selected_pharmacy,
            "forename": forename,
            "surname": surname,
            "gender": self.gender_var.get(),
            "dob_day": dob_day,
            "dob_month": dob_month,
            "dob_year": dob_year,
            "age": age,
            "home_postcode": home_postcode,
        }

    def clear_fields(self):
        """Clear all input fields"""
        self.forename_var.set("")
        self.surname_var.set("")
        self.gender_var.set("Male")
        self.dob_day_var.set("")
        self.dob_month_var.set("")
        self.dob_year_var.set("")
        self.home_postcode_var.set("")
        self.age_display.config(text="--", foreground="blue")

    # ==================== SUBMISSION ====================

    def submit(self, pathway):
        """Validate the form and start the automation for a pathway."""
        if self.busy:
            return

        data = self._validate_and_collect()
        if data is None:
            return

        info = PATHWAYS[pathway]
        pharmacy = data["pharmacy"]
        confirmation_message = (
            f"Pharmacy: {pharmacy['name']}, {pharmacy['address']}, {pharmacy['town']}, {pharmacy['postcode']}\n\n"
            f"Forename: {data['forename']}\n"
            f"Surname: {data['surname']}\n"
            f"Gender: {data['gender']}\n"
            f"Date of Birth: {data['dob_day']}/{data['dob_month']}/{data['dob_year']}\n"
            f"Calculated Age: {data['age']}\n"
            f"Home Postcode: {data['home_postcode']}\n\n"
            f"{info['confirm']}"
        )

        if not messagebox.askyesno("Confirm Submission", confirmation_message):
            return

        data["pathway"] = pathway
        self._set_busy(True)

        # Run in background thread to prevent GUI freezing
        thread = threading.Thread(target=self._run_automation, args=(data,), daemon=True)
        thread.start()

    def _set_busy(self, busy):
        """Enable or disable controls while an automation is running."""
        self.busy = busy
        state = tk.DISABLED if busy else tk.NORMAL
        self.pharmacy_combo.config(state=tk.DISABLED if busy else "readonly")
        for button in self.action_buttons:
            try:
                button.config(state=state)
            except tk.TclError:
                pass

    def _run_automation(self, data):
        """Worker thread: run the selected pathway automation."""
        pathway = data.pop("pathway")
        info = PATHWAYS[pathway]
        pharmacy = data.get("pharmacy")
        error_message = None

        # All Tkinter calls from this thread go through root.after()
        self.root.after(0, self.show_progress, f"Running {info['title']} automation...")

        try:
            info["runner"](**data)
        except Exception as e:
            error_message = str(e)
            self._log_error(pathway, traceback.format_exc())

        if error_message is None:
            self.root.after(0, self._on_success, info["title"], pharmacy)
        else:
            self.root.after(0, self._on_error, error_message)
        self.root.after(0, self._on_finished)

    def _log_error(self, pathway, details):
        """Append full error details to the local error log for troubleshooting."""
        try:
            ERROR_LOG.parent.mkdir(parents=True, exist_ok=True)
            stamp = datetime.datetime.now().isoformat(timespec="seconds")
            with open(ERROR_LOG, "a", encoding="utf-8") as fh:
                fh.write(f"\n[{stamp}] Pathway: {pathway}\n{details}\n")
        except OSError:
            pass

    def _on_success(self, title, pharmacy):
        self.hide_progress()
        name = pharmacy["name"] if pharmacy else "the selected pharmacy"
        messagebox.showinfo(
            "Success",
            f"NHS {title} form completed successfully for {name}!\n\n"
            "Review the browser window and close it when you are done.",
        )

    def _on_error(self, error_message):
        self.hide_progress()
        messagebox.showerror(
            "Error",
            "An error occurred during automation:\n"
            f"{error_message}\n\n"
            f"Full details were saved to:\n{ERROR_LOG}",
        )

    def _on_finished(self):
        self.hide_progress()
        self._set_busy(False)


def get_pharmacy_by_name(name):
    for pharmacy in PHARMACIES:
        if pharmacy["name"] == name:
            return pharmacy
    return None


if __name__ == "__main__":
    root = tk.Tk()
    app = Pharmacy111GUI(root)
    root.mainloop()
