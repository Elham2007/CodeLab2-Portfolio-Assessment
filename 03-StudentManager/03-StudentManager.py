import os                          # used to build a reliable path to the data file
import tkinter as tk               # the GUI toolkit
import tkinter.font as tkfont      # lets us check which fonts are installed
from tkinter import messagebox     # pop-up dialogs for errors and hints

# Locate the data file next to this script, wherever it is run from.
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "studentMarks.txt")
TOTAL_MARKS = 160  # 60 coursework marks + 100 exam marks

# Window icon: a PNG saved next to this script (rename your image to match).
ICON_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "your_icon.png")

# Theme: a classroom. Kraft-paper menu on the left, chalkboard on the right.
# Change the colours here and the whole app updates.
DESK = "#0F211E"       # dark frame around the chalkboard
BOARD = "#16302B"      # chalkboard green
CHALK = "#EDEDE4"      # chalk white (main output text)
DIM = "#9DB5AD"        # faded chalk for labels and hints
KRAFT = "#EFE6D2"      # kraft-paper menu background
INK = "#2B2A26"        # dark text on light backgrounds
YELLOW = "#F2C94C"     # chalk yellow: titles, "view all" button
MINT = "#7FD1B9"       # lookup button
ORANGE = "#F29E4C"     # highest button
BLUE = "#8EB8E5"       # lowest button
SAND = "#D9D2BF"       # quit button

# Each grade has its own chalk colour (used for the grade chip and progress bar)
# and a short description.
GRADE_COLOURS = {"A": YELLOW, "B": "#8FD694", "C": BLUE, "D": ORANGE, "F": "#EF6F6C"}
GRADE_WORDS = {"A": "Excellent", "B": "Very good", "C": "Good",
               "D": "Satisfactory", "F": "Needs support"}

# Fonts are chosen once the window exists (see initFonts).
HEAD = UI = MONO = "Helvetica"


def pickFont(*names):
    """Return the first installed font from the list, or a safe default."""
    installed = set(tkfont.families())
    for name in names:
        if name in installed:
            return name
    return "Helvetica"

ICON_DATA = (
    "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"
    "m+Pz/wdf6vFlVgbhnwAAAABJRU5ErkJggg=="
)


def setWindowIcon(window):
    """Use your_icon.png as the window icon; fall back to the built-in icon."""
    icon = None
    try:
        icon = tk.PhotoImage(file=ICON_FILE)             # your own PNG, if present
    except tk.TclError:
        try:
            icon = tk.PhotoImage(data=ICON_DATA)         # built-in icon
        except tk.TclError:
            return                                       # give up: default icon
    window.iconphoto(False, icon)    # False = this window only
    window.icon_image = icon         # keep a reference so Tkinter does not discard it


def initFonts():
    """Pick a handwritten-style font for headings, a clean one for the menu and a mono for tables."""
    global HEAD, UI, MONO
    HEAD = pickFont("Segoe Print", "Chalkboard SE", "Marker Felt", "Bradley Hand", "Georgia")
    UI = pickFont("Segoe UI", "Avenir Next", "Helvetica Neue", "DejaVu Sans")
    MONO = pickFont("Cascadia Mono", "Consolas", "Menlo", "DejaVu Sans Mono", "Courier New")

# Data handling (no GUI code here, which keeps the logic easy to test)

def gradeFor(percentage):
    """Convert an overall percentage into a letter grade."""
    if percentage >= 70:
        return "A"
    if percentage >= 60:
        return "B"
    if percentage >= 50:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"


def loadStudents(path):
    """Read the file and return a list of student dictionaries."""
    students = []
    with open(path, "r", encoding="utf-8") as file:
        # Strip each line and ignore completely blank ones.
        lines = [line.strip() for line in file if line.strip()]

    # Line 1 is the declared number of students; the rest are records.
    # (We trust the records themselves in case the count is wrong.)
    for line in lines[1:]:
        parts = [p.strip() for p in line.split(",")]
        if len(parts) != 6:
            continue  # skip malformed lines
        code, name = parts[0], parts[1]
        try:
            # Convert the four mark fields to integers in one go.
            m1, m2, m3, exam = (int(p) for p in parts[2:])
        except ValueError:
            continue  # skip lines where a mark is not a number
        students.append(makeStudent(code, name, m1, m2, m3, exam))
    return students


