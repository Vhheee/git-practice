from pathlib import Path
import subprocess
import tkinter as tk
from tkinter import messagebox
import webbrowser

PROJECT_FOLDER = Path(__file__).parent
GITHUB_URL = "https://github.com/Vhheee/git-practice"


def push_to_github():
  # Get the message from the text box, or use a default if empty
  message = msg_entry.get().strip()
  if not message:
    message = "Quick update from Python app"

  status_label.config(text="Pushing to GitHub...", fg="#0969da")
  window.update()

  try:
    subprocess.run(["git", "add", "."], cwd=PROJECT_FOLDER, check=True)
    subprocess.run(
        ["git", "commit", "-m", message], cwd=PROJECT_FOLDER, check=False
    )

    result = subprocess.run(
        ["git", "push", "origin", "main"],
        cwd=PROJECT_FOLDER,
        capture_output=True,
        text=True,
    )

    if result.returncode == 0:
      status_label.config(text="✔ Pushed online!", fg="#1a7f37")
      msg_entry.delete(0, tk.END)  # Clear the text box after pushing
    else:
      status_label.config(text="⚠ Check Git message", fg="#cf222e")
      messagebox.showerror("Git Message", result.stderr)

  except Exception as e:
    status_label.config(text="⚠ System error", fg="#cf222e")
    messagebox.showerror("Error", str(e))


def open_github():
  webbrowser.open(GITHUB_URL)


# Build the window
window = tk.Tk()
window.title("Git Project Manager")
window.geometry("340x230")

tk.Label(
    window, text="What did you change? (Commit message):", pady=8
).pack()

# Text box for custom message
msg_entry = tk.Entry(window, width=40, font=("Segoe UI", 10))
msg_entry.pack(pady=4)

# Push button
tk.Button(
    window,
    text="Push Online",
    command=push_to_github,
    bg="#2ea44f",
    fg="white",
    font=("Segoe UI", 10, "bold"),
    width=20,
    pady=6,
).pack(pady=10)

# Open in browser button
tk.Button(
    window,
    text="Open on GitHub",
    command=open_github,
    bg="#f6f8fa",
    fg="#24292f",
    font=("Segoe UI", 9),
    width=20,
    pady=4,
).pack()

# Live status text at the bottom
status_label = tk.Label(window, text="Ready", fg="gray", pady=10)
status_label.pack()

window.mainloop()
 