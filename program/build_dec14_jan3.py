#!/usr/bin/env python3
"""Open gym, both TVs, Dec 14, 2026 - Jan 3, 2027 (written 2026-12-02, coverage gap fix).

Build (TV 1):
  Dec 14-20  Strength wk 5 of 6, Concentric wk 1: 4 x 3 fast @ RPE 8 (~86%)
  Dec 21-27  Strength wk 6 of 6, Concentric wk 2: 4 x 2 fast @ RPE 8.5-9 (~91%)
  Dec 28-Jan 3  Power wk 1 of 3: heavy step 3 @ RPE 7 (~84%), no tempo, max bar speed
Athlete (TV 2):
  Dec 14-20  Power wk 2 of 3: heavy step 3 @ RPE 8 (~86%)
  Dec 21-27  Power wk 3 of 3: heavy step 1 @ RPE 7.5 (~90%), volume down
  Dec 28-Jan 3  Strength wk 1 of 6, Eccentric wk 1: 3 x 6-sec lower @ RPE 7 (~76%)
Back squats are safety bar squats (Wes, 2026-11-28).
Gym CLOSED Dec 24, 25, 31, Jan 1 (Wes, 2026-12-02): closed card on both TVs; Build's front squat moves to Sat.
Never overwrites an existing date file.
Run: python3 program/build_dec14_jan3.py
"""
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_dec7_dec13 import (ROOT, W_SQUAT, W_PUSH, W_HINGE, W_FS, W_FULL, W_SAT, W_SPEED, W_UPPER_A,
                              SUNDAY, emom, amrap, fortime, iv, FC)
import build_dec7_dec13 as base

SB = "Use the safety bar"
HOLIDAY = {
    "2026-12-24": "Christmas Eve: check gym hours before you come in.",
    "2026-12-25": "Merry Christmas. Check gym hours before you come in.",
    "2026-12-31": "New Year's Eve: check gym hours before you come in.",
    "2027-01-01": "Happy New Year. Check gym hours before you come in.",
}

# ═════════════════════════ BUILD ═════════════════════════


