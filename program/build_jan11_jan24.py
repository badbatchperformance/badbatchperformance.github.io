#!/usr/bin/env python3
"""Open gym, both TVs, Jan 11 - Jan 24, 2027 (written 2026-12-27).

Build (TV 1):
  Jan 11-17  Power wk 3 of 3: heavy step 1 @ RPE 7.5, fast (~91%). Bar volume -67%, jumps trimmed: a peak week.
  Jan 18-24  Hypertrophy cycle 2, wk 1 of 6: 3 x 10 / 3 x 8 @ RPE 7. No French contrast (Wes, 2026-12-13): plain jumps + throws.
Athlete (TV 2):
  Jan 11-17  Strength wk 3 of 6, Isometric wk 1: 3 x 3-sec pause @ RPE 8 (~82% tempo-adj.)
  Jan 18-24  Strength wk 4 of 6, Isometric wk 2: 3 x 3-sec pause @ RPE 8.5 (~84%). ME variations rotate weekly.
Racks: Mon/Tue/Thu Build, Wed/Fri Athlete. Foot contacts are counted from the written jumps (contacts()).
Never overwrites an existing date file.   Run: python3 program/build_jan11_jan24.py [--check]
"""
import datetime as dt, json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_dec7_dec13 import (ROOT, W_SQUAT, W_PUSH, W_HINGE, W_FS, W_FULL, W_SAT, W_SPEED, W_UPPER_A,
                              SUNDAY, emom, amrap, fortime, iv, FC)
import build_dec7_dec13 as base

SB = "Use the safety bar"
QUICK = "Quick off the floor"

