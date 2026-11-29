import os                          # used to find the icon file next to this script
import random                      # used to generate random numbers, operations and messages
import tkinter as tk               # the GUI toolkit
import tkinter.font as tkfont      # lets us check which fonts are installed
from tkinter import messagebox     # pop-up dialogs (used for the "play again?" prompt)

# Constants

TOTAL_QUESTIONS = 10       # number of problems in one game
FIRST_TRY_POINTS = 10      # points for a correct answer on the first attempt
SECOND_TRY_POINTS = 5      # points for a correct answer on the second attempt

# Each difficulty maps to the (min, max) range of the random numbers.
LEVELS = {
    "Easy": (0, 9),             # single-digit numbers
    "Moderate": (10, 99),       # double-digit numbers
    "Advanced": (1000, 9999),   # four-digit numbers
}

# Mission theme: each level gets a name, a short description and a button colour.
# Theme: a night-sky "mission control" screen. Change the colours here and the
# whole app updates.
SPACE = "#0B1026"         # deep night-sky background
PANEL = "#171E42"         # slightly lighter panel (answer box)
INK = "#E8ECFF"           # main text colour (soft white)
MUTED = "#8D97C7"         # secondary text and unvisited stations
CYAN = "#3DF2E0"          # correct on first try, Easy button
AMBER = "#FFB703"         # correct on second try, warnings, Moderate button
PINK = "#FF4D8D"          # rocket marker, Advanced button
LIME = "#7CF29A"          # feedback text colour: correct answer
RED = "#FF6B6B"           # missed question, wrong answer feedback

LEVEL_INFO = {
    "Easy": ("Launch Pad", "single-digit numbers", CYAN),
    "Moderate": ("Low Orbit", "double-digit numbers", AMBER),
    "Advanced": ("Deep Space", "4-digit numbers", PINK),
}

# Colour of the grade badge on the results screen.
GRADE_COLOURS = {"A+": CYAN, "A": CYAN, "B": LIME, "C": AMBER, "D": AMBER, "F": RED}

# Colour of each station on the flight path, based on how the question went.
RESULT_COLOURS = {"first": CYAN, "second": AMBER, "miss": RED}

# Lists of messages; random.choice() picks a different one each time.
CORRECT_MESSAGES = ["Direct hit!", "Systems nominal!", "Navigator's instinct!",
                    "Stellar maths!", "Houston, we have a genius!"]
RETRY_MESSAGES = ["Course correction needed. Try again!", "Slightly off target. Re-aim!",
                  "Recalculate and retry!"]
WRONG_MESSAGES = ["Signal lost on that one.", "Tricky trajectory!", "Regroup for the next burn!"]

# Window icon: a PNG saved next to this script (rename your image to match).
ICON_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "your_icon.png")

# Global state (kept in one dictionary to keep the functions simple)

state = {
    "level": "Easy",         # difficulty chosen from the menu
    "score": 0,              # running score out of 100
    "question": 0,           # how many problems have been shown so far
    "attempt": 1,            # 1 = first try, 2 = second try
    "answer": 0,             # correct answer of the current problem
    "waiting_next": False,   # True after a question is finished (button becomes "Next")
    "in_quiz": False,        # True while the quiz screen is showing (for the Enter key)
    "results": [],           # "first" / "second" / "miss" for each finished question
}

ui = {}  # holds references to widgets that need updating while the quiz runs

def pickFont(*names):
    """Return the first installed font from the list, or a safe default."""
    installed = set(tkfont.families())
    for name in names:
        if name in installed:
            return name
    return "Helvetica"