def build_conc(wk):
    """Concentric wk 1 (Dec 14) or wk 2 (Dec 21)."""
    one = wk == 1
    H = "3 @ RPE 8, fast up" if one else "2 @ RPE 8.5–9, fast up"
    N = ("Concentric wk %d: no tempo, normal lowering, drive up as fast as you can · "
         "10–20 sec between steps, 3:00 between rounds · every jump max intent") % wk
    note = ("Concentric wk 1: tempo is gone. Heavier bar, fast up. Log your heavy-step weight."
            if one else
            "Last strength week: top doubles. Compare your weight to Nov 16. That's six weeks of work.")
    acc = 3 if one else 2   # cut accessory sets in the heaviest week
    return [
        {"title": "Lower ME: Back Squat", "warmup": W_SQUAT,
         "jumps": [[FC, f"Back Squat {H} → Box Jump 5 → DB Jump Squat 5 → Pogo Hops 12",
                    N + f" · {SB}"],
                   ["Pogo Hops", f"3 × {20 if one else 22}", "Quick off the floor, stiff ankles"],
                   ["Vertical Jump", "5 × 5", "Max height, land soft"]],
         "strength": [["Dumbbell Reverse Lunge", f"{acc} × {8 if one else 6}/leg @ RPE 8", "Rest 1:30"],
                      ["Pissing Dog", f"{acc} × {12 if one else 15}/side", "Slow, no hip rotation"],
                      ["KB Side Plank Corkscrew", f"{acc} × {8 if one else 10}/side", "Slow"]],
         "cond": amrap(10 if one else 12, "Max rounds",
                       ["10 KB Goblet Squats", "12/9 cal Assault bike", "8 Inchworm Push-Ups"],
                       "Bike taken? 150m run"),
         "note": note},
        {"title": "Upper ME: Bench", "warmup": W_PUSH,
         "jumps": [["Pogo Hops", f"3 × {30 if one else 32}", "Quick off the floor"],
                   ["Ankle Spring Series", "3 × 14", "Stiff ankles, fast feet"],
                   ["Plyometric Push-Up", "5 × 5", "Hands leave the floor · knees to scale"]],
         "strength": [["Barbell Bench Press", f"4 × {H}",
                       "Touch the chest, then press as fast as you can · rest 3:00"],
                      ["Dumbbell Rows", f"4 × {8 if one else 6}/side, heavier", "Pause at the hip"],
                      ["Barbell Skull Crushers + Prone YTW", f"{acc} × 8 + 8", "Superset, rest 1:00"]],
         "cond": emom(12 if one else 15, f"{4 if one else 5} rounds",
                      ["Min 1: 10 DB Push Press", "Min 2: 15 KB Swings", "Min 3: 12/9 cal Assault bike"],
                      "Bike taken? 150m run · lighter DBs"),
         "note": note},
        {"title": "Lower ME: Trap Bar", "warmup": W_HINGE,
         "jumps": [[FC, f"Trap Bar Deadlift {H} → Broad Jump 4 → DB Jump Squat 5 → Pogo Hops 12",
                    N + " · off the floor again (no deficit), reset every rep"],
                   ["Lateral Bounds", f"3 × {6 if one else 7}/side", "Stick each landing 1 sec"],
                   ["Pogo Hops", "2 × 20", "Quick off the floor"],
                   ["Box Drop to Stick", "2 × 6", "Drop, stick, freeze 2 sec"]],
         "strength": [["Hip Thrust", f"{acc} × {8 if one else 6}, fast up @ RPE 8",
                       "Back on a plyo box · racks are the Athlete track's"],
                      ["Nordic Hamstring Curl", f"{acc} × {4 if one else 5}", "Slow lowering · band assist OK"],
                      ["Waiter's Walk", f"{acc} × 40 yd/side", "Heavier than last week"]],
         "cond": fortime(12, "For time", f"{4 if one else 5} rounds · cap 12",
                         ["200m run", "15 KB Swings", "10 Medicine Ball Slams"],
                         "Lighter bell · run → 12/9 cal bike"),
         "note": note},
        {"title": "Lower ME: Front Squat + Pull", "warmup": W_FS,
         "jumps": [[FC, f"Front Squat {H} → Hurdle Hops 5 → DB Jump Squat 5 → Pogo Hops 12",
                    N + " · elbows high · no hurdles? Tuck jumps"],
                   ["Lateral Pogo Hops", f"3 × {22 if one else 24}", "Side to side over a line"]],
         "strength": [["Pull-Up", f"{'5 × 3' if one else '6 × 2'}, fast up",
                       "Add weight if you can · band or Banded Lat Pulldown to scale · rest 2:00"],
                      ["Elevated Bird Dog Row", f"{acc} × 8/side", "Flat back, pull to the hip"],
                      ["Face Pull", f"{acc} × 15", "Cable taken? Band face pull"]],
         "cond": iv(6 if one else 7, 40, 80, "Hard :40, easy 1:20",
                    ["Assault bike or Treadmill Sprint"], "Machines taken? Shuttle sprints, same times"),
         "note": note},
        {"title": "Full Body + French Contrast", "warmup": W_FULL,
         "jumps": [[FC, "Goblet Squat 3 (heavy, RPE 8) → Lateral Bounds 3/side → DB Jump Squat 5 → Pogo Hops 12",
                    "Rest 10–20 sec between steps, 3:00 between rounds"],
                   ["Ankle Spring Series", "3 × 22", "Stiff ankles, fast feet"]],
         "strength": [["Rear Foot Elevated Split Squat",
                       "4 × 4/side, fast up @ RPE 8" if one else "4 × 3/side, fast up @ RPE 8.5",
                       "Rest 1:30 · no pause this week, drive up hard"],
                      ["HK LM Press to Decel", f"{acc} × 6/side", "Press fast, stop it hard"],
                      ["Cable Row with Extension", f"{acc} × 8/side", "Cable taken? Dumbbell Rows"],
                      ["Palof Rotation", f"{acc} × 10/side", "Ribs down"]],
         "cond": emom(15, "5 rounds", ["Min 1: 10 Medicine Ball Slams", "Min 2: 5 Pull-Ups", "Min 3: 40 yd Farmer's Carry"],
                      "Band pull-ups or Dumbbell Rows"),
         "note": note},
        {"title": "Saturday Partner WOD", "warmup": W_SAT,
         "jumps": [["Pogo Hops", "4 × 22", "Partner counts"],
                   ["Broad Jump", f"{7 if one else 8} × 5", "Stick every landing"]],
         "strength": [["Single-Arm Farmer Walk", "4 × 50 yd/side", "One partner carries, one rests"],
                      ["Copenhagen Plank", "3 × 35 sec/side", "Short lever (knee) to scale"]],
         "cond": amrap(20, "Split reps any way",
                       ["20 KB Swings", "15 cal Assault bike", "10 Inchworm Push-Ups", "40 yd Sled Push"],
                       "Bike taken? 200m run · sled taken? 40-yd shuttle sprint", label="Partner AMRAP 20"),
         "note": "Partner day. Move fast, move well."},
        SUNDAY,
    ]