# ═════════════ BUILD: Power · Week 3 of 3 ═════════════
H = "1 @ RPE 7.5, fast"
N = "Power wk 3: one heavy fast rep, then jump · 10–20 sec between steps, 3:00 between rounds"
NOTE = "Last power week: heaviest bar, fewest reps. Move everything fast and leave fresh. Muscle building starts Jan 18."
POWER3 = [
    {"title": "Lower Power: Squat", "warmup": W_SPEED,
     "jumps": [[FC, f"Back Squat {H} → Hurdle Hops 5 → Trap Bar Jump 5 → Pogo Hops 10", N + f" · {SB} · no hurdles? Tuck jumps"],
               ["Single-Leg Bound", "3 × 5/side", "Your biggest bounds of the block"],
               ["Lateral Bounds", "3 × 6/side", "Stick each landing 1 sec"]],
     "strength": [["Dumbbell Reverse Lunge", "2 × 4/leg, fast up", "Heaviest DBs of the block"],
                  ["Loaded Hip Airplane", "2 × 6/side", "Slow, hold a rack for balance"],
                  ["Copenhagen Plank", "2 × 30 sec/side", "Short lever (knee) to scale"]],
     "cond": emom(8, "4 rounds · max intent", ["Min 1: 20 yd Sled Push, heavier", "Min 2: 5 Medicine Ball Slams"],
                  "Sled taken? 20-yd shuttle sprint"), "note": NOTE},
    {"title": "Upper Power: Bench", "warmup": W_PUSH,
     "jumps": [[FC, f"Barbell Bench Press {H} → Plyometric Push-Up 4 → Med Ball Chest Pass 5 → Medicine Ball Slams 5",
                N + " · use a spotter or the safeties"],
               ["Pogo Hops", "4 × 24", QUICK], ["Lateral Pogo Hops", "2 × 20", "Side to side over a line"]],
     "strength": [["Explosive Pull-Up", "5 × 2, fast up", "Add a light DB if every rep is fast · band to scale"],
                  ["Cable Row with Extension", "2 × 6/side, heavier", "Cable taken? Dumbbell Rows"],
                  ["Face Pull", "2 × 12", "Cable taken? Band face pull"]],
     "cond": iv(6, 15, 105, "All-out :15, full rest", ["Assault bike or Treadmill Sprint"], "Machines taken? 30-yd sprint"),
     "note": NOTE},
    {"title": "Lower Power: Hinge", "warmup": W_HINGE,
     "jumps": [[FC, f"Trap Bar Deadlift {H} → Broad Jump 5 → Trap Bar Jump 5 → Pogo Hops 10",
                N + " · trap bar jump 20–30% of your deadlift"],
               ["Single-Leg Hop", "3 × 5/side", "Small hops, stable knee"],
               ["Box Drop to Stick", "3 × 4", "Drop, stick, freeze 2 sec"]],
     "strength": [["Heavy KB Swings", "4 × 5", "Heaviest bell of the block · snap the hips"],
                  ["Single-Leg RDL", "2 × 5/side, heavier", "Hold a rack if you need balance"],
                  ["Farmer's Carry", "2 × 40 yd, heavier", "Tall, ribs down"]],
     "cond": iv(8, 10, 50, "Short sprints, full rest", ["Treadmill Sprint or 20-yd shuttle"], "Treadmill taken? Shuttle sprint"),
     "note": NOTE},
    {"title": "Lower Power: Front Squat + Pull", "warmup": W_FS,
     "jumps": [[FC, f"Front Squat {H} → Box Jump 5 → DB Jump Squat 5 → Pogo Hops 10", N + " · elbows high"],
               ["Lateral Pogo Hops", "3 × 18", "Side to side over a line"],
               ["Vertical Jump", "4 × 4", "Mark your best and beat it"]],
     "strength": [["Explosive Pull-Up", "4 × 2, light DB", "No DB if reps slow down · band to scale · rest 2:00"],
                  ["Dumbbell Rows", "2 × 5/side, fast up", "Pull hard, lower slow"],
                  ["Zottman Curl", "2 × 8, heavier", "Slow lowering"]],
     "cond": amrap(7, "Smooth and fast", ["5 Pull-Ups", "8 Medicine Ball Slams", "10 Walking Lunge steps"],
                   "Band pull-ups or Dumbbell Rows"), "note": NOTE},
    {"title": "Full Body Power", "warmup": W_FULL,
     "jumps": [[FC, "Goblet Squat 2 (heavy, RPE 8, fast) → Lateral Bounds 3/side → DB Jump Squat 5 → Pogo Hops 10",
                "Rest 10–20 sec between steps, 3:00 between rounds"],
               ["Ankle Spring Series", "3 × 18", "Stiff ankles, fast feet"]],
     "strength": [["DB Push Press", "5 × 2 @ RPE 8.5 + 5 MB Chest Pass", "Contrast: press fast, then throw · rest 2:00"],
                  ["MB Pitcher Throw", "3 × 4/side", "Max intent into a wall"],
                  ["Palof Rotation", "2 × 12/side", "Ribs down"]],
     "cond": emom(9, "3 rounds · fast reps", ["Min 1: 10 KB Swings", "Min 2: 6 Medicine Ball Slams", "Min 3: 10/8 cal Assault bike"],
                  "Bike taken? 150m run · lighter bell"), "note": NOTE},
    {"title": "Saturday Partner WOD", "warmup": W_SPEED,
     "jumps": [["Pogo Hops", "3 × 20", "Partner counts"], ["Broad Jump", "5 × 4", "Measure your best one"],
               ["Accel Sprint + Repeated Broad Jump", "7 × (1 + 3)", "Sprint 10 yd into 3 broad jumps"],
               ["Hurdle Hops", "3 × 5", "No hurdles? Tuck jumps"]],
     "strength": [["Sled Push", "6 × 20 yd, heaviest yet", "One pushes, one rests · sled taken? 20-yd sprint"],
                  ["Single-Arm Farmer Walk", "3 × 40 yd/side, heavier", "Ribs down"]],
     "cond": amrap(12, "You go, I go", ["A: 10 cal Assault bike", "B: 10 KB Swings + 5 Medicine Ball Slams", "Switch when A is done"],
                   "Bike taken? 150m run", label="Partner AMRAP 12"),
     "note": "Last day of the power block. Short, fast, all-out."},
    SUNDAY,
]