ICON_DATA = (
    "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"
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

# Main window

root = tk.Tk()
root.title("Maths Quiz: Mission Control")
setWindowIcon(root)                # show the PNG icon in the title bar / taskbar
root.geometry("540x580")
root.resizable(False, False)       # fixed size keeps the layout tidy
root.configure(bg=SPACE)

# Fonts must be chosen after the window exists. Each list goes from the most
# characterful choice to the safest, so the app looks right on Windows

HEAD = pickFont("Bahnschrift", "Trebuchet MS", "Avenir Next", "Verdana", "DejaVu Sans")
MONO = pickFont("Consolas", "Menlo", "DejaVu Sans Mono", "Courier New")

# One frame holds whichever screen is showing (menu, quiz or results).
content = tk.Frame(root, padx=20, pady=16, bg=SPACE)
content.pack(fill="both", expand=True)


def clearFrame():
    """Remove every widget from the content frame before drawing a new screen."""
    for widget in content.winfo_children():
        widget.destroy()


def makeLabel(text="", size=12, bold=False, colour=INK, font=None):
    """Create a label that already uses the theme background and font."""
    weight = "bold" if bold else "normal"
    return tk.Label(content, text=text, font=(font or HEAD, size, weight), bg=SPACE, fg=colour)


def makeButton(text, colour, command, width=34):
    """Create a flat button that lights up white when the mouse hovers over it."""
    button = tk.Button(content, text=text, width=width, font=(HEAD, 12, "bold"),
                       bg=colour, fg=SPACE, activebackground=INK, activeforeground=SPACE,
                       relief="flat", bd=0, pady=8, cursor="hand2", command=command)
    button.bind("<Enter>", lambda e: button.config(bg=INK))
    button.bind("<Leave>", lambda e: button.config(bg=colour))
    return button


def makeBanner(title):
    """Draw a small star field with a title on top of it."""
    canvas = tk.Canvas(content, width=500, height=90, bg=SPACE, highlightthickness=0)
    rng = random.Random(42)          # fixed seed: the stars never move between screens
    for _ in range(70):
        x, y = rng.randint(0, 500), rng.randint(0, 90)
        size = rng.choice([1, 1, 1, 2])
        canvas.create_oval(x, y, x + size, y + size,
                           fill=rng.choice([INK, CYAN, AMBER, MUTED]), outline="")
    canvas.create_text(250, 45, text=title, font=(HEAD, 26, "bold"), fill=INK)
    return canvas


def drawTrack(canvas, current=None):
    """Draw the flight path: one station per question, plus the rocket marker."""
    canvas.delete("all")
    left, right, y = 30, 470, 38
    step = (right - left) / (TOTAL_QUESTIONS - 1)
    canvas.create_line(left, y, right, y, fill=MUTED, width=2, dash=(4, 4))
    for i in range(TOTAL_QUESTIONS):
        x = left + i * step
        if i < len(state["results"]):
            # Finished question: filled station, coloured by how it went.
            canvas.create_oval(x - 8, y - 8, x + 8, y + 8,
                               fill=RESULT_COLOURS[state["results"][i]], outline="")
        else:
            canvas.create_oval(x - 8, y - 8, x + 8, y + 8, outline=MUTED, width=2)
    if current is not None:
        # A pink arrow above the station that is currently active.
        x = left + current * step
        canvas.create_polygon(x, y - 12, x - 7, y - 28, x + 7, y - 28, fill=PINK, outline="")

# Required functions

def displayMenu():
    """Show the difficulty selection menu and reset the game state."""
    # Reset everything so a replay always starts from scratch.
    state.update(score=0, question=0, attempt=1, waiting_next=False,
                 in_quiz=False, results=[])
    clearFrame()

    makeBanner("MATHS QUIZ").pack(pady=(0, 4))
    makeLabel("Ten calculations stand between you and the stars.", 11, colour=MUTED).pack()
    makeLabel("Choose your destination", 14, True).pack(pady=(18, 10))

    for level, (place, detail, colour) in LEVEL_INFO.items():
        # lvl=level captures the current value, otherwise every button would
        # start the last level in the loop.
        makeButton(f"{place}  -  {level} ({detail})", colour,
                   lambda lvl=level: startQuiz(lvl)).pack(pady=7)


def randomInt(level):
    """Return a random integer suited to the chosen difficulty level."""
    low, high = LEVELS[level]          # look up the allowed range for this level
    return random.randint(low, high)   # randint includes both end points


def decideOperation():
    """Randomly choose between addition and subtraction."""
    return random.choice(["+", "-"])


def displayProblem():
    """Generate a new problem and show it on screen."""
    state["question"] += 1        # move on to the next question number
    state["attempt"] = 1          # every new question starts on attempt 1
    state["waiting_next"] = False

    num1 = randomInt(state["level"])
    num2 = randomInt(state["level"])
    operation = decideOperation()

    # Work out and store the correct answer so isCorrect() can check it later.
    state["answer"] = num1 + num2 if operation == "+" else num1 - num2

    # Update the widgets instead of rebuilding the screen (faster, no flicker).
    ui["progress"].config(text=f"Question {state['question']} of {TOTAL_QUESTIONS}")
    drawTrack(ui["track"], state["question"] - 1)
    ui["problem"].config(text=f"{num1} {operation} {num2} = ?")
    ui["feedback"].config(text="")
    ui["score"].config(text=f"Score  {state['score']}")
    ui["submit"].config(text="Launch answer")

    # Re-enable and clear the entry box, then put the cursor in it.
    ui["entry"].config(state="normal")
    ui["entry"].delete(0, tk.END)
    ui["entry"].focus_set()


def isCorrect(user_answer):
    """Return True if the user's answer matches the current problem's answer."""
    return user_answer == state["answer"]


def displayResults():
    """Show the final score out of 100 with a grade, then offer to play again."""
    state["in_quiz"] = False
    score = state["score"]
    grade, message = gradeFor(score)
    colour = GRADE_COLOURS[grade]

    clearFrame()
    makeBanner("MISSION COMPLETE").pack(pady=(0, 4))
    makeLabel(f"Destination: {LEVEL_INFO[state['level']][0]} ({state['level']})", 12,
              colour=MUTED).pack()

    # The flight path is shown again as a summary of the whole mission.
    summary = tk.Canvas(content, width=500, height=60, bg=SPACE, highlightthickness=0)
    summary.pack(pady=(10, 0))
    drawTrack(summary)

    # The grade sits inside a ring drawn on a canvas.
    badge = tk.Canvas(content, width=150, height=150, bg=SPACE, highlightthickness=0)
    badge.pack(pady=6)
    badge.create_oval(10, 10, 140, 140, outline=colour, width=6)
    badge.create_text(75, 75, text=grade, font=(HEAD, 46, "bold"), fill=colour)

    makeLabel(f"Final score: {score} / 100", 18, True, font=MONO).pack(pady=(4, 2))
    makeLabel(message, 13, colour=MUTED).pack(pady=4)
    root.update_idletasks()   # draw the results now so they are visible behind the dialog

    # Prompt the user to play again.
    if messagebox.askyesno("Play again?", "Mission logged. Would you like to fly again?"):
        displayMenu()          # back to the difficulty menu
    else:
        messagebox.showinfo("Mission over", "Thanks for flying with us. See you in orbit!")
        root.destroy()         # close the program

# Helper functions

def gradeFor(score):
    """Convert a score out of 100 into a (letter grade, message) pair."""
    if score >= 90:
        return "A+", "Mission accomplished. Commander material!"
    if score >= 80:
        return "A", "Excellent flying, Captain!"
    if score >= 70:
        return "B", "Solid orbit. Well done!"
    if score >= 60:
        return "C", "Safe landing. Good effort!"
    if score >= 50:
        return "D", "Rough landing, but you made it back."
    return "F", "Every astronaut starts on the ground. Launch again!"


def startQuiz(level):
    """Build the quiz screen and start the first problem."""
    state.update(level=level, score=0, question=0, in_quiz=True, results=[])
    clearFrame()

    # Progress, flight path and score at the top of the screen.
    ui["progress"] = makeLabel(size=12, colour=MUTED)
    ui["progress"].pack()
    ui["track"] = tk.Canvas(content, width=500, height=60, bg=SPACE, highlightthickness=0)
    ui["track"].pack(pady=(4, 0))
    ui["score"] = makeLabel(size=13, bold=True, colour=AMBER, font=MONO)
    ui["score"].pack()

    # The big arithmetic problem in the middle, in a monospaced font.
    ui["problem"] = makeLabel(size=34, bold=True, font=MONO)
    ui["problem"].pack(pady=16)

    # Entry box for the answer; the cyan border appears when it has focus.
    ui["entry"] = tk.Entry(content, font=(MONO, 20), width=10, justify="center",
                           bg=PANEL, fg=INK, insertbackground=CYAN, relief="flat",
                           disabledbackground=PANEL, disabledforeground=MUTED,
                           highlightthickness=2, highlightbackground=MUTED,
                           highlightcolor=CYAN)
    ui["entry"].pack()

    # Feedback message (correct / try again / wrong); wraplength stops it overflowing.
    ui["feedback"] = tk.Label(content, font=(HEAD, 12, "bold"), bg=SPACE, wraplength=440)
    ui["feedback"].pack(pady=12)

    # The same button is used for "Launch answer" and "Next question".
    ui["submit"] = makeButton("Launch answer", CYAN, onSubmit, width=20)
    ui["submit"].pack()

    # A smaller button under the main one lets the player abandon the quiz.
    ui["back"] = makeButton("Back to menu", MUTED, goBack, width=20)
    ui["back"].pack(pady=(10, 0))

    displayProblem()


def onSubmit():
    """Handle the Submit / Next button (also triggered by the Enter key)."""
    # After a finished question the same button moves on to the next one.
    if state["waiting_next"]:
        if state["question"] >= TOTAL_QUESTIONS:
            displayResults()      # that was the last question
        else:
            displayProblem()
        return

    # Make sure the input is a whole number (negative numbers are allowed).
    try:
        user_answer = int(ui["entry"].get().strip())
    except ValueError:
        ui["feedback"].config(text="Enter a whole number to launch your answer.", fg=AMBER)
        return

    if isCorrect(user_answer):
        # 10 points on the first attempt, 5 on the second.
        first_try = state["attempt"] == 1
        points = FIRST_TRY_POINTS if first_try else SECOND_TRY_POINTS
        state["score"] += points
        ui["feedback"].config(text=f"{random.choice(CORRECT_MESSAGES)}  +{points} points", fg=LIME)
        finishQuestion("first" if first_try else "second")
    elif state["attempt"] == 1:
        # Wrong on the first try: give one more chance.
        state["attempt"] = 2
        ui["feedback"].config(text=random.choice(RETRY_MESSAGES), fg=AMBER)
        ui["entry"].delete(0, tk.END)
    else:
        # Wrong on the second try: reveal the answer.
        ui["feedback"].config(
            text=f"{random.choice(WRONG_MESSAGES)} The answer was {state['answer']}.", fg=RED)
        finishQuestion("miss")


def finishQuestion(result):
    """Record the result, lock the entry box and turn the button into 'Next'."""
    state["waiting_next"] = True
    state["results"].append(result)                        # colours this question's station
    ui["score"].config(text=f"Score  {state['score']}")
    drawTrack(ui["track"], state["question"] - 1)
    ui["entry"].config(state="disabled")                   # stop further typing
    last = state["question"] >= TOTAL_QUESTIONS
    ui["submit"].config(text="See results" if last else "Next question")


def goBack():
    """Return to the difficulty menu after asking, because the score is lost."""
    if messagebox.askyesno("Back to menu", "Leave this quiz? Your progress will be lost."):
        displayMenu()          # displayMenu() also resets the game state


def onEnter(_event):
    """Allow the Enter key to act as the Submit / Next button during a quiz."""
    if state["in_quiz"]:
        onSubmit()

# Program entry point

if __name__ == "__main__":
    root.bind("<Return>", onEnter)   # listen for the Enter key anywhere in the window
    displayMenu()                    # show the difficulty menu first
    root.mainloop()                  # hand control to Tkinter's event loop