def build_power1():
    H = "3 @ RPE 7, fast"
    N = "Power wk 1: lighter bar, every rep max speed · 10–20 sec between steps, 3:00 between rounds"
    note = "Power block starts: lighter heavy step, more jumps. Move the bar fast, then jump."
    return [
        {"title": "Lower Power: Squat", "warmup": W_SPEED,
         "jumps": [[FC, f"Back Squat {H} → Hurdle Hops 5 → Trap Bar Jump 5 → Pogo Hops 10",
                    N + f" · {SB} · no hurdles? Tuck jumps"],
                   ["Single-Leg Bound", "3 × 5/side", "Big and controlled"],
                   ["Lateral Bounds", "3 × 6/side", "Stick each landing 1 sec"],
                   ["Pogo Hops", "2 × 20", "Quick off the floor"]],
         "strength": [["Dumbbell Reverse Lunge", "2 × 6/leg, fast up", "Drive through the front foot"],
                      ["Pissing Dog", "2 × 12/side", "Slow, no hip rotation"],
                      ["TK Palof", "2 × 10/side", "Ribs down"]],
         "cond": emom(8, "4 rounds · max intent", ["Min 1: 20 yd Sled Push, heavy", "Min 2: 5 Medicine Ball Slams"],
                      "Sled taken? 20-yd shuttle sprint"),
         "note": note},
        {"title": "Upper Power: Bench", "warmup": W_PUSH,
         "jumps": [[FC, f"Barbell Bench Press {H} → Plyometric Push-Up 4 → Med Ball Chest Pass 5 → Medicine Ball Slams 5", N],
                   ["Pogo Hops", "4 × 25", "Quick off the floor"],
                   ["Lateral Pogo Hops", "2 × 20", "Side to side over a line"]],
         "strength": [["Explosive Pull-Up", "5 × 3, fast up", "Bodyweight, chest to bar if you can · band to scale"],
                      ["Dumbbell Rows", "2 × 6/side, fast up", "Pull hard, lower slow"],
                      ["Prone YTW", "2 × 8", "Light, squeeze each position"]],
         "cond": iv(8, 15, 45, "All-out 15 sec", ["Assault bike or Treadmill Sprint"], "Machines taken? 30-yd sprint"),
         "note": note},
        {"title": "Lower Power: Hinge", "warmup": W_HINGE,
         "jumps": [[FC, f"Trap Bar Deadlift {H} → Broad Jump 4 → Trap Bar Jump 5 → Pogo Hops 10",
                    N + " · trap bar jump 20–30% of your deadlift"],
                   ["Single-Leg Hop", "3 × 5/side", "Small hops, stable knee"],
                   ["Box Drop to Stick", "3 × 5", "Drop, stick, freeze 2 sec"],
                   ["Pogo Hops", "2 × 20", "Quick off the floor"]],
         "strength": [["Heavy KB Swings", "4 × 6", "Snap the hips · heaviest bell you can move fast"],
                      ["Nordic Hamstring Curl", "2 × 5", "Slow lowering · band assist OK"],
                      ["Waiter's Walk", "2 × 40 yd/side", "Lock the elbow, ribs down"]],
         "cond": iv(8, 10, 50, "Short sprints, full rest", ["Treadmill Sprint or 20-yd shuttle"],
                    "Treadmill taken? Shuttle sprint"),
         "note": note},
        {"title": "Lower Power: Front Squat", "warmup": W_FS,
         "jumps": [[FC, f"Front Squat {H} → Box Jump 5 → DB Jump Squat 5 → Pogo Hops 10", N + " · elbows high"],
                   ["Lateral Pogo Hops", "3 × 20", "Side to side over a line"],
                   ["Vertical Jump", "4 × 4", "Max height, land soft"]],
         "strength": [["Explosive Pull-Up", "4 × 3, fast up", "Band to scale · rest 2:00"],
                      ["Elevated Bird Dog Row", "2 × 6/side, fast up", "Flat back"],
                      ["Face Pull", "2 × 15", "Cable taken? Band face pull"]],
         "cond": amrap(8, "Smooth and fast", ["5 Pull-Ups", "8 Medicine Ball Slams", "10 Walking Lunge steps"],
                       "Band pull-ups or Dumbbell Rows"),
         "note": note},
        {"title": "Full Body Power", "warmup": W_FULL,
         "jumps": [[FC, "Goblet Squat 3 (heavy, RPE 7, fast) → Lateral Bounds 3/side → DB Jump Squat 5 → Pogo Hops 10",
                    "Rest 10–20 sec between steps, 3:00 between rounds"],
                   ["Ankle Spring Series", "3 × 20", "Stiff ankles, fast feet"]],
         "strength": [["DB Push Press", "5 × 3 @ RPE 7 + 5 MB Chest Pass", "Contrast: press fast, then throw · rest 2:00"],
                      ["Windmill MB Throw", "3 × 5/side", "Max intent, full rotation"],
                      ["Copenhagen Plank", "2 × 30 sec/side", "Short lever (knee) to scale"]],
         "cond": emom(10, "5 rounds · fast reps", ["Min 1: 10 KB Swings", "Min 2: 6 Medicine Ball Slams"], "Lighter bell"),
         "note": note},
        {"title": "Saturday Partner WOD", "warmup": W_SPEED,
         "jumps": [["Pogo Hops", "3 × 20", "Partner counts"],
                   ["Broad Jump", "5 × 4", "Stick every landing"],
                   ["Accel Sprint + Repeated Broad Jump", "8 × (1 + 3)", "Sprint 10 yd into 3 broad jumps"],
                   ["Hurdle Hops", "3 × 5", "No hurdles? Tuck jumps"]],
         "strength": [["Sled Push", "6 × 20 yd, heavy", "One partner pushes, one rests · sled taken? 20-yd sprint"],
                      ["Single-Arm Farmer Walk", "3 × 50 yd/side", "Ribs down"]],
         "cond": amrap(15, "You go, I go", ["A: 10 cal Assault bike", "B: 10 KB Swings + 5 Medicine Ball Slams", "Switch when A is done"],
                       "Bike taken? 150m run", label="Partner AMRAP 15"),
         "note": "Partner day. Short, fast, all-out."},
        SUNDAY,
    ]


