"""Random interview quiz from docs/qa-bank.md.

Usage:  python3 scripts/quiz.py 15          (15 questions, only from days you've reached)
        python3 scripts/quiz.py 30 --day 21 (pretend it's Day 21)

It asks questions you've failed or never seen first, then the rest at random.
Answer OUT LOUD, then press Enter to see your written answer and mark pass (y) or fail (n).
Results go to docs/qa-results.csv so the next quiz knows your weak spots.
"""

import csv
import random
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BANK = ROOT / "docs" / "qa-bank.md"
RESULTS = ROOT / "docs" / "qa-results.csv"
START = date(2026, 12, 14)


def load_bank():
    questions = []
    current = None
    for line in BANK.read_text(encoding="utf-8").splitlines():
        match = re.match(r"### \[Day (\d+)\] (.+)", line)
        if match:
            current = {"day": int(match.group(1)), "question": match.group(2).strip(), "answer": []}
            questions.append(current)
        elif line.startswith("## "):
            current = None
        elif current is not None:
            current["answer"].append(line)
    for q in questions:
        q["answer"] = "\n".join(q["answer"]).replace("_Answer:_", "").strip()
    return questions


def load_history():
    history = {}
    if RESULTS.exists():
        with RESULTS.open(encoding="utf-8") as f:
            for row in csv.DictReader(f):
                history[row["question"]] = row["result"]  # the latest result wins
    return history


def main():
    count = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else 15
    today = (date.today() - START).days + 1
    if "--day" in sys.argv:
        today = int(sys.argv[sys.argv.index("--day") + 1])

    history = load_history()
    unlocked = [q for q in load_bank() if q["day"] <= today]
    if not unlocked:
        print("No questions unlocked yet.")
        return
    weak = [q for q in unlocked if history.get(q["question"]) != "pass"]
    strong = [q for q in unlocked if history.get(q["question"]) == "pass"]
    random.shuffle(weak)
    random.shuffle(strong)
    picked = (weak + strong)[:count]

    print(f"Day {today}: {len(unlocked)} questions unlocked, {len(weak)} not yet passed. Asking {len(picked)}.\n")
    passed = 0
    new_rows = []
    for i, q in enumerate(picked, start=1):
        print(f"Q{i}/{len(picked)} [Day {q['day']}] {q['question']}")
        input("   ...answer out loud, then press Enter ")
        print("   Your written answer:", q["answer"] or "(none yet: write one tonight)")
        ok = input("   Pass? (y/n) ").strip().lower().startswith("y")
        passed += ok
        new_rows.append({"date": date.today().isoformat(), "question": q["question"], "result": "pass" if ok else "fail"})
        print()

    write_header = not RESULTS.exists()
    with RESULTS.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "question", "result"])
        if write_header:
            writer.writeheader()
        writer.writerows(new_rows)

    score = passed / len(picked) * 100
    print(f"Score: {passed}/{len(picked)} ({score:.0f}%). The readiness test needs 80%.")
    for row in new_rows:
        if row["result"] == "fail":
            print("  rewrite:", row["question"])


if __name__ == "__main__":
    main()
