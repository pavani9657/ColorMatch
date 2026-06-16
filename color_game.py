import tkinter as tk
import random

colors = [
    'Red', 'Blue', 'Green', 'Pink', 'Black',
    'Yellow', 'Orange', 'Purple', 'Brown', 'White'
]

score = 0
time_left = 30
game_running = False


def start_game(event=None):
    global game_running, score, time_left

    # Start or restart the game
    if not game_running:
        score = 0
        time_left = 30

        score_label.config(text=f"Score: {score}")
        time_left_label.config(text=f"Time left: {time_left}")

        game_running = True
        countdown()
        next_color()
    else:
        next_color()


def next_color():
    global score, time_left

    if time_left > 0:
        entry.focus_set()

        # Check previous answer
        if entry.get().lower() == colors_display['fg'].lower():
            score += 1

        entry.delete(0, tk.END)

        random.shuffle(colors)

        # Display a random word with a random font color
        colors_display.config(
            text=colors[0],
            fg=colors[1]
        )

        score_label.config(text=f"Score: {score}")


def countdown():
    global time_left, game_running

    if time_left > 0:
        time_left -= 1
        time_left_label.config(text=f"Time left: {time_left}")

        # Call countdown again after 1 second
        window.after(1000, countdown)
    else:
        colors_display.config(
            text="Game Over!",
            fg="black"
        )

        game_running = False
        score_label.config(text=f"Final Score: {score}")
        entry.delete(0, tk.END)


# Create main window
window = tk.Tk()
window.title("Color Game")
window.geometry("700x600")

# Instructions
instructions = tk.Label(
    window,
    text="\nWELCOME\n\nCOLOUR MATCH!\n\n(Type the colour, not the word)\n",
    font=('Helvetica', 18)
)
instructions.pack()

# Score label
score_label = tk.Label(
    window,
    text="=> Press Enter to start",
    font=('Helvetica', 12)
)
score_label.pack()

# Timer label
time_left_label = tk.Label(
    window,
    text="Time left: 30",
    font=('Helvetica', 12)
)
time_left_label.pack()

# Color display label
colors_display = tk.Label(
    window,
    font=('Helvetica', 60)
)
colors_display.pack()

# Input box
entry = tk.Entry(
    window,
    font=('Helvetica', 16)
)
entry.pack()

# Press Enter to start / continue
entry.bind('<Return>', start_game)

# Run the application
window.mainloop()