# ═════════════════════════ ATHLETE ═════════════════════════


def ath_power(wk):
    """Power wk 2 (Dec 14) or wk 3 (Dec 21)."""
    two = wk == 2
    H = "3 @ RPE 8, fast" if two else "1 @ RPE 7.5, fast"
    N = (f"Power wk {wk}: " + ("heavier bar, still max speed" if two else "one heavy fast rep, then jump") +
         " · 10–20 sec between steps, 3:00 between rounds")
    note = ("Power wk 2: heavier heavy step, more jumps. Every rep fast." if two else
            "Last power week: one heavy fast rep per round, the most jumps of the block. Strength starts Dec 28.")
    return [
        {"title": "Lower Power: Hinge", "warmup": W_SPEED,
         "jumps": [[FC, f"Trap Bar Deadlift {H} → Broad Jump {4 if two else 5} → Trap Bar Jump 5 → Pogo Hops 10",
                    N + " · trap bar jump 20–30% of your deadlift"],
                   ["Single-Leg Bound", "3 × 6/side", "Big and controlled"],
                   ["Lateral Bounds", f"3 × {6 if two else 7}/side", "Stick each landing 1 sec"],
                   ["Pogo Hops", "2 × 20", "Quick off the floor"]],
         "strength": [["Nordic Hamstring Curl", f"2 × {6 if two else 4}", "Slow lowering · band assist OK"],
                      ["Single-Leg RDL", "2 × 6/side, heavier", "Hold a rack if you need balance"],
                      ["TK Palof", "2 × 12/side", "Ribs down"]],
         "cond": emom(10 if two else 8, f"{5 if two else 4} rounds · max intent",
                      ["Min 1: 20 yd Sled Push, heavy", "Min 2: 5 Medicine Ball Slams"],
                      "Sled taken? 20-yd shuttle sprint"),
         "note": note},
        {"title": "Upper Power: Press", "warmup": W_UPPER_A,
         "jumps": [[FC, f"DB Bench Press {H if two else '3 @ RPE 8, fast'} → Plyometric Push-Up 4 → Med Ball Chest Pass 5 → Medicine Ball Slams 5",
                    N if two else "Power wk 3: heaviest DBs of the block, every rep fast · 3:00 between rounds"],
                   ["Pogo Hops", f"4 × {25 if two else 27}", "Quick off the floor"],
                   ["Lateral Pogo Hops", "2 × 25", "Side to side over a line"],
                   ["Ankle Spring Series", "2 × 12", "Stiff ankles"]],
         "strength": [["Explosive Pull-Up", f"{'6 × 3' if two else '5 × 2'}, fast up",
                       "Chest to bar if you can · add a light DB on wk 3 if it's easy · band to scale"],
                      ["Elevated Bird Dog Row", "3 × 6/side, fast up", "Pull hard, lower slow"],
                      ["Prone YTW", "2 × 10", "Light, squeeze each position"]],
         "cond": emom(10, "5 rounds · fast reps", ["Min 1: 10 KB Swings", "Min 2: 6 Medicine Ball Slams"], "Lighter bell"),
         "note": note},
        {"title": "Speed + Front Squat Power", "warmup": W_SPEED,
         "jumps": [[FC, f"Front Squat {H} → Box Jump 5 → DB Jump Squat 5 → Pogo Hops 10", N + " · elbows high"],
                   ["Broad Jump", "6 × 5", "Stick every landing"],
                   ["Single-Leg Hop", "3 × 6/side", "Small hops, stable knee"],
                   ["Box Drop to Stick", f"3 × {5 if two else 6}", "Drop, stick, freeze 2 sec"]],
         "strength": [["Acceleration Sprint", f"{'8 × 20 yd' if two else '6 × 10 yd + 4 × 20 yd'}",
                       "Full recovery, walk back · every rep 100%"],
                      ["Heavy KB Swings", "4 × 6", "Heavier than last week"],
                      ["Kettlebell Teapot", "2 × 8/side", "Slow and controlled"]],
         "cond": iv(8 if two else 10, 10, 50, "Short sprints, full rest", ["Treadmill Sprint or 20-yd shuttle"],
                    "Treadmill taken? Shuttle sprint"),
         "note": note},
        {"title": "Upper Speed + Rotation", "warmup": W_UPPER_A,
         "jumps": [["Windmill MB Throw", "4 × 5/side", "Max intent, full rotation"],
                   ["Lateral Pogo Hops", "4 × 25", "Side to side over a line"],
                   ["Vertical Jump", "5 × 4", "Max height, land soft"],
                   ["Jump Squats", "3 × 6", "Bodyweight, max height"]],
         "strength": [["DB Push Press", f"{'5 × 3 @ RPE 8' if two else '5 × 2 @ RPE 8.5'} + 5 MB Chest Pass",
                       "Contrast: press fast, then throw · racks are Build's today · rest 2:00"],
                      ["Dumbbell Rows", "3 × 6/side, fast up", "Pause at the hip"],
                      ["Copenhagen Plank", "2 × 30 sec/side", "Short lever (knee) to scale"]],
         "cond": amrap(8, "Smooth and fast", ["5 Pull-Ups", "8 Medicine Ball Slams", "10 Walking Lunge steps"],
                       "Band pull-ups or Dumbbell Rows"),
         "note": note},
        {"title": "Lower Power: Squat", "warmup": W_SPEED,
         "jumps": [[FC, f"Back Squat {H} → Hurdle Hops {5 if two else 6} → Trap Bar Jump 5 → Pogo Hops 10",
                    N + f" · {SB} · no hurdles? Tuck jumps"],
                   ["Lateral Bounds", f"3 × {6 if two else 7}/side", "Stick each landing 1 sec"],
                   ["Single-Leg Hop", "3 × 6/side", "Small hops, stable knee"]],
         "strength": [["Hip Thrust", f"3 × {6 if two else 5}, fast up", "Shoulders on the bench, drive hard"],
                      ["Dumbbell Reverse Lunge", "2 × 6/leg, fast up", "Drive through the front foot"],
                      ["Calf Raises / Cool Guy Leans", "3 × 12, fast up", "Pause at the top"]],
         "cond": iv(6 if two else 8, 15, 45, "All-out 15 sec", ["Assault bike or Treadmill Sprint"],
                    "Machines taken? 30-yd sprint"),
         "note": note},
        {"title": "Saturday Sprint Day", "warmup": W_SPEED,
         "jumps": [["Pogo Hops", f"3 × {20 if two else 22}", "Quick off the floor"],
                   ["Broad Jump", "6 × 4", "Stick every landing"],
                   ["Accel Sprint + Repeated Broad Jump", f"{8 if two else 9} × (1 + 3)", "Sprint 10 yd into 3 broad jumps"],
                   ["Hurdle Hops", "3 × 5", "No hurdles? Tuck jumps"]],
         "strength": [["Sprint", f"{'8 × 30 yd' if two else '6 × 40 yd'}", "Full recovery · every rep 100%"],
                      ["Sled Push", f"{'6' if two else '5'} × 20 yd, heavy", "Low hips · sled taken? 20-yd sprint"]],
         "cond": amrap(12, "You go, I go", ["A: 2 × 20-yd shuttle sprint", "B: 10 KB Swings", "Switch when A is back"],
                       "Lighter bell · jog the shuttle", label="Partner AMRAP 12"),
         "note": note},
        SUNDAY,
    ]