# ═════════════ BUILD: Hypertrophy cycle 2 · Week 1 of 6 ═════════════
HN = "Muscle block, wk 1: 3-second lowering, 3 good reps left in the tank. Write down every weight, because it climbs from here."
UP = "Hit every rep? Add weight next week"
HYP1 = [
    {"title": "Lower: Back Squat", "warmup": W_SQUAT,
     "jumps": [["Pogo Hops", "3 × 20", QUICK], ["Box Jump", "4 × 5", "Step down, reset every rep"],
               ["Trap Bar Jump", "3 × 4", "Light bar, max height"]],
     "strength": [["Back Squat", "3 × 10 @ RPE 7", f"{SB} · 3-sec lower · rest 2:30"],
                  ["Dumbbell Reverse Lunge", "3 × 10/leg @ RPE 7", UP],
                  ["Nordic Hamstring Curl", "3 × 5", "Slow lowering · band assist OK"],
                  ["Pissing Dog", "2 × 12/side", "Slow, no hip rotation"]],
     "cond": amrap(8, "Steady pace", ["10 KB Goblet Squats", "10/8 cal Assault bike", "8 Inchworm Push-Ups"], "Bike taken? 150m run"),
     "note": HN},
    {"title": "Upper Push: Bench", "warmup": W_PUSH,
     "jumps": [["Pogo Hops", "3 × 22", QUICK], ["Ankle Spring Series", "2 × 12", "Stiff ankles, fast feet"],
               ["Plyometric Push-Up", "3 × 5", "Hands leave the floor · knees to scale"]],
     "strength": [["Barbell Bench Press", "3 × 10 @ RPE 7", "3-sec lower, touch the chest · rest 2:30"],
                  ["Dumbbell Rows", "3 × 12/side @ RPE 7", UP],
                  ["Seated DB Shoulder Press", "3 × 10 @ RPE 7", "Ribs down"],
                  ["DB Tricep Extension + Prone YTW", "2 × 12 + 8", "Superset, rest 1:00"]],
     "cond": emom(9, "3 rounds", ["Min 1: 10 DB Push Press", "Min 2: 15 KB Swings", "Min 3: 10/8 cal Assault bike"],
                  "Bike taken? 150m run · lighter DBs"), "note": HN},
    {"title": "Lower: Trap Bar", "warmup": W_HINGE,
     "jumps": [["Pogo Hops", "2 × 20", QUICK], ["Lateral Bounds", "3 × 5/side", "Stick each landing 1 sec"],
               ["Broad Jump", "4 × 4", "Stick every landing"]],
     "strength": [["Trap Bar Deadlift", "3 × 8 @ RPE 7", "Off the floor, reset each rep · rest 2:30"],
                  ["Hip Thrust", "3 × 12 @ RPE 7", "Back on a plyo box · 2-sec squeeze · racks are the Athlete track's"],
                  ["Single-Leg RDL", "3 × 8/side", UP],
                  ["Farmer's Carry", "3 × 40 yd", "Tall, ribs down"]],
     "cond": iv(6, 30, 60, "Run Intervals: hard :30, easy 1:00", ["Run outside, bike or Treadmill Sprint"], "Shuttle runs, same times"),
     "note": "Muscle block, wk 1: 3 good reps left in the tank on every set. Write down every weight, because it climbs from here."},
    {"title": "Lower + Pull: Front Squat", "warmup": W_FS,
     "jumps": [["Lateral Pogo Hops", "3 × 20", "Side to side over a line"], ["Vertical Jump", "4 × 5", "Max height, land soft"]],
     "strength": [["Front Squat", "3 × 8 @ RPE 7", "3-sec lower, elbows high · rest 2:30"],
                  ["Pull-Up", "4 × 6 @ RPE 8", "Band or Banded Lat Pulldown to scale"],
                  ["Cable Row with Extension", "3 × 10/side", "Cable taken? Dumbbell Rows"],
                  ["Zottman Curl + Face Pull", "2 × 12 + 15", "Superset · cable taken? Band face pull"]],
     "cond": iv(6, 40, 80, "Hard :40, easy 1:20", ["Assault bike or Treadmill Sprint"], "Machines taken? Shuttle sprints"),
     "note": HN},
    {"title": "Full Body: Single Leg + Press", "warmup": W_FULL,
     "jumps": [["Ankle Spring Series", "3 × 16", "Stiff ankles, fast feet"], ["Box Drop to Stick", "2 × 5", "Drop, stick, freeze 2 sec"],
               ["Lateral Bounds", "3 × 4/side", "Stick each landing 1 sec"], ["Med Ball Chest Pass", "3 × 6", "Max intent into a wall"]],
     "strength": [["Rear Foot Elevated Split Squat", "3 × 10/side @ RPE 7", "3-sec lower · rest 1:30"],
                  ["DB Bench Press", "3 × 12 @ RPE 7", "On the floor if benches are taken"],
                  ["Elevated Bird Dog Row", "3 × 10/side", "Flat back, pull to the hip"],
                  ["Calf Raises / Cool Guy Leans", "3 × 12", "Pause at the top"],
                  ["KB Side Plank Corkscrew", "2 × 8/side", "Slow"]],
     "cond": emom(10, "5 rounds", ["Min 1: 12 KB Swings", "Min 2: 40 yd Farmer's Carry"], "Lighter bells"), "note": HN},
    {"title": "Saturday Partner WOD", "warmup": W_SAT,
     "jumps": [["Pogo Hops", "3 × 22", "Partner counts"], ["Broad Jump", "4 × 5", "Stick every landing"]],
     "strength": [["Single-Arm Farmer Walk", "4 × 40 yd/side", "One partner carries, one rests"],
                  ["Copenhagen Plank", "3 × 25 sec/side", "Short lever (knee) to scale"]],
     "cond": amrap(18, "Split reps any way", ["20 KB Swings", "15 cal Assault bike", "10 Inchworm Push-Ups", "40 yd Sled Push"],
                   "Bike taken? 200m run · sled taken? 40-yd shuttle", label="Partner AMRAP 18"),
     "note": "Partner day. Keep moving, share the work."},
    SUNDAY,
]

