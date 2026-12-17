import random
import time
import csv

# Exact RGB colours so the terminal theme can't change them
COLORS = {
    "red": "\033[38;2;255;0;0m",
    "green": "\033[38;2;0;200;0m",
    "blue": "\033[38;2;0;100;255m",
    "yellow": "\033[38;2;255;255;0m",
}
RESET = "\033[0m"
KEYS = {"r": "red", "g": "green", "b": "blue", "y": "yellow"}


def make_trials(n_each=20):
    trials = []
    words = list(COLORS)
    for _ in range(n_each):
        # congruent: word and ink match
        c = random.choice(words)
        trials.append({"word": c, "ink": c, "condition": "congruent"})
        # incongruent: word and ink differ
        w = random.choice(words)
        ink = random.choice([x for x in words if x != w])
        trials.append({"word": w, "ink": ink, "condition": "incongruent"})
    random.shuffle(trials)
    return trials


def run_trial(trial, num, total):
    input(f"\n[Round {num}/{total}] Press Enter when ready...")
    print(COLORS[trial["ink"]] + trial["word"].upper() + RESET)
    start = time.perf_counter()
    answer = input("Ink colour (r/g/b/y): ").strip().lower()
    rt = time.perf_counter() - start
    correct = KEYS.get(answer) == trial["ink"]
    return rt, answer, correct


def main():
    pid = input("Participant ID: ")
    trials = make_trials()
    with open(f"data_{pid}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["participant", "trial", "word", "ink",
                         "condition", "response", "correct", "rt"])
        for i, t in enumerate(trials, 1):
            rt, ans, ok = run_trial(t, i, len(trials))
            writer.writerow([pid, i, t["word"], t["ink"],
                             t["condition"], ans, ok, round(rt, 4)])
    print("Done! Thank you.")


main()