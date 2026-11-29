import os                          # used to build a reliable path to the jokes file
import random                      # used to pick a random joke
import tkinter as tk               # the GUI toolkit
import tkinter.font as tkfont      # lets us check which fonts are installed
from tkinter import messagebox     # error pop-ups

# Locate the jokes file next to this script, wherever it is run from.
JOKES_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "randomJokes.txt")

# Theme: a comedy-club stage with velvet curtains and a marquee sign.
# Change the colours here and the whole app updates.
BG = "#1A0B14"          # dark theatre wall
CURTAIN = "#8C2346"     # velvet curtain
CURTAIN_DARK = "#6B1A36"  # curtain folds
GOLD = "#F2C14E"        # marquee, face and primary button
BULB_OFF = "#5C4520"    # an unlit marquee bulb
CREAM = "#FFF1D6"       # the joke "card"
DARK = "#2B1220"        # text on light backgrounds
WINE = "#9E2A4D"        # punchline text
SPOTLIGHT = ("#2B1626", "#3A1D30", "#4C2540")   # glow rings behind the face, outer to inner
CORAL = "#E4572E"       # "Show Punchline" button
TEAL = "#6FB1A0"        # "Next Joke" button
PLUM = "#3A2433"        # "Quit" button

# Window icon: a PNG saved next to this script (rename your image to match).
ICON_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "your_icon.png")

# Greeting shown before any joke has been told.
GREETING = "Good evening, everyone! Press the button and I'll warm up the crowd."

# Fonts are chosen once the window exists (see initFonts).
HEAD = BODY = "Helvetica"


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


def initFonts():
    """Choose a serif for the stage text and a clean sans for the buttons."""
    global HEAD, BODY
    HEAD = pickFont("Georgia", "Palatino Linotype", "Palatino", "DejaVu Serif", "Times New Roman")
    BODY = pickFont("Trebuchet MS", "Segoe UI", "Avenir Next", "DejaVu Sans")


def loadJokes(path):
    """Read the jokes file and return a list of (setup, punchline) tuples."""
    jokes = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()                 # remove spaces and the newline
            # Skip blank or badly formatted lines (no question mark).
            if "?" not in line:
                continue
            # Split on the FIRST question mark only, so punchlines containing
            # a "?" are not cut short. The "?" is added back to the setup.
            setup, punchline = line.split("?", 1)
            jokes.append((setup.strip() + "?", punchline.strip()))
    return jokes