def ath_ecc1():
    H = "3 · 6-sec lower @ RPE 7"
    N = ("Eccentric wk 1: 6-second lowering every rep, then drive up · "
         "10–20 sec between steps, 3:00 between rounds · every jump max intent")
    note = "Strength block 2 starts: slow 6-second lowering, lighter bar. Expect sore legs. Log your heavy-step weight."
    return [
        {"title": "Lower ME: Trap Bar", "warmup": W_HINGE,
         "jumps": [[FC, f"Trap Bar Deadlift {H} → Broad Jump 4 → Trap Bar Jump 4 → Pogo Hops 10", N],
                   ["Lateral Bounds", "3 × 6/side", "Stick each landing 1 sec"],
                   ["Pogo Hops", "2 × 20", "Quick off the floor"]],
         "strength": [["Eccentric Nordic HC", "2 × 4", "6-sec lowering · band assist OK"],
                      ["Single-Leg RDL", "2 × 8/side", "3-sec lowering"],
                      ["TK Palof", "2 × 10/side", "Ribs down"]],
         "cond": emom(8, "4 rounds", ["Min 1: 20 yd Sled Push", "Min 2: 10 KB Swings"], "Sled taken? 20-yd shuttle sprint"),
         "note": note},
        {"title": "Upper ME: DB Bench", "warmup": W_UPPER_A,
         "jumps": [[FC, "DB Bench Press 4 · 6-sec lower @ RPE 7 → Plyometric Push-Up 4 → Med Ball Chest Pass 5 → Medicine Ball Slams 5",
                    "Eccentric wk 1: 6-sec lowering on the press only · racks are Build's today"],
                   ["Pogo Hops", "4 × 25", "Quick off the floor"],
                   ["Ankle Spring Series", "3 × 12", "Stiff ankles"]],
         "strength": [["Pull-Up", "4 × 4 · 6-sec lower", "Add weight if you can · band to scale · rest 2:00"],
                      ["Dumbbell Rows", "2 × 8/side · 3-sec lower", "Pause at the hip"],
                      ["Prone YTW", "2 × 8", "Light, squeeze each position"]],
         "cond": amrap(8, "Smooth", ["8 Inchworm Push-Ups", "10 KB Swings", "10/8 cal Assault bike"], "Bike taken? 150m run"),
         "note": note},
        {"title": "Lower ME: Front Squat + Speed", "warmup": W_SPEED,
         "jumps": [[FC, f"Front Squat {H} → Box Jump 4 → DB Jump Squat 4 → Pogo Hops 10", N + " · elbows high"],
                   ["Broad Jump", "5 × 4", "Stick every landing"],
                   ["Box Drop to Stick", "3 × 5", "Drop, stick, freeze 2 sec"],
                   ["Pogo Hops", "2 × 15", "Quick off the floor"]],
         "strength": [["Acceleration Sprint", "6 × 20 yd", "Full recovery · every rep 100%"],
                      ["Dumbbell Reverse Lunge", "2 × 6/leg · 3-sec lower", "Drive up fast"],
                      ["Kettlebell Teapot", "2 × 8/side", "Slow and controlled"]],
         "cond": iv(6, 15, 45, "All-out 15 sec", ["Assault bike or Treadmill Sprint"], "Machines taken? 30-yd sprint"),
         "note": note},
        {"title": "Upper DE: Push Press + Rotation", "warmup": W_UPPER_A,
         "jumps": [["Windmill MB Throw", "4 × 5/side", "Max intent, full rotation"],
                   ["Lateral Pogo Hops", "4 × 22", "Side to side over a line"],
                   ["Vertical Jump", "4 × 4", "Max height, land soft"]],
         "strength": [["DB Push Press", "8 × 3 @ RPE 7, max speed", "Dynamic effort: every rep fast · rest 1:00 · racks are Build's"],
                      ["Elevated Bird Dog Row", "3 × 8/side", "Flat back, pull to the hip"],
                      ["Copenhagen Plank", "2 × 25 sec/side", "Short lever (knee) to scale"]],
         "cond": emom(10, "5 rounds", ["Min 1: 5 Pull-Ups", "Min 2: 8 Medicine Ball Slams"], "Band pull-ups or Dumbbell Rows"),
         "note": note},
        {"title": "Lower ME: Back Squat", "warmup": W_SQUAT,
         "jumps": [[FC, f"Back Squat {H} → Hurdle Hops 4 → Trap Bar Jump 4 → Pogo Hops 10",
                    N + f" · {SB} · no hurdles? Tuck jumps"],
                   ["Lateral Bounds", "3 × 6/side", "Stick each landing 1 sec"],
                   ["Single-Leg Hop", "3 × 5/side", "Small hops, stable knee"]],
         "strength": [["Hip Thrust", "3 × 8 · 3-sec lower", "Shoulders on the bench"],
                      ["Lengthened Ham Iso", "2 × 30 sec/side", "Long hamstring, push the heel down"],
                      ["Calf Raises / Cool Guy Leans", "3 × 10 · 3-sec lower", "Pause at the top"]],
         "cond": iv(6, 20, 70, "Hard :20", ["Assault bike or Treadmill Sprint"], "Machines taken? 40-yd sprint"),
         "note": note},
        {"title": "Saturday Sprint Day", "warmup": W_SPEED,
         "jumps": [["Pogo Hops", "3 × 20", "Quick off the floor"],
                   ["Broad Jump", "5 × 4", "Stick every landing"],
                   ["Accel Sprint + Repeated Broad Jump", "6 × (1 + 3)", "Sprint 10 yd into 3 broad jumps"],
                   ["Hurdle Hops", "3 × 5", "No hurdles? Tuck jumps"]],
         "strength": [["Sprint", "6 × 40 yd", "Full recovery · every rep 100%"],
                      ["Sled Pull", "4 × 30 yd", "Walk it back · sled taken? Backward walk with a band"]],
         "cond": amrap(12, "You go, I go", ["A: 2 × 20-yd shuttle sprint", "B: 10 KB Swings", "Switch when A is back"],
                       "Lighter bell · jog the shuttle", label="Partner AMRAP 12"),
         "note": note},
        SUNDAY,
    ]


