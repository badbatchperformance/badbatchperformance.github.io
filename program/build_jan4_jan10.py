#!/usr/bin/env python3
"""Open gym, both TVs, Jan 4 - Jan 10, 2027 (written 2026-12-24 by the weekly routine).

Build (TV 1): Power wk 2 of 3. Heavy step 3 @ RPE 8, fast (~86%), up from 3 @ RPE 7 (~84%).
Athlete (TV 2): Strength wk 2 of 6, Eccentric wk 2. Heavy step 3 · 5-sec lower @ RPE 8 (~82% tempo-adj.).
  Max-effort variations rotate: Deficit Trap Bar DL (Mon), DB Floor Press (Tue),
  Heels-Elevated Front Squat (Wed), Box Squat with the safety bar (Fri).
Rack layout unchanged: Mon/Tue/Thu Build on the racks, Wed/Fri Athlete on the racks.
Never overwrites an existing date file.
Run: python3 program/build_jan4_jan10.py
"""
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_dec7_dec13 import (ROOT, W_SQUAT, W_PUSH, W_HINGE, W_FS, W_FULL, W_SPEED, W_UPPER_A,
                              SUNDAY, emom, amrap, fortime, iv, FC)
import build_dec7_dec13 as base

SB = "Use the safety bar"
START = dt.date(2027, 1, 4)

# ═════════════════════════ BUILD: Power · Week 2 of 3 ═════════════════════════
H = "3 @ RPE 8, fast"
N = "Power wk 2: heavier bar, still max speed · 10–20 sec between steps, 3:00 between rounds"
NOTE = "Power wk 2: heavier heavy step, more jumps. If the bar slows down, stop adding weight."

BUILD = [
    {"title": "Lower Power: Squat", "warmup": W_SPEED,
     "jumps": [[FC, f"Back Squat {H} → Hurdle Hops 5 → Trap Bar Jump 5 → Pogo Hops 10",
                N + f" · {SB} · no hurdles? Tuck jumps"],
               ["Single-Leg Bound", "3 × 6/side", "Big and controlled"],
               ["Lateral Bounds", "3 × 6/side", "Stick each landing 1 sec"],
               ["Pogo Hops", "2 × 22", "Quick off the floor"]],
     "strength": [["Dumbbell Reverse Lunge", "2 × 5/leg, fast up", "Heavier than last week"],
                  ["Loaded Hip Airplane", "2 × 5/side", "Slow, hold a rack for balance"],
                  ["Copenhagen Plank", "2 × 25 sec/side", "Short lever (knee) to scale"]],
     "cond": emom(10, "5 rounds · max intent", ["Min 1: 20 yd Sled Push, heavy", "Min 2: 6 Medicine Ball Slams"],
                  "Sled taken? 20-yd shuttle sprint"),
     "note": NOTE},
    {"title": "Upper Power: Bench", "warmup": W_PUSH,
     "jumps": [[FC, f"Barbell Bench Press {H} → Plyometric Push-Up 4 → Med Ball Chest Pass 5 → Medicine Ball Slams 5", N],
               ["Pogo Hops", "4 × 26", "Quick off the floor"],
               ["Lateral Pogo Hops", "2 × 22", "Side to side over a line"]],
     "strength": [["Explosive Pull-Up", "6 × 3, fast up", "Chest to bar if you can · band to scale"],
                  ["Cable Row with Extension", "2 × 8/side", "Cable taken? Dumbbell Rows"],
                  ["Face Pull", "2 × 15", "Cable taken? Band face pull"]],
     "cond": iv(6, 20, 100, "All-out :20, full rest", ["Assault bike or Treadmill Sprint"],
                "Machines taken? 40-yd sprint"),
     "note": NOTE},
    {"title": "Lower Power: Hinge", "warmup": W_HINGE,
     "jumps": [[FC, f"Trap Bar Deadlift {H} → Broad Jump 5 → Trap Bar Jump 5 → Pogo Hops 10",
                N + " · trap bar jump 20–30% of your deadlift"],
               ["Single-Leg Hop", "3 × 6/side", "Small hops, stable knee"],
               ["Box Drop to Stick", "3 × 5", "Drop, stick, freeze 2 sec"],
               ["Pogo Hops", "2 × 20", "Quick off the floor"]],
     "strength": [["Heavy KB Swings", "5 × 5", "Heavier bell than last week · snap the hips"],
                  ["Single-Leg RDL", "2 × 6/side", "Hold a rack if you need balance"],
                  ["Farmer's Carry", "2 × 40 yd, heavy", "Tall, ribs down"]],
     "cond": iv(10, 10, 50, "Short sprints, full rest", ["Treadmill Sprint or 20-yd shuttle"],
                "Treadmill taken? Shuttle sprint"),
     "note": NOTE},
    {"title": "Lower Power: Front Squat + Pull", "warmup": W_FS,
     "jumps": [[FC, f"Front Squat {H} → Box Jump 5 → DB Jump Squat 5 → Pogo Hops 10", N + " · elbows high"],
               ["Lateral Pogo Hops", "3 × 22", "Side to side over a line"],
               ["Vertical Jump", "4 × 5", "Max height, land soft"]],
     "strength": [["Explosive Pull-Up", "5 × 2, light DB", "No DB if reps slow down · band to scale · rest 2:00"],
                  ["Dumbbell Rows", "2 × 6/side, fast up", "Pull hard, lower slow"],
                  ["Zottman Curl", "2 × 10", "Slow lowering"]],
     "cond": amrap(9, "Smooth and fast", ["5 Pull-Ups", "8 Medicine Ball Slams", "10 Walking Lunge steps"],
                   "Band pull-ups or Dumbbell Rows"),
     "note": NOTE},
    {"title": "Full Body Power", "warmup": W_FULL,
     "jumps": [[FC, "Goblet Squat 3 (heavy, RPE 8, fast) → Lateral Bounds 3/side → DB Jump Squat 5 → Pogo Hops 10",
                "Rest 10–20 sec between steps, 3:00 between rounds"],
               ["Ankle Spring Series", "3 × 22", "Stiff ankles, fast feet"]],
     "strength": [["DB Push Press", "5 × 3 @ RPE 8 + 5 MB Chest Pass", "Contrast: press fast, then throw · rest 2:00"],
                  ["MB Pitcher Throw", "3 × 5/side", "Max intent into a wall"],
                  ["Palof Rotation", "2 × 10/side", "Ribs down"]],
     "cond": emom(12, "4 rounds · fast reps",
                  ["Min 1: 10 KB Swings", "Min 2: 6 Medicine Ball Slams", "Min 3: 10/8 cal Assault bike"],
                  "Bike taken? 150m run · lighter bell"),
     "note": NOTE},
    {"title": "Saturday Partner WOD", "warmup": W_SPEED,
     "jumps": [["Pogo Hops", "3 × 22", "Partner counts"],
               ["Broad Jump", "6 × 4", "Stick every landing"],
               ["Accel Sprint + Repeated Broad Jump", "8 × (1 + 3)", "Sprint 10 yd into 3 broad jumps"],
               ["Hurdle Hops", "3 × 6", "No hurdles? Tuck jumps"]],
     "strength": [["Sled Push", "7 × 20 yd, heavy", "One pushes, one rests · sled taken? 20-yd sprint"],
                  ["Single-Arm Farmer Walk", "3 × 50 yd/side", "Ribs down"]],
     "cond": fortime(15, "Partner For Time", "Split reps any way · cap 15",
                     ["60 cal Assault bike", "80 KB Swings", "60 Walking Lunge steps", "40 Medicine Ball Slams"],
                     "Bike taken? 800m run, split · lighter bell"),
     "note": "Partner day. Short, fast, all-out."},
    SUNDAY,
]