def makeStudent(code, name, m1, m2, m3, exam):
    """Build one student dictionary. Everything is calculated once here so
    every menu option can reuse it."""
    coursework = m1 + m2 + m3             # out of 60
    total = coursework + exam             # out of 160
    percentage = total / TOTAL_MARKS * 100
    return {
        "code": code, "name": name,
        "marks": (m1, m2, m3),            # kept so the record can be saved back to the file
        "coursework": coursework, "exam": exam,
        "total": total, "percentage": percentage,
        "grade": gradeFor(percentage),
    }


def saveStudents(path, students):
    """Write every student back to the data file in the original format:
    first line = number of students, then one 'code,name,m1,m2,m3,exam' line each."""
    with open(path, "w", encoding="utf-8") as file:
        file.write(f"{len(students)}\n")
        for s in students:
            m1, m2, m3 = s["marks"]
            file.write(f"{s['code']},{s['name']},{m1},{m2},{m3},{s['exam']}\n")


def parseMark(text, label, maximum):
    """Convert text to a whole number between 0 and maximum, or raise ValueError
    with a friendly message."""
    try:
        value = int(text.strip())
    except ValueError:
        raise ValueError(f"{label} must be a whole number.")
    if not 0 <= value <= maximum:
        raise ValueError(f"{label} must be between 0 and {maximum}.")
    return value


def progressBar(percentage, width=14):
    """Return a text progress bar such as '███████░░░░░░░' for a percentage."""
    filled = round(percentage / 100 * width)
    return "█" * filled + "░" * (width - filled)


def formatStudent(s):
    """Return a report card for one student as (text, tag) pieces for the output area."""
    grade = s["grade"]
    return [
        (f"{s['name']}\n", "title"),
        (f"Student ID  {s['code']}\n\n", "dim"),
        ("Coursework    ", "label"), (f"{s['coursework']} / 60\n", "bold"),
        ("Exam          ", "label"), (f"{s['exam']} / 100\n", "bold"),
        ("Total score   ", "label"), (f"{s['total']} / {TOTAL_MARKS}\n", "bold"),
        ("Percentage    ", "label"), (f"{s['percentage']:.1f}%  ", "bold"),
        (progressBar(s["percentage"], 20) + "\n", f"bar_{grade}"),
        ("Grade         ", "label"), (f"  {grade}  ", f"grade_{grade}"),
        (f"  {GRADE_WORDS[grade]}\n", "dim"),
    ]

# GUI

