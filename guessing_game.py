import tkinter as tk

number = 25   

def check_guess():
    try:
        guess = int(entry.get())
        if guess < number:
            result.config(text="Too Low")
        elif guess > number:
            result.config(text="Too High")
        else:
            result.config(text="Correct! You guessed it")
    except:
        result.config(text="Enter a valid number")

root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("300x250")
root.resizable(False, False)

tk.Label(root, text="Guess a number (1-100)", font=("Arial", 12)).pack(pady=10)

entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)

tk.Button(root, text="Check", command=check_guess).pack(pady=10)

result = tk.Label(root, text="", font=("Arial", 12))
result.pack(pady=20)

root.mainloop()