# ═════════════════════════ ATHLETE: Strength · Week 2 of 6 (Eccentric) ═════════════════════════
AH = "3 · 5-sec lower @ RPE 8"
AN = ("Eccentric wk 2: 5-second lowering, heavier than last week, then drive up · "
      "10–20 sec between steps, 3:00 between rounds · every jump max intent")
ANOTE = "Eccentric wk 2: 5-sec lowering, heavier bar. New main-lift variation today: log it."

ATHLETE = [
    {"title": "Lower ME: Deficit Trap Bar", "warmup": W_HINGE,
     "jumps": [[FC, f"Deficit Trap Bar Deadlift {AH} → Broad Jump 4 → Trap Bar Jump 4 → Pogo Hops 10",
                AN + " · stand on a 2-in plate"],
               ["Lateral Bounds", "3 × 7/side", "Stick each landing 1 sec"],
               ["Pogo Hops", "2 × 22", "Quick off the floor"]],
     "strength": [["Eccentric Nordic HC", "2 × 5", "6-sec lowering · band assist OK"],
                  ["Single-Leg RDL", "2 × 8/side, heavier", "3-sec lowering"],
                  ["TK Palof", "2 × 12/side", "Ribs down"]],
     "cond": emom(10, "5 rounds", ["Min 1: 20 yd Sled Push", "Min 2: 10 KB Swings"], "Sled taken? 20-yd shuttle sprint"),
     "note": ANOTE},
    {"title": "Upper ME: DB Floor Press", "warmup": W_UPPER_A,
     "jumps": [[FC, "DB Floor Press 4 · 5-sec lower @ RPE 8 → Plyometric Push-Up 4 → Med Ball Chest Pass 5 → Medicine Ball Slams 5",
                "Eccentric wk 2: elbows touch the floor, pause, press fast · racks are Build's today"],
               ["Pogo Hops", "4 × 27", "Quick off the floor"],
               ["Ankle Spring Series", "3 × 12", "Stiff ankles"]],
     "strength": [["Pull-Up", "4 × 4 · 5-sec lower", "Add weight if you can · band to scale · rest 2:00"],
                  ["Dumbbell Rows", "2 × 8/side · 3-sec lower", "Heavier than last week"],
                  ["Prone YTW", "2 × 10", "Light, squeeze each position"]],
     "cond": amrap(10, "Smooth", ["8 Inchworm Push-Ups", "12 KB Swings", "10/8 cal Assault bike"], "Bike taken? 150m run"),
     "note": ANOTE},
    {"title": "Lower ME: Front Squat + Speed", "warmup": W_SPEED,
     "jumps": [[FC, f"Heels-Elevated Front Squat {AH} → Box Jump 4 → DB Jump Squat 4 → Pogo Hops 10",
                AN + " · heels on a 10-lb plate, elbows high"],
               ["Broad Jump", "5 × 5", "Stick every landing"],
               ["Box Drop to Stick", "3 × 5", "Drop, stick, freeze 2 sec"],
               ["Pogo Hops", "2 × 18", "Quick off the floor"]],
     "strength": [["Acceleration Sprint", "8 × 20 yd", "Full recovery · every rep 100%"],
                  ["Dumbbell Reverse Lunge", "2 × 8/leg · 3-sec lower", "Drive up fast"],
                  ["Kettlebell Teapot", "2 × 8/side", "Slow and controlled"]],
     "cond": iv(8, 15, 45, "All-out 15 sec", ["Assault bike or Treadmill Sprint"], "Machines taken? 30-yd sprint"),
     "note": ANOTE},
    {"title": "Upper DE: Push Press + Rotation", "warmup": W_UPPER_A,
     "jumps": [["Windmill MB Throw", "4 × 5/side", "Max intent, full rotation"],
               ["Lateral Pogo Hops", "4 × 22", "Side to side over a line"],
               ["Vertical Jump", "4 × 5", "Max height, land soft"],
               ["Jump Squats", "2 × 6", "Bodyweight, max height"]],
     "strength": [["DB Push Press", "9 × 3 @ RPE 7, max speed", "Dynamic effort: every rep fast · rest 1:00 · racks are Build's"],
                  ["Elevated Bird Dog Row", "3 × 8/side", "Flat back, pull to the hip"],
                  ["Copenhagen Plank", "2 × 30 sec/side", "Short lever (knee) to scale"]],
     "cond": emom(12, "4 rounds", ["Min 1: 5 Pull-Ups", "Min 2: 8 Medicine Ball Slams", "Min 3: 10 KB Swings"],
                  "Band pull-ups or Dumbbell Rows"),
     "note": "Lighter jump day. Push press is speed work: if a rep slows down, go lighter."},
    {"title": "Lower ME: Box Squat", "warmup": W_SQUAT,
     "jumps": [[FC, f"Box Squat {AH} → Hurdle Hops 4 → Trap Bar Jump 4 → Pogo Hops 10",
                AN + f" · {SB} · parallel box, sit back, no rocking · no hurdles? Tuck jumps"],
               ["Lateral Bounds", "3 × 6/side", "Stick each landing 1 sec"],
               ["Single-Leg Hop", "3 × 6/side", "Small hops, stable knee"]],
     "strength": [["Hip Thrust", "3 × 8 · 3-sec lower", "Shoulders on the bench, heavier"],
                  ["Lengthened Ham Iso", "2 × 35 sec/side", "Long hamstring, push the heel down"],
                  ["Calf Raises / Cool Guy Leans", "3 × 12 · 3-sec lower", "Pause at the top"]],
     "cond": iv(8, 20, 70, "Hard :20", ["Assault bike or Treadmill Sprint"], "Machines taken? 40-yd sprint"),
     "note": ANOTE},
    {"title": "Saturday Sprint Day", "warmup": W_SPEED,
     "jumps": [["Pogo Hops", "3 × 22", "Quick off the floor"],
               ["Broad Jump", "5 × 5", "Stick every landing"],
               ["Accel Sprint + Repeated Broad Jump", "7 × (1 + 3)", "Sprint 10 yd into 3 broad jumps"],
               ["Hurdle Hops", "3 × 5", "No hurdles? Tuck jumps"]],
     "strength": [["Sprint", "7 × 40 yd", "Full recovery · every rep 100%"],
                  ["Sled Pull", "5 × 30 yd", "Walk it back · sled taken? Backward walk with a band"]],
     "cond": amrap(14, "You go, I go", ["A: 2 × 20-yd shuttle sprint", "B: 12 KB Swings", "Switch when A is back"],
                   "Lighter bell · jog the shuttle", label="Partner AMRAP 14"),
     "note": "Sprint day. Full rest between sprints. Every rep 100%."},
    SUNDAY,
]

# Foot contacts per day, Mon–Sat (checked against the jumps above; every day ≥ 80)
CONTACTS = {
    "Build Power 2": [196, 148, 171, 166, 150, 132],
    "Athlete Ecc 2": [158, 144, 148, 120, 144, 127],
}

if __name__ == "__main__":
    for k, v in CONTACTS.items():
        assert min(v) >= 80 and max(v) <= 200, k
        print(f"{k}: {v} = {sum(v)}")
    base.START = START
    base.write(ROOT / "wods", BUILD, "Power · Week 2 of 3")
    base.write(ROOT / "wods" / "t2", ATHLETE, "Strength · Week 2 of 6 (Eccentric)")