# ═════════════ ATHLETE: Strength · Weeks 3-4 of 6 (Isometric) ═════════════


def iso(wk):
    one = wk == 1
    a = lambda x, y: x if one else y
    HH = f"3 · 3-sec pause @ RPE {a('8', '8.5')}"
    NN = (f"Isometric wk {wk}: 3-second dead stop{a('', ', heavier than last week')}, no bounce, then explode · "
          "10–20 sec between steps, 3:00 between rounds · every jump max intent")
    note = a("Isometric wk 1: the slow lowering is done. Stop dead for 3 seconds, stay tight, then drive.",
             "Isometric wk 2: same 3-second pause, heavier bar. New main-lift variation today: log it.")
    hinge, press = a(("Trap Bar Deadlift", "Incline DB Bench Press"), ("Deficit Trap Bar Deadlift", "DB Floor Press"))
    front, back = a(("Front Squat", "Back Squat"), ("Heels-Elevated Front Squat", "Box Squat"))
    return [
        {"title": a("Lower ME: Trap Bar", "Lower ME: Deficit Trap Bar"), "warmup": W_HINGE,
         "jumps": [[FC, f"{hinge} {HH} → Broad Jump {a(4, 5)} → Trap Bar Jump {a(4, 5)} → Pogo Hops 10",
                    NN + " · pause 2 in off the floor" + a("", " · stand on a 2-in plate")],
                   ["Lateral Bounds", f"3 × {a(7, 8)}/side", "Stick each landing 1 sec"],
                   ["Pogo Hops", f"2 × {a(26, 22)}", QUICK]],
         "strength": [["Nordic Hamstring Curl", f"3 × {a(5, 6)}", "Slow lowering · band assist OK"],
                      ["Loaded Hip Airplane", f"3 × {a(5, 6)}/side", "Slow, hold a rack for balance"],
                      ["Palof Rotation", f"3 × {a(10, 12)}/side", "Ribs down"]],
         "cond": emom(a(10, 12), f"{a(5, 6)} rounds", ["Min 1: 20 yd Sled Push, heavier", "Min 2: 10 KB Swings"],
                      "Sled taken? 20-yd shuttle sprint"), "note": note},
        {"title": a("Upper ME: Incline DB Bench", "Upper ME: DB Floor Press"), "warmup": W_UPPER_A,
         "jumps": [[FC, f"{press} {a('4', '3')} · 3-sec pause @ RPE {a('8', '8.5')} → Plyometric Push-Up {a(4, 5)} → Med Ball Chest Pass 5 → Medicine Ball Slams 5",
                    a("Isometric wk 1: pause at the chest, then press fast", "Isometric wk 2: elbows dead on the floor 3 sec, then press fast") + " · racks are Build's today"],
                   ["Pogo Hops", f"4 × {a(28, 29)}", QUICK], ["Ankle Spring Series", f"3 × {a(13, 14)}", "Stiff ankles"]],
         "strength": [["Pull-Up", f"4 × 3 · {a(3, 4)}-sec hold chin over bar", "Add weight if you can · band to scale · rest 2:00"],
                      ["Cable Row with Extension", f"3 × {a(8, 10)}/side", "Cable taken? Dumbbell Rows"],
                      ["Face Pull", f"3 × {a(12, 15)}", "Cable taken? Band face pull"]],
         "cond": amrap(a(10, 11), "Smooth", ["8 Inchworm Push-Ups", "12 KB Swings", "12/9 cal Assault bike"], "Bike taken? 150m run"),
         "note": note},
        {"title": "Lower ME: Front Squat + Speed", "warmup": W_SPEED,
         "jumps": [[FC, f"{front} {HH} → Box Jump {a(4, 5)} → DB Jump Squat {a(4, 5)} → Pogo Hops 10",
                    NN + a("", " · heels on a 10-lb plate") + " · elbows high"],
                   ["Broad Jump", "5 × 5", "Stick every landing"], ["Box Drop to Stick", f"3 × {a(6, 5)}", "Drop, stick, freeze 2 sec"],
                   ["Pogo Hops", "2 × 20", QUICK]],
         "strength": [["Acceleration Sprint", a("6 × 20 yd + 2 × 30 yd", "4 × 20 yd + 4 × 30 yd"), "Full recovery · every rep 100%"],
                      ["Dumbbell Reverse Lunge", f"3 × 6/leg · 3-sec pause{a('', ', heavier')}", "Pause just off the floor, drive up fast"],
                      ["KB Side Plank Corkscrew", f"3 × {a(6, 8)}/side", "Slow"]],
         "cond": iv(8, a(15, 20), a(45, 60), f"All-out {a(15, 20)} sec", ["Assault bike or Treadmill Sprint"], "Machines taken? 30-yd sprint"),
         "note": note},
        {"title": "Upper DE: Push Press + Rotation", "warmup": W_UPPER_A,
         "jumps": [["MB Pitcher Throw", f"4 × {a(5, 6)}/side", "Max intent into a wall"],
                   ["Lateral Pogo Hops", f"4 × {a(23, 24)}", "Side to side over a line"],
                   ["Vertical Jump", "4 × 5", "Max height, land soft"], ["Jump Squats", f"2 × {a(6, 7)}", "Bodyweight, max height"]],
         "strength": [["DB Push Press", a("9 × 2 @ RPE 7.5, max speed", "10 × 2 @ RPE 7.5, max speed"),
                       "Heavier DBs than last week, fewer reps · rest 1:00 · racks are Build's" if one else "One more set than last week · rest 1:00 · racks are Build's"],
                      ["Dumbbell Rows", f"3 × {a(8, 6)}/side{a('', ', heavier')}", "3-sec hold at the hip"],
                      ["Waiter's Walk", f"3 × {a(30, 40)} yd/side", "Lock the elbow, ribs down"]],
         "cond": emom(12, "4 rounds", ["Min 1: 5 Pull-Ups", f"Min 2: {a(8, 10)} Medicine Ball Slams", f"Min 3: {a(12, 14)} KB Swings"],
                      "Band pull-ups or Dumbbell Rows"),
         "note": "Lighter jump day. Push press is speed work: if a rep slows down, go lighter."},
        {"title": a("Lower ME: Back Squat", "Lower ME: Box Squat"), "warmup": W_SQUAT,
         "jumps": [[FC, f"{back} {HH} → Hurdle Hops {a(4, 5)} → Trap Bar Jump {a(4, 5)} → Pogo Hops 10",
                    NN + f" · {SB}" + a(" · pause in the hole", " · parallel box, pause on it, no rocking") + " · no hurdles? Tuck jumps"],
                   ["Lateral Bounds", "3 × 7/side", "Stick each landing 1 sec"],
                   ["Single-Leg Hop", "3 × 6/side", "Small hops, stable knee"]],
         "strength": [["Hip Thrust", f"3 × {a(8, 6)} · 3-sec hold{a('', ', heavier')}", "Shoulders on the bench"],
                      ["Copenhagen Plank", f"3 × {a(25, 30)} sec/side", "Short lever (knee) to scale"],
                      ["Calf Raises / Cool Guy Leans", f"3 × {a(10, 12)} · 3-sec hold up top", "Lower slowly"]],
         "cond": iv(a(8, 9), 20, 70, "Hard :20", ["Assault bike or Treadmill Sprint"], "Machines taken? 40-yd sprint"), "note": note},
        {"title": "Saturday Sprint Day", "warmup": W_SPEED,
         "jumps": [["Pogo Hops", f"3 × {a(22, 24)}", QUICK], ["Broad Jump", "5 × 5", "Stick every landing"],
                   ["Accel Sprint + Repeated Broad Jump", "8 × (1 + 3)", "Sprint 10 yd into 3 broad jumps"],
                   ["Hurdle Hops", f"3 × {a(5, 6)}", "No hurdles? Tuck jumps"]],
         "strength": [["Sprint", a("8 × 40 yd", "6 × 50 yd"), "Full recovery · every rep 100%"],
                      ["Sled Pull", a("5 × 40 yd", "5 × 40 yd, heavier"), "Walk it back · sled taken? Backward walk with a band"]],
         "cond": amrap(a(14, 15), "You go, I go", ["A: 2 × 20-yd shuttle sprint", f"B: {a(12, 14)} KB Swings", "Switch when A is back"],
                       "Lighter bell · jog the shuttle", label=f"Partner AMRAP {a(14, 15)}"),
         "note": "Sprint day. Full rest between sprints. Every rep 100%."},
        SUNDAY,
    ]


