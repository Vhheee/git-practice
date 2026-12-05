from pathlib import Path
import subprocess
import tkinter as tk
from tkinter import messagebox

# Automatically uses the folder where this Python file is saved
PROJECT_FOLDER = Path(__file__).parent

def push_to_github():
  try:
    # 1. Stage all changes
    subprocess.run(["git", "add", "."], cwd=PROJECT_FOLDER, check=True)

    # 2. Commit changes
    subprocess.run(
        ["git", "commit", "-m", "Update from Python app"],
        cwd=PROJECT_FOLDER,
        check=False,
    )

    # 3. Push to GitHub
    result = subprocess.run(
        ["git", "push", "origin", "main"],
        cwd=PROJECT_FOLDER,
        capture_output=True,
        text=True,
    )

    if result.returncode == 0:
      messagebox.showinfo("Success", "Changes pushed to GitHub!")
    else:
      messagebox.showerror("Git Message", result.stderr)

  except Exception as e:
    messagebox.showerror("Error", str(e))

# Build the window
window = tk.Tk()
window.title("Git Quick Pusher")
window.geometry("300x150")

tk.Label(window, text="Push git-practice to GitHub:", pady=15).pack()

tk.Button(
    window,
    text="Push Online",
    command=push_to_github,
    bg="#2ea44f",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    padx=20,
    pady=8,
).pack()

window.mainloop()