# Foot contacts per day, Mon–Sat (checked against the jumps above; every day ≥ 80)
CONTACTS = {
    "Build Conc 1": [173, 132, 172, 154, 158, 123],
    "Build Conc 2": [179, 138, 178, 0, 0, 128],    # Thu/Fri closed; Sat = FS FC 88 + broad 40
    "Build Power 1": [186, 140, 161, 0, 0, 139],   # Thu/Fri closed; Sat = FS FC 80 + broad 20, sprint-broad 24, hurdle 15
    "Athlete Power 2": [188, 174, 161, 138, 152, 123],
    "Athlete Power 3": [198, 182, 164, 0, 0, 132],  # Thu/Fri closed
    "Athlete Ecc 1": [148, 136, 137, 0, 0, 113],    # Thu/Fri closed
}

WEEKS = [
    (dt.date(2026, 12, 14), build_conc(1), "Strength · Week 5 of 6 (Concentric)", ath_power(2), "Power · Week 2 of 3"),
    (dt.date(2026, 12, 21), build_conc(2), "Strength · Week 6 of 6 (Concentric)", ath_power(3), "Power · Week 3 of 3"),
    (dt.date(2026, 12, 28), build_power1(), "Power · Week 1 of 3", ath_ecc1(), "Strength · Week 1 of 6 (Eccentric)"),
]