NOCOUNT = re.compile(r"Push-Up|Throw|Pass|Slam", re.I)


def contacts(day):
    """Foot contacts from the written jumps: French contrast steps x rounds, sets x reps (x2 per side)."""
    n = 0
    for name, rx, _ in day["jumps"]:
        if name.startswith("French Contrast"):
            rounds = int(re.search(r"× (\d+)", name)[1])
            for step in rx.split(" → ")[1:]:
                m = re.search(r"^(.*?) (\d+)(/side)?$", step)
                if not NOCOUNT.search(m[1]): n += rounds * int(m[2]) * (2 if m[3] else 1)
        elif not NOCOUNT.search(name):
            m = re.match(r"(\d+) × (?:\(1 \+ (\d+)\)|(\d+)(/side)?)", rx)
            n += int(m[1]) * int(m[2] or m[3]) * (2 if m[4] else 1)
    return n


WEEKS = [
    (dt.date(2027, 1, 11), POWER3, "Power · Week 3 of 3", iso(1), "Strength · Week 3 of 6 (Isometric)"),
    (dt.date(2027, 1, 18), HYP1, "Hypertrophy · Week 1 of 6", iso(2), "Strength · Week 4 of 6 (Isometric)"),
]
BANNED = re.compile(r"jump rope|double-under|wall ball|burpee|thruster|ring row|air squat|hand-release|toes-to-bar|kipping|muscle-up|rower|ski erg", re.I)

if __name__ == "__main__":
    import build_jan4_jan10 as prev
    got = [[contacts(d) for d in w[:6]] for w in (prev.BUILD, prev.ATHLETE)]
    assert got == list(prev.CONTACTS.values()), ("contact counter disagrees with the Jan 4 math", got)
    print("counter matches Jan 4-10 math:", [sum(g) for g in got])
    for start, b, bb, a, ab in WEEKS:
        for label, days in ((bb, b), (ab, a)):
            c = [contacts(d) for d in days[:6]]
            assert min(c) >= 80 and max(c) <= 200, (label, c)
            assert not BANNED.search(json.dumps(days)), label
            print(f"{start} {label}: {c} = {sum(c)}")
    if "--check" not in sys.argv:
        for start, b, bb, a, ab in WEEKS:
            base.START = start
            base.write(ROOT / "wods", b, bb)
            base.write(ROOT / "wods" / "t2", a, ab)
