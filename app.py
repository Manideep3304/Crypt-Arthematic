
import customtkinter as ctk
import itertools
import re
import threading
import time
import random

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ---------- Data ----------
levels = {
    "Easy": ["SEND+MORE=MONEY","TWO+TWO=FOUR","EAT+THAT=APPLE"],
    "Medium": ["BASE+BALL=GAMES","CROSS+ROADS=DANGER","THIS+IS+HIS=CLAIM"],
    "Hard": ["FORTY+TEN+TEN=SIXTY","EARTH+AIR+FIRE+WATER=NATURE","NO+NO+TOO=LATE"],
    "Very Hard": [
        "SATURN+URANUS+NEPTUNE+PLUTO=PLANETS",
        "MERCURY+VENUS+EARTH+MARS=SYSTEM",
        "NORTH+SOUTH+EAST+WEST=WORLD"
    ]
}

all_puzzles = sum(levels.values(), [])

start_time = None
current_puzzle = None

# ---------- Logic ----------
def count_letters(puzzle):
    return len(set(re.sub(r'[\+=]', '', puzzle)))

def solve_crypto_steps(puzzle):
    words = re.split(r'\+|=', puzzle)
    letters = sorted(set("".join(words)))
    first_letters = {word[0] for word in words}

    for i, perm in enumerate(itertools.permutations(range(10), len(letters))):
        mapping = dict(zip(letters, perm))

        if any(mapping[ch] == 0 for ch in first_letters):
            continue

        if i % 2000 == 0:
            output.insert("end", f"Trying: {mapping}\n")
            output.see("end")

        nums = []
        for word in words:
            num = int("".join(str(mapping[ch]) for ch in word))
            nums.append(num)

        if sum(nums[:-1]) == nums[-1]:
            return "\n".join([f"{k} = {v}" for k, v in mapping.items()])

    return "❌ No solution found"

# ---------- Solver ----------
def run_solver():
    puzzle = entry.get().upper().replace(" ", "")

    count = count_letters(puzzle)
    info_label.configure(text=f"Unique Letters: {count}")

    if count > 10:
        output.delete("1.0","end")
        output.insert("end","❌ Too many letters (max 10)")
        return

    output.delete("1.0","end")
    output.insert("end","⏳ Solving with steps...\n\n")

    def task():
        result = solve_crypto_steps(puzzle)
        output.insert("end","\n\n✅ Solution:\n"+result)

    threading.Thread(target=task).start()

# ---------- Game ----------
def start_game():
    global start_time, current_puzzle
    valid = [p for p in all_puzzles if count_letters(p) <= 10]
    current_puzzle = random.choice(valid)
    entry.delete(0,"end")
    entry.insert(0,current_puzzle)
    start_time = time.time()
    output.delete("1.0","end")
    output.insert("end","🎮 Game Started!\n")

def finish_game():
    global start_time
    if not start_time:
        return
    t = round(time.time()-start_time,2)
    result = solve_crypto_steps(entry.get())
    output.insert("end",f"\n⏱ Time: {t}s\n\n{result}")
    start_time = None

# ---------- UI ----------
app = ctk.CTk()
app.geometry("900x550")
app.title("AI Crypt Solver FINAL")

# Sidebar
sidebar = ctk.CTkFrame(app, width=200)
sidebar.pack(side="left", fill="y")

ctk.CTkLabel(sidebar, text="🎮 Difficulty", font=("Arial",16,"bold")).pack(pady=10)

def load_puzzles(diff):
    for w in puzzle_frame.winfo_children():
        w.destroy()
    for p in levels[diff]:
        btn = ctk.CTkButton(puzzle_frame, text=p, command=lambda x=p: load_puzzle(x))
        btn.pack(pady=5)

def load_puzzle(p):
    entry.delete(0,"end")
    entry.insert(0,p)

for d in levels:
    ctk.CTkButton(sidebar, text=d, command=lambda x=d: load_puzzles(x)).pack(pady=5)

puzzle_frame = ctk.CTkFrame(sidebar)
puzzle_frame.pack(fill="both", expand=True)

# Main
frame = ctk.CTkFrame(app, corner_radius=20)
frame.pack(fill="both", expand=True, padx=20, pady=20)

ctk.CTkLabel(frame, text="🔐 AI Crypt Solver (FINAL)", font=("Arial",22,"bold")).pack(pady=10)

entry = ctk.CTkEntry(frame, width=400)
entry.pack(pady=10)

ctk.CTkButton(frame, text="Solve", command=run_solver).pack(pady=5)

game_frame = ctk.CTkFrame(frame)
game_frame.pack(pady=5)

ctk.CTkButton(game_frame, text="🎮 Start", command=start_game).pack(side="left", padx=5)
ctk.CTkButton(game_frame, text="🏁 Finish", command=finish_game).pack(side="left", padx=5)

info_label = ctk.CTkLabel(frame, text="Unique Letters:")
info_label.pack(pady=5)

output = ctk.CTkTextbox(frame, height=300)
output.pack(fill="both", expand=True, padx=10, pady=10)

app.mainloop()