# Wes, 2026-12-02: gym CLOSED Dec 24, 25, 31 and Jan 1 (open gym included).
CLOSED = {
    "2026-12-24": ("Christmas Eve", "Sat Dec 26"),
    "2026-12-25": ("Christmas Day", "Sat Dec 26"),
    "2026-12-31": ("New Year's Eve", "Sat Jan 2"),
    "2027-01-01": ("New Year's Day", "Sat Jan 2"),
}
# Build loses Thursday's front squat in those weeks, so it moves to Saturday (racks are free on weekends).
SAT_FS = {"2026-12-26": "2 @ RPE 8.5–9, fast up", "2027-01-02": "3 @ RPE 7, fast"}


def closed_day(name, back):
    return {
        "title": f"Gym Closed · {name}", "warmup": "Optional, at home", "jumps": [],
        "strength": [["The gym is closed today", name, f"Back open {back}, 9 AM – 3 PM"],
                     ["Optional: walk", "30–45 min", "Outside, with the family"]],
        "cond": {"format": "Mobility 10 × 1:00", "subtitle": "5 positions, 2 rounds · 10 sec to switch",
                 "timer": {"type": "interval", "work": 60, "rest": 10, "rounds": 10},
                 "items": ["Hip Mobility Flow", "Dynamic Pigeon Isometric (each side)", "90/90 with Thoracic Rotation",
                           "Couch Stretch (each side)", "90/90 Breathing: 5 sec in, 5 sec out"],
                 "scaling": "Go easy. Nose breathing the whole time"},
        "note": "Merry Christmas from Bad Batch." if "Christmas" in name else "Happy New Year from Bad Batch.",
    }


