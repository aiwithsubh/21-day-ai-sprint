"""Build data/curriculum.json, data/resources.json and data/features.json from scripts/plan_21.py.

Run:  python3 scripts/build_21.py
Then: python3 scripts/verify_links_21.py   (checks every link and writes http_status + verified_on)
"""

import json
import math
from datetime import date, timedelta
from pathlib import Path

from plan_21 import (AFTER_OVERRIDES, BREADTH, READINESS, DAYS, FEATURES, NEW_RESOURCES, START_DATE,
                     WHY_OVERRIDES)

ROOT = Path(__file__).resolve().parent.parent
OLD = json.loads((ROOT / "source" / "resources_45.json").read_text())
OLD_BY_ID = {r["id"]: r for r in OLD}

LEARN_BUILD_POOL = 150 + 210 + 120  # 10:30-13:00, 14:00-17:30, 19:00-21:00 on a full day


def fmt(minutes):
    h, m = divmod(int(minutes), 60)
    if h and m:
        return f"{h}h {m}m"
    return f"{h}h" if h else f"{m} min"


def clock(minutes_from_midnight):
    h, m = divmod(minutes_from_midnight, 60)
    return f"{h % 24:02d}:{m:02d}"


def rng(start, end):
    return f"{clock(start)}-{clock(end)}"


def round_up_15(minutes):
    return int(math.ceil(minutes / 15) * 15)


def resource(rid, day, order):
    if rid.startswith("N"):
        r = dict(NEW_RESOURCES[rid])
    else:
        old = OLD_BY_ID[rid]
        r = {k: old[k] for k in ("url", "title", "channel", "type", "duration", "plan_minutes", "why", "after_this_you_can")}
        if old.get("plan_note"):
            r["plan_note"] = old["plan_note"]
        if rid in WHY_OVERRIDES:
            r["why"] = WHY_OVERRIDES[rid]
        if rid in AFTER_OVERRIDES:
            r["after_this_you_can"] = AFTER_OVERRIDES[rid]
    r.update(day=day, order=order, source_id=rid, http_status=None, verified_on=None)
    return r


def full_day_schedule(learn, d, breadth):
    """Learn fills 10:30-13:00 and spills into 14:00; build takes the rest of the 8 h pool."""
    rows = [["09:00-10:00", "Breakfast + fresh-up"]]
    drill = f"PYTHON DRILL (no AI): Exercism '{d['exercism']}'" if d.get("exercism") else "PYTHON DRILL (no AI): retype yesterday's hardest function from memory"
    rows.append(["10:00-10:30", drill])
    morning_learn = min(learn, 150)
    rows.append([rng(630, 630 + morning_learn), f"LEARN ({fmt(morning_learn)}): today's resources, in order"])
    if morning_learn < 150:
        rows.append([rng(630 + morning_learn, 780), "BUILD: start the ticket"])
    rows.append(["13:00-14:00", "Lunch + walk (away from the screen)"])
    rest = learn - morning_learn
    if rest:
        rows.append([rng(840, 840 + rest), f"LEARN ({fmt(rest)}): finish today's resources"])
    rows.append([rng(840 + rest, 1050), "BUILD"])
    rows.append(["17:30-18:00", "Break"])
    rows.append(["18:00-19:00", "POST + COMMENT" + (" + OUTREACH (30 min of the hour)" if d["day"] >= 10 else ": publish today's post, 10 thoughtful comments")])
    rows.append(["19:00-21:00", "BUILD: finish, test, write the README section"])
    rows.append(["21:00-21:45", "Dinner"])
    rows.append(["21:45-23:00", "SHIP: commit, push, PR, learning log, draft tomorrow's post"])
    rows.append(["23:00-00:30", "DEPTH: rebuild today's core function without AI, record the 'Explain it' answers as a voice note, 15-min customer explanation drill"])
    rows.append(["00:30-01:15", "PREVIEW: skim tomorrow's first resource so the morning starts warm"])
    rows.append(["01:15-02:00", f"BREADTH: {breadth}; answer that topic's 5 questions in docs/qa-bank.md"])
    rows.append(["02:00", "Sleep"])
    return rows


