import tkinter as tk
import random

class GuessingGameGUI:
    def __init__(self, master):
        self.master = master
        master.title("Guessing Game Dashboard")
        master.geometry("300x250") # Set a fixed window size

        self.secret_number = random.randint(1, 100)
        self.attempts = 0

        # Instruction Label
        self.label_instruction = tk.Label(master, text="I'm thinking of a number between 1 and 100.", wraplength=280)
        self.label_instruction.pack(pady=10)

        # Input field for guess
        self.entry_guess = tk.Entry(master, width=20, justify='center')
        self.entry_guess.pack(pady=5)
        self.entry_guess.bind("<Return>", self.check_guess_event) # Allows pressing Enter to submit

        # Guess Button
        self.button_guess = tk.Button(master, text="Guess", command=self.check_guess)
        self.button_guess.pack(pady=5)

        # Feedback Label (Too high/Too low/Win)
        self.label_feedback = tk.Label(master, text="", fg="blue")
        self.label_feedback.pack(pady=5)

        # Attempts Counter Label
        self.label_attempts = tk.Label(master, text="Attempts: 0", font=("Arial", 10, "bold"))
        self.label_attempts.pack(pady=5)

    def check_guess_event(self, event):
        """Called when Enter key is pressed in the entry field."""
        self.check_guess()

    def check_guess(self):
        """Handles the logic for checking the user's guess."""
        try:
            guess_str = self.entry_guess.get()
            if not guess_str: # Handle empty input
                self.label_feedback.config(text="Please enter a number.", fg="red")
                return

            guess = int(guess_str)
            self.attempts += 1
            self.label_attempts.config(text=f"Attempts: {self.attempts}")

            if guess < self.secret_number:
                self.label_feedback.config(text="Too low! Try again.", fg="orange")
            elif guess > self.secret_number:
                self.label_feedback.config(text="Too high! Try again.", fg="orange")
            else:
                self.label_feedback.config(
                    text=f"Congratulations! You've guessed the number {self.secret_number} correctly!\nIt took you {self.attempts} attempts.",
                    fg="green"
                )
                self.button_guess.config(state=tk.DISABLED)  # Disable button after winning
                self.entry_guess.config(state=tk.DISABLED)    # Disable entry after winning

        except ValueError:
            self.label_feedback.config(text="Invalid input. Please enter a whole number.", fg="red")
        finally:
            self.entry_guess.delete(0, tk.END)  # Clear the input field

if __name__ == "__main__":
    root = tk.Tk()
    game_gui = GuessingGameGUI(root)
    root.mainloop()