def add_holidays(days, start, build=False):
    out = []
    for i, d in enumerate(days):
        date = (start + dt.timedelta(days=i)).isoformat()
        if date in CLOSED:
            d = closed_day(*CLOSED[date])
        elif build and date in SAT_FS:
            d = {**d, "title": "Saturday: Front Squat + Partner WOD", "warmup": W_FS,
                 "jumps": [[FC, f"Front Squat {SAT_FS[date]} → Hurdle Hops 5 → DB Jump Squat 5 → Pogo Hops 10"
                            if date == "2027-01-02" else
                            f"Front Squat {SAT_FS[date]} → Hurdle Hops 5 → DB Jump Squat 5 → Pogo Hops 12",
                            "Moved from Thursday (gym closed) · elbows high · no hurdles? Tuck jumps · "
                            "3:00 between rounds, then the partner WOD"]] +
                          [j for j in d["jumps"] if j[0] != "Pogo Hops"],
                 "note": "Front squat moved here from Thursday (gym closed). Then the partner WOD."}
        out.append(d)
    return out


if __name__ == "__main__":
    for k, v in CONTACTS.items():
        assert min(x for x in v if x) >= 80, k
        print(f"{k}: {v} = {sum(v)}")
    for start, bdays, bblock, adays, ablock in WEEKS:
        base.START = start
        base.write(ROOT / "wods", add_holidays(bdays, start, build=True), bblock)
        base.write(ROOT / "wods" / "t2", add_holidays(adays, start), ablock)