def sunday_schedule(d):
    return [
        ["09:00-10:00", "Breakfast + fresh-up"],
        ["10:00-13:00", "REVIEW: re-run the week's work, fix what you can't explain, random-question mock (30-45 min, no notes)"],
        ["13:00-14:00", "Lunch"],
        ["14:00-17:00", "SUNDAY TASK: " + ("release + demo video + roleplay" if d.get("release") else "roleplay + postmortem + mock interview")],
        ["17:00-18:00", "Rest"],
        ["18:00-19:00", "WEEKLY RECAP POST" + (" + reply to outreach" if d["day"] >= 10 else "")],
        ["19:00-21:00", "PLAN NEXT WEEK: read next week's days, set up accounts and data you'll need, then stop"],
        ["21:00", "Done for the day: Sunday is lighter"],
    ]


def light_schedule(d, learn):
    return [
        ["10:00-11:00", "Breakfast, slow start"],
        ["11:00-13:00", f"READING ({fmt(learn)} of resources, then stop)"],
        ["15:00-16:30", "SMALL TASK (see Tasks)"],
        ["18:00-18:30", "Optional post"],
        ["18:30", "The rest of the day is yours"],
    ]


def build():
    start = date.fromisoformat(START_DATE)
    resources, days = [], []
    breadth_iter = iter(BREADTH)
    week_of = lambda n: 1 if n <= 7 else (2 if n <= 14 else 3)

    for d in DAYS:
        n = d["day"]
        res = [resource(rid, n, i + 1) for i, rid in enumerate(d["resources"])]
        resources.extend(res)
        exact = sum(r["plan_minutes"] for r in res)
        learn = round_up_15(exact) if exact else 0

        if d["type"] in ("full", "launch"):
            breadth = next(breadth_iter, "Review: re-answer your 10 weakest Q&As")
            build_min = LEARN_BUILD_POOL - learn
            schedule = full_day_schedule(learn, d, breadth)
            total = 30 + learn + build_min + 60 + 75 + 90 + 45 + 45
            build_label = f"BUILD - {fmt(build_min)}"
        elif d["type"] == "sunday":
            breadth, build_min = None, 6 * 60
            schedule = d.get("schedule") or sunday_schedule(d)
            total = 3 * 60 + 3 * 60 + 60 + 120
            build_label = "REVIEW + SUNDAY TASK - 6h"
        else:  # light
            breadth, build_min = None, 90
            schedule = light_schedule(d, exact)
            total = learn + 90 + 30
            build_label = "SMALL TASK (light) - 1h 30m"

        ship = None
        if d.get("ship"):
            s = d["ship"]
            ship = dict(id=s["id"], title=s["title"], release=s["release"], issue=None,
                        ticket=dict(**{"from": s["ticket"]["frm"]}, context=s["ticket"]["context"]))

        company = ["Written standup in learning-log (yesterday · today · blockers)"]
        if ship:
            company.append(f"Work the ticket like a job: one-paragraph plan, a branch, a PR that says what changed and how you tested it, a Claude Code review of the diff, then merge")
        if n >= 10 and d["type"] in ("full", "launch"):
            company.append("Outreach (30 min, from Day 10): 3-5 personal messages to people at your target companies, each pointing at one thing you shipped")
        if d["type"] == "sunday":
            company.append("Customer roleplay with Claude playing the customer, then a written recap email")

        days.append(dict(
            day=n,
            date_label=(start + timedelta(days=n - 1)).strftime("%a %-d %b"),
            week=week_of(n),
            type={"full": "build", "launch": "launch"}.get(d["type"], d["type"]),
            goal=d["goal"],
            topics=d["topics"],
            build=d["build"],
            deliverable=d["deliverable"],
            job_hunt=d["post"],
            breadth=breadth,
            ship=ship,
            release=d.get("release"),
            exercism=(dict(slug=d["exercism"], url=f"https://exercism.org/tracks/python/exercises/{d['exercism']}",
                           why="Morning drill: 20-30 min, no AI, only what you've learned so far.") if d.get("exercism") else None),
            explain=d["explain"],
            company=company,
            times=dict(
                learn_minutes=learn, build_minutes=build_min,
                learn_label=f"LEARN (IN THIS ORDER) - {fmt(learn)}" if learn else "LEARN - none today",
                learn_exact_label=fmt(exact) if exact else None,
                build_label=build_label,
                total_label=fmt(total),
            ),
            schedule=schedule,
        ))

    for i, r in enumerate(resources, start=1):
        r["id"] = f"R{i:03d}"

    weeks = [
        dict(week=1, title="Foundations: Python, APIs, LLMs and agents",
             milestone="v0.1.0 RFQ Intake: RFQ emails become structured line items and draft quotes that wait for a human's approval"),
        dict(week=2, title="Production: SQL, tests, deploy, evals, security, open source",
             milestone="v0.2.0 Production Pilot: a live, tested, evaluated API that survives 20 attacks; the migration helper v1.0 ships"),
        dict(week=3, title="Differentiators: RAG, hybrid search, multi-agent, TypeScript, cloud",
             milestone="v1.0.0 Quote Desk on launch day (Mon 4 Jan): hybrid search, a multi-agent flow, an approval console and nightly cloud evals"),
    ]
    schedules = {
        "full": full_day_schedule(150, dict(day=10, exercism="(today's exercise)"), "one breadth topic"),
        "sunday": sunday_schedule(dict(day=14, release=True)),
        "light": light_schedule({}, 60),
    }

    curriculum = dict(start_date=START_DATE, end_date=str(start + timedelta(days=len(DAYS) - 1)),
                      schedules=schedules, weeks=weeks, breadth=BREADTH, readiness=READINESS, days=days)

    features = []
    for d in days:
        if d["ship"]:
            features.append(dict(id=d["ship"]["id"], title=d["ship"]["title"], release=d["ship"]["release"],
                                 day=d["day"], issue=None, repo=("aiwithsubh/migration-helper" if d["ship"]["id"].startswith("M") else FEATURES["repo"])))
    for e in FEATURES["extra"]:
        features.append(dict(id=e["id"], title=e["title"], release=e["release"], day=e["day"], issue=None,
                             repo=e.get("repo", FEATURES["repo"])))
    features.sort(key=lambda f: (f["day"], f["id"]))
    plan = dict(repo=FEATURES["repo"], note=FEATURES["note"],
                releases=sorted(FEATURES["releases"], key=lambda r: r["due"]),
                features=features, later=FEATURES["later"])

    out = ROOT / "data"
    # keep link-check results from an earlier run when the URL is unchanged
    old_path = out / "resources.json"
    if old_path.exists():
        checked = {r["url"]: r for r in json.loads(old_path.read_text())}
        for r in resources:
            if r["url"] in checked:
                r["http_status"] = checked[r["url"]].get("http_status")
                r["verified_on"] = checked[r["url"]].get("verified_on")
    (out / "curriculum.json").write_text(json.dumps(curriculum, indent=1, ensure_ascii=False))
    (out / "resources.json").write_text(json.dumps(resources, indent=1, ensure_ascii=False))
    (out / "features.json").write_text(json.dumps(plan, indent=1, ensure_ascii=False))

    for d in days:
        print(f"Day {d['day']:2} {d['date_label']:11} {d['type']:7} learn {d['times']['learn_minutes']:3}  build {d['times']['build_minutes']:3}  total {d['times']['total_label']:7} {d['goal'][:60]}")
    print(f"{len(resources)} resources, {len(features)} features")


if __name__ == "__main__":
    build()