class StudentManagerApp:
    """The main window: a menu on the left and a chalkboard on the right."""

    def __init__(self, root, students):
        self.root = root
        self.students = students

        initFonts()
        root.title("Student Manager")
        setWindowIcon(root)        # show the PNG icon in the title bar / taskbar
        root.geometry("960x700")
        root.configure(bg=DESK)

        # --- Left frame: kraft-paper menu ---
        menu = tk.Frame(root, padx=14, pady=14, bg=KRAFT)
        menu.pack(side="left", fill="y")

        # A little mortarboard (graduation cap) drawn with shapes instead of an emoji.
        logo = tk.Canvas(menu, width=64, height=46, bg=KRAFT, highlightthickness=0)
        logo.create_polygon(32, 4, 62, 17, 32, 30, 2, 17, fill=INK, outline="")       # flat top
        logo.create_polygon(14, 24, 14, 35, 32, 43, 50, 35, 50, 24, 32, 31,
                            fill="#4A4A42", outline="")                                # cap base
        logo.create_line(58, 18, 58, 36, fill=YELLOW, width=3)                         # tassel cord
        logo.create_oval(54, 34, 62, 44, fill=YELLOW, outline="")                      # tassel end
        logo.pack()
        tk.Label(menu, text="Campus Records", font=(HEAD, 16, "bold"),
                 bg=KRAFT, fg=INK).pack(pady=(2, 14))

        # Option 1.
        self.makeButton(menu, "1. View all records", YELLOW, self.viewAll).pack(pady=4)

        # Option 2: label + search box + button.
        tk.Label(menu, text="2. Individual record\n(name or ID)", font=(UI, 10),
                 bg=KRAFT, fg=INK).pack(pady=(18, 4))
        self.search_entry = tk.Entry(menu, width=26, font=(UI, 10), bg="white", fg=INK,
                                     insertbackground=INK, relief="flat",
                                     highlightthickness=2, highlightbackground=SAND,
                                     highlightcolor=INK)
        self.search_entry.pack(pady=2, ipady=3)
        # Pressing Enter in the box works the same as clicking the button.
        self.search_entry.bind("<Return>", lambda e: self.viewIndividual())
        self.makeButton(menu, "Find student", MINT, self.viewIndividual).pack(pady=(6, 4))

        # Options 3 and 4.
        tk.Label(menu, text="", bg=KRAFT).pack()
        self.makeButton(menu, "3. Highest total score", ORANGE, self.showHighest).pack(pady=4)
        self.makeButton(menu, "4. Lowest total score", BLUE, self.showLowest).pack(pady=4)

        # Options 5, 6 and 7.
        tk.Label(menu, text="", bg=KRAFT).pack()
        self.makeButton(menu, "5. Add student record", "#B7E4A8", self.addStudent).pack(pady=4)
        self.makeButton(menu, "6. Delete student record", "#EF9A97", self.deleteStudent).pack(pady=4)
        self.makeButton(menu, "7. Sort student records", "#C9B6E4", self.sortStudents).pack(pady=4)

        # Quit button pinned to the bottom of the menu.
        self.makeButton(menu, "Quit", SAND, self.quitApp).pack(side="bottom", pady=4)

        # --- Right frame: read-only chalkboard with a scrollbar ---
        output = tk.Frame(root, padx=14, pady=14, bg=DESK)
        output.pack(side="right", fill="both", expand=True)
        scrollbar = tk.Scrollbar(output)
        scrollbar.pack(side="right", fill="y")

        # A Text widget supports multi-line output; the monospaced font keeps
        # table columns lined up. It is disabled so users cannot edit it.
        self.text = tk.Text(output, font=(MONO, 11), wrap="none",
                            yscrollcommand=scrollbar.set, state="disabled",
                            bg=BOARD, fg=CHALK, relief="flat", padx=18, pady=16,
                            spacing1=2, spacing3=2, highlightthickness=3,
                            highlightbackground="#8B6B43")      # wooden board frame
        self.text.pack(fill="both", expand=True)
        scrollbar.config(command=self.text.yview)   # link the scrollbar to the text
        self.setupTags()

        # Welcome message shown on start-up.
        self.show(("Welcome back\n\n", "title"),
                  f"{len(students)} student records loaded.\n"
                  "Choose an option from the menu to begin.")

    def setupTags(self):
        """Create the text styles (tags) used in the output area."""
        t = self.text
        t.tag_config("title", font=(HEAD, 18, "bold"), foreground=YELLOW)
        t.tag_config("head", font=(MONO, 11, "bold"), foreground=YELLOW)
        t.tag_config("label", foreground=DIM)
        t.tag_config("dim", foreground=DIM)
        t.tag_config("bold", font=(MONO, 11, "bold"), foreground=CHALK)
        for grade, colour in GRADE_COLOURS.items():
            # The grade "chip" is dark text on a coloured background; the
            # progress bar uses the same colour as plain text.
            t.tag_config(f"grade_{grade}", font=(MONO, 11, "bold"),
                         foreground=BOARD, background=colour)
            t.tag_config(f"bar_{grade}", foreground=colour)

    @staticmethod
    def makeButton(parent, text, colour, command):
        """Create a flat button that darkens slightly when hovered."""
        button = tk.Button(parent, text=text, width=24, font=(UI, 10, "bold"),
                           bg=colour, fg=INK, activebackground=INK, activeforeground=KRAFT,
                           relief="flat", bd=0, pady=6, cursor="hand2", command=command)
        button.bind("<Enter>", lambda e: button.config(bg=INK, fg=KRAFT))
        button.bind("<Leave>", lambda e: button.config(bg=colour, fg=INK))
        return button

    def show(self, *parts):
        """Replace the board with new text. Each part is a string or a (text, tag) pair."""
        self.text.config(state="normal")    # unlock so we can change the text
        self.text.delete("1.0", tk.END)     # clear the old contents
        for part in parts:
            if isinstance(part, tuple):
                self.text.insert(tk.END, part[0], part[1])
            else:
                self.text.insert(tk.END, part)
        self.text.config(state="disabled")  # lock again to prevent editing

    def quitApp(self):
        """Say goodbye, then close the application."""
        messagebox.showinfo("Class dismissed", "See you next time!")
        self.root.destroy()

    # --- Option 1 ---
    def viewAll(self):
        """Show every student in a table plus class size and average."""
        self.showTable("All student records")

    def showTable(self, title):
        """Draw the student table in the current list order (used by options 1 and 7)."""
        if not self.students:
            self.show(("No records\n\n", "title"), "There are no student records to show.")
            return
        # Header row; "<20" means left-align in 20 chars, ">5" right-align in 5.
        header = (f"{'Name':<20}{'ID':<8}{'CW':>5}{'Exam':>6}{'%':>8}  "
                  f"{'Grade':<5}  Progress\n")
        rule = "─" * 70 + "\n"
        parts = [(title + "\n\n", "title"), (header, "head"), (rule, "dim")]
        for s in self.students:
            g = s["grade"]
            parts.append(f"{s['name'][:19]:<20}{s['code']:<8}{s['coursework']:>5}"
                         f"{s['exam']:>6}{s['percentage']:>8.1f}  ")
            parts.append((f"  {g}  ", f"grade_{g}"))                  # coloured grade chip
            parts.append(("  " + progressBar(s["percentage"]) + "\n", f"bar_{g}"))
        # Average of every student's overall percentage.
        average = sum(s["percentage"] for s in self.students) / len(self.students)
        parts += [(rule, "dim"),
                  ("Class size          ", "label"), (f"{len(self.students)}\n", "bold"),
                  ("Average percentage  ", "label"), (f"{average:.1f}%\n\n", "bold"),
                  ("CW = coursework out of 60, Exam out of 100, % is out of 160 total marks.", "dim")]
        self.show(*parts)

    # --- Option 2 ---
    def viewIndividual(self):
        """Find a student by exact ID or by (partial, case-insensitive) name."""
        query = self.search_entry.get().strip().lower()
        if not query:
            messagebox.showinfo("Search", "Type a student name or ID first.")
            return

        # Match on exact ID, or on any part of the name.
        matches = [s for s in self.students
                   if s["code"].lower() == query or query in s["name"].lower()]
        if not matches:
            self.show(("No match found\n\n", "title"),
                      f"No student matches '{query}'.\nCheck the spelling or try the student ID.")
            return

        parts = []
        for i, s in enumerate(matches):
            if i:
                parts.append(("\n" + "─" * 44 + "\n\n", "dim"))   # divider between students
            parts.extend(formatStudent(s))
        self.show(*parts)

    # --- Options 3 and 4 ---
    def showHighest(self):
        """max() with a key function finds the student with the biggest total."""
        if not self.students:
            self.show(("No records\n\n", "title"), "There are no student records.")
            return
        best = max(self.students, key=lambda s: s["total"])
        self.show(("Top of the class\n\n", "title"), *formatStudent(best))

    def showLowest(self):
        """min() with a key function finds the student with the smallest total."""
        if not self.students:
            self.show(("No records\n\n", "title"), "There are no student records.")
            return
        worst = min(self.students, key=lambda s: s["total"])
        self.show(("Lowest total score\n\n", "title"), *formatStudent(worst))

    # --- Dialog helper ---
    def makeDialog(self, title):
        """Create a small kraft-paper pop-up window that blocks the main window."""
        win = tk.Toplevel(self.root)
        win.title(title)
        win.configure(bg=KRAFT, padx=16, pady=14)
        win.resizable(False, False)
        win.transient(self.root)       # keep it on top of the main window
        setWindowIcon(win)             # same PNG icon as the main window
        win.bind("<Escape>", lambda e: win.destroy())
        return win

    # --- Option 5 ---
    def addStudent(self):
        """Open a form, validate it, add the student and save the file."""
        win = self.makeDialog("Add student record")
        tk.Label(win, text="New student", font=(HEAD, 14, "bold"),
                 bg=KRAFT, fg=INK).grid(row=0, column=0, columnspan=2, pady=(0, 10))

        fields = [("Student ID", "code"), ("Name", "name"),
                  ("Coursework 1 (out of 20)", "m1"), ("Coursework 2 (out of 20)", "m2"),
                  ("Coursework 3 (out of 20)", "m3"), ("Exam (out of 100)", "exam")]
        entries = {}
        for row, (label, key) in enumerate(fields, start=1):
            tk.Label(win, text=label, font=(UI, 10), bg=KRAFT, fg=INK,
                     anchor="w").grid(row=row, column=0, sticky="w", padx=(0, 10), pady=4)
            entry = tk.Entry(win, width=24, font=(UI, 10), bg="white", fg=INK,
                             insertbackground=INK, relief="flat", highlightthickness=2,
                             highlightbackground=SAND, highlightcolor=INK)
            entry.grid(row=row, column=1, pady=4, ipady=3)
            entries[key] = entry
        entries["code"].focus_set()

        def submit():
            code = entries["code"].get().strip()
            name = entries["name"].get().strip()
            if not code or not name:
                messagebox.showerror("Add student", "Please enter both an ID and a name.", parent=win)
                return
            if "," in code or "," in name:
                messagebox.showerror("Add student", "The ID and name cannot contain commas.", parent=win)
                return
            if any(s["code"].lower() == code.lower() for s in self.students):
                messagebox.showerror("Add student", f"A student with ID '{code}' already exists.", parent=win)
                return
            try:
                m1 = parseMark(entries["m1"].get(), "Coursework 1", 20)
                m2 = parseMark(entries["m2"].get(), "Coursework 2", 20)
                m3 = parseMark(entries["m3"].get(), "Coursework 3", 20)
                exam = parseMark(entries["exam"].get(), "Exam", 100)
            except ValueError as error:
                messagebox.showerror("Add student", str(error), parent=win)
                return

            student = makeStudent(code, name, m1, m2, m3, exam)
            self.students.append(student)
            try:
                saveStudents(DATA_FILE, self.students)
            except OSError as error:
                self.students.remove(student)          # undo so memory matches the file
                messagebox.showerror("Add student", f"Could not save the file:\n{error}", parent=win)
                return
            win.destroy()
            self.show(("Student added\n\n", "title"), *formatStudent(student),
                      (f"\nRecords in file: {len(self.students)}", "dim"))

        buttons = tk.Frame(win, bg=KRAFT)
        buttons.grid(row=len(fields) + 1, column=0, columnspan=2, pady=(12, 0))
        add_btn = self.makeButton(buttons, "Add student", "#B7E4A8", submit)
        add_btn.config(width=12)
        add_btn.pack(side="left", padx=4)
        cancel_btn = self.makeButton(buttons, "Cancel", SAND, win.destroy)
        cancel_btn.config(width=12)
        cancel_btn.pack(side="left", padx=4)
        win.bind("<Return>", lambda e: submit())
        win.grab_set()

    # --- Option 6 ---
    def deleteStudent(self):
        """Ask for a student ID in a pop-up, confirm, remove the record and save the file."""
        if not self.students:
            messagebox.showinfo("Delete student", "There are no records to delete.")
            return
        win = self.makeDialog("Delete student record")
        tk.Label(win, text="Delete a student", font=(HEAD, 14, "bold"),
                 bg=KRAFT, fg=INK).pack(pady=(0, 8))
        tk.Label(win, text="Enter the ID of the student to delete:", font=(UI, 10),
                 bg=KRAFT, fg=INK).pack(anchor="w")
        entry = tk.Entry(win, width=28, font=(UI, 10), bg="white", fg=INK,
                         insertbackground=INK, relief="flat", highlightthickness=2,
                         highlightbackground=SAND, highlightcolor=INK)
        entry.pack(pady=6, ipady=3)
        entry.focus_set()

        def submit():
            code = entry.get().strip().lower()
            if not code:
                messagebox.showinfo("Delete student", "Please type a student ID.", parent=win)
                return
            match = next((s for s in self.students if s["code"].lower() == code), None)
            if match is None:
                win.destroy()
                self.show(("No match found\n\n", "title"),
                          f"No student has the ID '{code}'.\nCheck the ID and try again.")
                return
            if not messagebox.askyesno("Confirm delete",
                                       f"Delete {match['name']} (ID {match['code']})?\n"
                                       "This cannot be undone.", parent=win):
                return

            position = self.students.index(match)
            self.students.remove(match)
            try:
                saveStudents(DATA_FILE, self.students)
            except OSError as error:
                self.students.insert(position, match)      # undo so memory matches the file
                messagebox.showerror("Delete student", f"Could not save the file:\n{error}", parent=win)
                return
            win.destroy()
            self.show(("Student deleted\n\n", "title"),
                      (f"{match['name']}", "bold"), (f"  (ID {match['code']})\n", "dim"),
                      f"\nRecords remaining: {len(self.students)}")

        buttons = tk.Frame(win, bg=KRAFT)
        buttons.pack(pady=(10, 0))
        delete_btn = self.makeButton(buttons, "Delete", "#EF9A97", submit)
        delete_btn.config(width=10)
        delete_btn.pack(side="left", padx=4)
        cancel_btn = self.makeButton(buttons, "Cancel", SAND, win.destroy)
        cancel_btn.config(width=10)
        cancel_btn.pack(side="left", padx=4)
        win.bind("<Return>", lambda e: submit())
        win.grab_set()

    # --- Option 7 ---
    def sortStudents(self):
        """Let the user choose what to sort by and in which order, then show the table."""
        if not self.students:
            messagebox.showinfo("Sort", "There are no records to sort.")
            return
        win = self.makeDialog("Sort student records")
        tk.Label(win, text="Sort records", font=(HEAD, 14, "bold"),
                 bg=KRAFT, fg=INK).pack(pady=(0, 8))

        sort_by = tk.StringVar(value="total")
        order = tk.StringVar(value="desc")
        choices = [("Total score", "total"), ("Name", "name"), ("Student ID", "code")]

        tk.Label(win, text="Sort by", font=(UI, 10, "bold"), bg=KRAFT, fg=INK).pack(anchor="w")
        for label, value in choices:
            tk.Radiobutton(win, text=label, variable=sort_by, value=value, font=(UI, 10),
                           bg=KRAFT, fg=INK, activebackground=KRAFT, selectcolor="white",
                           anchor="w").pack(fill="x")
        tk.Label(win, text="Order", font=(UI, 10, "bold"), bg=KRAFT, fg=INK).pack(anchor="w", pady=(8, 0))
        for label, value in [("Ascending (low to high, A to Z)", "asc"),
                             ("Descending (high to low, Z to A)", "desc")]:
            tk.Radiobutton(win, text=label, variable=order, value=value, font=(UI, 10),
                           bg=KRAFT, fg=INK, activebackground=KRAFT, selectcolor="white",
                           anchor="w").pack(fill="x")

        def apply():
            key = sort_by.get()
            if key == "total":
                keyFunc = lambda s: s["total"]
            else:
                keyFunc = lambda s: s[key].lower()      # case-insensitive text sort
            descending = order.get() == "desc"
            self.students.sort(key=keyFunc, reverse=descending)
            label = dict((v, l) for l, v in choices)[key]
            win.destroy()
            self.showTable(f"Sorted by {label} ({'descending' if descending else 'ascending'})")

        buttons = tk.Frame(win, bg=KRAFT)
        buttons.pack(pady=(12, 0))
        sort_btn = self.makeButton(buttons, "Sort", "#C9B6E4", apply)
        sort_btn.config(width=10)
        sort_btn.pack(side="left", padx=4)
        cancel_btn = self.makeButton(buttons, "Cancel", SAND, win.destroy)
        cancel_btn.config(width=10)
        cancel_btn.pack(side="left", padx=4)
        win.bind("<Return>", lambda e: apply())
        win.grab_set()


def main():
    """Load the data, then start the app (or show an error if loading fails)."""
    root = tk.Tk()
    try:
        students = loadStudents(DATA_FILE)
    except FileNotFoundError:
        messagebox.showerror("File not found", f"Could not find:\n{DATA_FILE}")
        root.destroy()
        return

    if not students:
        messagebox.showerror("No data", "studentMarks.txt contains no valid records.")
        root.destroy()
        return

    StudentManagerApp(root, students)
    root.mainloop()        # start Tkinter's event loop


if __name__ == "__main__":
    main()