class JokeApp:
    """The joke assistant window: everything is drawn on one stage canvas."""

    WIDTH, HEIGHT = 620, 600

    def __init__(self, root, jokes):
        self.root = root
        self.jokes = jokes       # all jokes loaded from the file
        self.current = None      # the (setup, punchline) currently on screen
        self.bulbs = []          # canvas ids of the marquee bulbs
        self.phase = 0           # position of the "chasing" light pattern
        self.party = 0           # ticks of fast flashing left after a punchline
        self.after_id = None     # id of the scheduled animation tick

        initFonts()
        root.title("The Late Late Joke Show")
        setWindowIcon(root)        # show the PNG icon in the title bar / taskbar
        root.geometry(f"{self.WIDTH}x{self.HEIGHT}")
        root.resizable(False, False)
        root.configure(bg=BG)

        # The stage canvas holds the curtains, marquee and face. The joke
        # card and buttons are normal widgets placed on top of it.
        self.stage = tk.Canvas(root, width=self.WIDTH, height=self.HEIGHT,
                               bg=BG, highlightthickness=0)
        self.stage.pack()
        self.drawCurtains()
        self.drawMarquee()
        self.drawSpotlight()
        self.drawFace("idle")

        # --- Joke card: cream paper with a gold border ---
        card = tk.Frame(self.stage, bg=CREAM, padx=18, pady=10,
                        highlightthickness=3, highlightbackground=GOLD)
        # Label for the joke setup. wraplength makes long text wrap onto new
        # lines, and a fixed height stops the layout jumping around.
        self.setup_label = tk.Label(card, text=GREETING, font=(HEAD, 15, "bold"),
                                    wraplength=420, height=3, bg=CREAM, fg=DARK)
        self.setup_label.pack(pady=(8, 4))
        # Label for the punchline, shown below the setup (empty until revealed).
        self.punchline_label = tk.Label(card, text="", font=(HEAD, 15, "italic"),
                                        wraplength=420, height=3, bg=CREAM, fg=WINE)
        self.punchline_label.pack(pady=(4, 8))
        self.stage.create_window(self.WIDTH // 2, 222, window=card, width=480, anchor="n")

        # Buttons: four buttons arranged in a 2x2 grid
        buttons = tk.Frame(self.stage, bg=BG, padx=6, pady=6)

        # NOTE: button labels match the exercise brief exactly.
        self.tell_button = self.makeButton(
            buttons, "Alexa tell me a Joke", GOLD, DARK, self.tellJoke)
        self.tell_button.grid(row=0, column=0, padx=6, pady=6)

        # Starts disabled: there is no punchline until a joke has been told.
        self.punch_button = self.makeButton(
            buttons, "Show Punchline", CORAL, CREAM, self.showPunchline)
        self.punch_button.config(state="disabled")
        self.punch_button.grid(row=0, column=1, padx=6, pady=6)

        # Also disabled at first, because "next" only makes sense after a joke.
        self.next_button = self.makeButton(
            buttons, "Next Joke", TEAL, DARK, self.tellJoke)
        self.next_button.config(state="disabled")
        self.next_button.grid(row=1, column=0, padx=6, pady=6)

        self.quit_button = self.makeButton(buttons, "Quit", PLUM, CREAM, self.quitApp)
        self.quit_button.grid(row=1, column=1, padx=6, pady=6)
        self.stage.create_window(self.WIDTH // 2, 470, window=buttons, anchor="n")

        self.tick()   # start the marquee animation

    # Drawing helpers

    def drawCurtains(self):
        """Draw a velvet curtain down each side, plus a scalloped valance on top."""
        w, h = self.WIDTH, self.HEIGHT
        for i in range(6):                       # alternating stripes = curtain folds
            shade = CURTAIN if i % 2 == 0 else CURTAIN_DARK
            self.stage.create_rectangle(i * 10, 80, i * 10 + 10, h, fill=shade, outline="")
            self.stage.create_rectangle(w - 60 + i * 10, 80, w - 50 + i * 10, h,
                                        fill=shade, outline="")
        self.stage.create_rectangle(0, 78, w, 92, fill=CURTAIN, outline="")
        for x in range(0, w, 40):                # scallops along the bottom of the valance
            self.stage.create_oval(x, 80, x + 40, 106, fill=CURTAIN, outline=CURTAIN_DARK)

    def drawMarquee(self):
        """Draw the sign at the top with a row of bulbs above and below the title."""
        self.stage.create_rectangle(8, 6, self.WIDTH - 8, 74,
                                    fill="#2A0F1E", outline=GOLD, width=3)
        for y in (15, 65):
            for x in range(24, self.WIDTH - 12, 28):
                self.bulbs.append(self.stage.create_oval(x - 5, y - 5, x + 5, y + 5,
                                                         fill=BULB_OFF, outline=""))
        self.stage.create_text(self.WIDTH // 2, 40, text="The Late Late Joke Show",
                               font=(HEAD, 24, "bold italic"), fill=GOLD)

    def drawSpotlight(self):
        """Draw three glowing rings behind the face to look like a spotlight."""
        cx, cy = self.WIDTH // 2, 155
        for radius, colour in zip((88, 74, 60), SPOTLIGHT):
            self.stage.create_oval(cx - radius, cy - radius, cx + radius, cy + radius,
                                   fill=colour, outline="")

    def drawFace(self, mood):
        """Draw the comedian's face: 'idle', 'thinking' or 'laughing'."""
        c = self.stage
        c.delete("face")                          # remove the old face first
        cx, cy = self.WIDTH // 2, 155
        c.create_oval(cx - 42, cy - 42, cx + 42, cy + 42,
                      fill=GOLD, outline=CREAM, width=3, tags="face")

        if mood == "laughing":
            for dx in (-17, 17):                  # eyes squeezed shut (upside-down U shapes)
                c.create_arc(cx + dx - 9, cy - 20, cx + dx + 9, cy - 2, start=0, extent=180,
                             style="arc", outline=DARK, width=4, tags="face")
            c.create_arc(cx - 24, cy - 2, cx + 24, cy + 30, start=180, extent=180,
                         style="chord", fill=DARK, outline=DARK, tags="face")   # open mouth
            for dx in (-36, 36):                  # tears of laughter
                c.create_oval(cx + dx - 3, cy - 4, cx + dx + 3, cy + 8,
                              fill="#8FD3FE", outline="", tags="face")
        else:
            for dx in (-17, 17):                  # round eyes
                c.create_oval(cx + dx - 4, cy - 16, cx + dx + 4, cy - 8,
                              fill=DARK, outline="", tags="face")
            if mood == "thinking":
                c.create_line(cx + 8, cy - 28, cx + 26, cy - 34, fill=DARK, width=3,
                              tags="face")        # one raised eyebrow
                c.create_line(cx - 12, cy + 20, cx + 12, cy + 16, fill=DARK, width=3,
                              tags="face")        # unsure mouth
            else:
                c.create_arc(cx - 22, cy - 14, cx + 22, cy + 24, start=200, extent=140,
                             style="arc", outline=DARK, width=3, tags="face")   # smile

    def tick(self):
        """Animate the marquee: bulbs chase around, then flash fast after a punchline."""
        if self.party > 0:
            self.party -= 1
            lit = lambda i: (i + self.party) % 2 == 0     # every other bulb flips each tick
            delay = 90
        else:
            self.phase += 1
            lit = lambda i: (i - self.phase) % 3 == 0     # one bulb in three is lit
            delay = 220
        for i, bulb in enumerate(self.bulbs):
            self.stage.itemconfig(bulb, fill=GOLD if lit(i) else BULB_OFF)
        self.after_id = self.root.after(delay, self.tick)

    @staticmethod
    def makeButton(parent, text, colour, text_colour, command):
        """Create a flat button that turns cream when hovered (if it is enabled)."""
        button = tk.Button(parent, text=text, width=20, font=(BODY, 11, "bold"),
                           bg=colour, fg=text_colour, activebackground=CREAM,
                           activeforeground=DARK, disabledforeground="#9A8A92",
                           relief="flat", bd=0, pady=8, cursor="hand2", command=command)
        button.bind("<Enter>", lambda e: button.config(bg=CREAM)
                    if str(button["state"]) == "normal" else None)
        button.bind("<Leave>", lambda e: button.config(bg=colour))
        return button

    # ---- Button actions ----

    def tellJoke(self):
        """Pick a random joke (different from the last one) and show its setup."""
        # Exclude the current joke so the same one is not shown twice in a row;
        # "or self.jokes" is a fallback for files containing only one joke.
        choices = [j for j in self.jokes if j != self.current] or self.jokes
        self.current = random.choice(choices)

        self.setup_label.config(text=self.current[0])   # show the setup
        self.punchline_label.config(text="")            # hide the old punchline
        self.drawFace("thinking")                       # raised eyebrow while we wait
        self.punch_button.config(state="normal")        # allow revealing the new one
        self.next_button.config(state="normal")

    def showPunchline(self):
        """Reveal the punchline below the setup."""
        if self.current:
            self.punchline_label.config(text=self.current[1])
            self.drawFace("laughing")                   # laughing face
            self.party = 14                             # flash the marquee for a moment
            self.punch_button.config(state="disabled")  # can only be revealed once

    def quitApp(self):
        """Say goodbye, then close the application."""
        messagebox.showinfo("Goodnight!", "Thank you, you've been a wonderful audience!")
        if self.after_id:
            self.root.after_cancel(self.after_id)       # stop the marquee animation
        self.root.destroy()


def main():
    """Load the jokes, then start the app (or show an error if loading fails)."""
    root = tk.Tk()
    try:
        jokes = loadJokes(JOKES_FILE)
    except FileNotFoundError:
        messagebox.showerror("File not found", f"Could not find:\n{JOKES_FILE}")
        root.destroy()
        return

    if not jokes:
        messagebox.showerror("No jokes", "randomJokes.txt contains no valid jokes.")
        root.destroy()
        return

    JokeApp(root, jokes)
    root.mainloop()        # start Tkinter's event loop

if __name__ == "__main__":
    main()
