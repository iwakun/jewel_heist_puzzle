#!/usr/bin/env python3
"""Regenerate the Markdown deliverables from puzzle_data.json.

    python3 build_docs.py

Writes puzzle_spec.md, clues_detective_a.md (Hours 1, 3, 5), clues_detective_b.md
(Hours 2, 4, 6), clues_all_hours.md and solve_guide.md.

instructions.md is hand-edited by the designer: it is only created when missing.
Pass --reset-instructions to overwrite it with the generated default. Clue wording comes from each clue's "text" field, so edits made
in puzzle_data.json flow through; the walkthrough is re-derived by running the
human-logic simulator on the current data.
"""
import json
import sys
from pathlib import Path

import puzzle_core as pc
from puzzle_core import (SUSPECTS, NAMES, ROOM_NAMES, ROOM_ORDER, ADJ, HumanSim,
                         partner_constraints, cell_name, RULE_LABEL)

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "puzzle_data.json").read_text())
ROOMS = {int(h): r for h, r in DATA["rooms_by_hour"].items()}
SCHED = {int(h): {s: tuple(p) for s, p in v.items()} for h, v in DATA["schedule"].items()}
HOURS = {int(h): v for h, v in DATA["hours"].items()}

RULES = """\
1. **Six hours, six suspects.** Each map is one hour (Hour 1 to Hour 6). All six
   suspects (A to F) are somewhere in the Museum every hour. Every one of the
   36 floor squares can be used, benches included. The exhibits sit in wall
   alcoves off the floor and can't be stood on.
2. **One per row, one per column.** In every hour, each row of the 6×6 floor
   has exactly one suspect, and so does each column.
3. **Always on the move.** From one hour to the next, every suspect walks
   through one door into a *different* room. Nobody stays put, and nobody passes
   through a room without stopping. Only the rooms matter: the door just has to
   join the old room to the new one, and the suspect can then be on any square
   of the new room.
4. **The Jewel.** It starts in its case in The Grand Hall.
   - *Theft:* the first suspect to be **alone** in The Grand Hall takes it.
   - *Handoff:* in any later hour, if the holder shares a room with **exactly
     one** other suspect, that person ends the hour holding the Jewel. If the
     holder is alone, or shares the room with two others, the Jewel stays put.
5. **Goal:** who holds the Jewel at the end of Hour 6?"""

GLOSSARY = """\
| Clue says… | It means the suspect stands on… |
| :--- | :--- |
| *sitting on a bench* | a bench square |
| *by a window* | a square with a window in its outside wall |
| *in front of a painting* | a square with a painting hung on its own wall |
| *in front of a statue* / *beside a stone column* / *in front of the sarcophagus* / *in front of the Jewel* | a floor square touching that exhibit's alcove (edge to edge) |
| *in front of a door* | either of the two squares a door connects |
| *further north / west than X* | a row nearer the top / a column nearer the left than X (any distance) |
| *diagonally next to X* | a square touching X's square only at a corner |
| *the motion sensor in a room recorded N* | exactly N suspects were in that room |
| *exactly N people were…* / *no one was…* | counted across all six suspects in the whole Museum |
| *had their room entirely to themselves* | nobody else was in their room |

Two suspects can never share a row or column, so they're never directly
north/south/east/west of each other or side by side."""


def name_list(sus):
    names = [NAMES[s] for s in sus]
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def partner_ask(h):
    pinfo = HOURS[h]["partner_info"]
    if not pinfo:
        return None
    if len(pinfo["suspects"]) == 6:
        return f"where **everyone** was in Hour {pinfo['hour']}"
    return f"which rooms **{name_list(pinfo['suspects'])}** were in during Hour {pinfo['hour']}"


ROOM_ABBR = {"E": "Eg", "S": "So", "L": "La", "M": "Ma", "B": "Br", "G": "Gr"}


def grid_md(h, mark=None):
    sched = SCHED[h]
    at = {p: s for s, p in sched.items()}
    lines = ["|    | C1 | C2 | C3 | C4 | C5 | C6 |", "| :-: | :-: | :-: | :-: | :-: | :-: | :-: |"]
    for r in range(1, 7):
        row = []
        for c in range(1, 7):
            room = pc.ROOM_OF[(r, c)]
            s = at.get((r, c))
            if s:
                cell = f"**{s}**" + ("💎" if s == mark else "")
            else:
                cell = f"<sub>{ROOM_ABBR[room]}</sub>"
            row.append(cell)
        lines.append(f"| R{r} | " + " | ".join(row) + " |")
    return "\n".join(lines)


def room_table():
    lines = ["| Room | Squares | Most people it can hold | Doors lead to |",
             "| :--- | :-: | :-: | :--- |"]
    for R in ROOM_ORDER:
        n = len(pc.ROOM_CELLS[R])
        to = ", ".join(ROOM_NAMES[x] for x in sorted(ADJ[R], key=ROOM_ORDER.index))
        lines.append(f"| {ROOM_NAMES[R]} | {n} | {pc.CAPACITY[R]} | {to} |")
    return "\n".join(lines)


def cast_line():
    return " · ".join(f"**{s}** {NAMES[s]}" for s in SUSPECTS)


# ------------------------------------------------------------------ sheets

def clue_list(hours):
    out = []
    for h in hours:
        out += [f"# Hour {h}", ""]
        out += [f"{i}. {c['text']}" for i, c in enumerate(HOURS[h]["clues"], 1)]
        out.append("")
    return "\n".join(out)


def instructions_doc():
    out = ["# Jewel Heist — Instructions", "",
           "Someone has lifted the Jewel from the Museum's Grand Hall. Six suspects spent the "
           "evening moving from room to room, and the security logs give you six hours of "
           "evidence. Work out where everyone stood each hour, follow the Jewel, and name who "
           "has it at the end.", "",
           "**Two detectives work together.** Detective A has the clues for **Hours 1, 3 and 5**; "
           "Detective B has **Hours 2, 4 and 6**. Use one printed map per hour and pencil each "
           "suspect's letter into their square.", "",
           f"**Suspects:** {cast_line()}", "",
           "## Rules", "", RULES, "",
           "## Reading the clues", "", GLOSSARY, "",
           "## Working together", "",
           "Hours 1 and 2 can each be solved alone, so start at the same time. From Hour 3 on, "
           "each hour needs facts from the hour your partner just solved:", "",
           "| Hour | Solved by | Before you start, ask your partner… |",
           "| :-: | :-: | :--- |"]
    for h in range(1, 7):
        ask = partner_ask(h)
        out.append(f"| {h} | Detective {HOURS[h]['detective']} | "
                   f"{ask[0].upper() + ask[1:] if ask else 'Nothing, solve it on your own'} |")
    out += ["",
            "Quick check: every suspect's Hour 2 room must be through a door from their Hour 1 "
            "room. If it isn't, one of you has made a mistake.", "",
            "Playing solo? Use the all-hours clue sheet and solve the hours in order.", "",
            "## Final question", "",
            "Together, follow the Jewel hour by hour. **Who holds it at the end of Hour 6?**"]
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ spec

def spec_doc():
    v = DATA["meta"]
    lines = [
        "# Jewel Heist — Puzzle Spec & Host Overview", "",
        "A two-player cooperative logic puzzle that combines Murdoku-style grid deduction "
        "with Kronologic-style movement tracking. Target time is 35 to 50 minutes.", "",
        "## Cast", "", cast_line(), "",
        "## Rules (as printed in instructions.md)", "", RULES, "",
        "## The Museum", "",
        "The floor plan is the locked template `assets/museum_floorplan_template.svg`. "
        "The walkable floor is a 6×6 grid. Every exhibit (statues, columns, the sarcophagus "
        "and the Jewel case) sits in an alcove off that grid and can't be stood on.", "",
        room_table(), "",
        "The Egyptian Gallery is one square wide (a single column), so it can never hold "
        "more than one person.", "",
        "## Clue phrasing", "", GLOSSARY, "",
        "Coordinates `R#C#` appear only in host material. Rows are numbered 1 to 6 from north "
        "to south and columns 1 to 6 from west to east, counting walkable squares only.", "",
        "## How the two detectives interlock", "",
        "| Hour | Detective | Tier | Needs from partner | Clues | Difficulty |",
        "| :-: | :-: | :--- | :--- | :-: | :-: |",
    ]
    tier_name = {"solo": "Solo-solvable", "balanced": "Balanced co-op",
                 "movement": "Movement-heavy co-op"}
    for h in range(1, 7):
        hd = HOURS[h]
        p = hd["partner_info"]
        need = "—" if not p else (f"all rooms, Hour {p['hour']}" if len(p["suspects"]) == 6
                                  else f"{name_list(p['suspects'])}'s rooms, Hour {p['hour']}")
        lines.append(f"| {h} | {hd['detective']} | {tier_name[hd['tier']]} | {need} | "
                     f"{len(hd['clues'])} | {hour_difficulty(h):.1f} / 10 |")
    lines += [
        "",
        "Difficulty climbs from about 3–4 (Hours 1–2) through 5–6 (Hours 3–4) to 7–9 "
        "(Hours 5–6). It's measured by `solve_and_verify.py`: the human-logic simulator always "
        "takes the easiest step available, each step costs effort according to how much you "
        "must hold in your head, and the total is scaled so the first playtested Hour 1 "
        "(rated 8/10) scores 8. Treat it as a model to check against playtests, not a "
        "measurement.", "",
        "Play runs as a relay. Both detectives start together: A solves Hour 1 while B solves "
        "Hour 2, and neither needs the other for these. B then passes the needed Hour 2 facts "
        "to A for Hour 3, A passes Hour 3 facts to B for Hour 4, and so on. Players are not "
        "told which facts to share, so working that out is part of the puzzle. The column above "
        "is the minimum each hour needs, which makes a good hint. Sharing every room is also "
        "proven to work for each hour. Hours 1 and 2 also give a free error "
        "check, because every suspect's Hour 2 room must be through a door from their Hour 1 room.", "",
        "## Host overview", "",
        "- **Materials:** six copies of the blank map per team (or three per detective), "
        "`instructions.md` (one copy each), `clues_detective_a.md` (Hours 1, 3, 5) and "
        "`clues_detective_b.md` (Hours 2, 4, 6), and pencils. `clues_all_hours.md` has every "
        "hour on one sheet, for solo play or for the host.",
        "- **Answer key:** `svg/solution_hour1.svg` to `solution_hour6.svg`. The ringed letter "
        "with the gold diamond is whoever holds the Jewel at the end of that hour.",
        "- **Hints and full walkthrough:** `solve_guide.md`, which also has the final answer.",
        "- **Proof:** `verification_report.md`, produced by `python3 solve_and_verify.py verify`.",
        "",
        "### Regenerating", "",
        "```bash",
        "python3 solve_and_verify.py verify   # re-prove everything after editing clues",
        "python3 build_docs.py                # rebuild these .md files from puzzle_data.json",
        "python3 render_assets.py             # rebuild svg/solution_hour*.svg",
        "python3 build_pdf.py                 # rebuild jewel_heist_packet.pdf (player packet)",
        "# history: the commands that produced this puzzle. puzzle_data.json is the",
        "# source of truth; replaying them in order is not guaranteed to be byte-identical.",
        f"python3 solve_and_verify.py generate --seed {v['generator_seed']}",
        *[f"python3 solve_and_verify.py reclue --hour {r['hour']} --seed {r['seed']} --tries {r['tries']}"
          + (" --repose" if r.get("repose") else "") for r in v.get("reclued", [])],
        "```", "",
        "You can reword any clue's `text` field in `puzzle_data.json` without re-proving "
        "anything. The proof depends only on the structured fields (`type`, `suspect`, "
        "`room`, …). If you change one of those, run `verify` again.",
    ]
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------------ guide

EVENT_TEXT = {
    "no_theft": "No theft. The Grand Hall holds {g}, so nobody is alone with the Jewel.",
    "theft": "**Theft!** {who} is alone in The Grand Hall and takes the Jewel.",
    "no_transfer": "No handoff. The holder, {holder}, is in {room} with two others, so nothing changes hands.",
    "transfer": "**Handoff.** {holder} shares {room} with only {to}, so {to} now has the Jewel.",
}


def event_line(ev):
    e = ev["event"]
    if e == "no_theft":
        return EVENT_TEXT[e].format(g=name_list(ev["grand_hall"]) if ev["grand_hall"] else "no one")
    if e == "theft":
        return EVENT_TEXT[e].format(who=NAMES[ev["holder_after"]])
    holder = NAMES[ev["holder_before"]]
    room = ROOM_NAMES[ev["holder_room"]]
    if e == "no_transfer":
        n = ev["holder_room_occupancy"]
        if n == 1:
            return f"No handoff. The holder, {holder}, is alone in {room}."
        return EVENT_TEXT[e].format(holder=holder, room=room, n=n)
    return EVENT_TEXT[e].format(holder=holder, room=room, to=NAMES[ev["holder_after"]])


def hour_partner(h):
    hd = HOURS[h]
    return partner_constraints(hd["partner_info"], ROOMS) if hd["partner_info"] else []


def hour_difficulty(h):
    sim = HumanSim(HOURS[h]["clues"], hour_partner(h))
    return sim.difficulty() if sim.run() else float("nan")


def walkthrough(h):
    hd = HOURS[h]
    partner = partner_constraints(hd["partner_info"], ROOMS) if hd["partner_info"] else []
    sim = HumanSim(hd["clues"], partner)
    ok = sim.run()
    lines = []
    if not ok:
        lines.append("> ⚠️ The human-logic simulator could not finish this hour with the current "
                     "data. Run `solve_and_verify.py verify`.")
    hardest = max(range(len(sim.steps)), key=lambda i: sim.steps[i]["cost"]) if sim.steps else -1
    for n, st in enumerate(sim.steps, 1):
        tag = RULE_LABEL[st["rule"]]
        if n - 1 == hardest and st["cost"] > 0:
            tag = "🔑 key step · " + tag
        if st["ref"] is not None:
            tag = f"Clue {st['ref'] + 1}" if st["rule"] == "given" else f"{tag} · clue {st['ref'] + 1}"
        line = f"{n}. *{tag}.* {st['why']}"
        if st["effects"] and st["rule"] not in ("line",):
            line += " → " + "; ".join(st["effects"])
        for s, cell in st["placed"]:
            line += f" **✔ {NAMES[s]} ({s}) is at {cell_name(tuple(cell))}.**"
        lines.append(line)
    return "\n".join(lines)


def guide_doc():
    ans = DATA["answer"]
    tl = DATA["jewel_timeline"]
    out = ["# Jewel Heist — Solve Guide (HOST ONLY)", "",
           f"**Answer: {ans['final_holder_name']} ({ans['final_holder']}) holds the Jewel "
           f"at the end of Hour 6.**", "",
           "## Jewel timeline", "",
           "| Hour | Event | Holder at end of hour |", "| :-: | :--- | :-: |"]
    for ev in tl:
        holder = f"{NAMES[ev['holder_after']]} ({ev['holder_after']})" if ev["holder_after"] else "— (in case)"
        out.append(f"| {ev['hour']} | {event_line(ev)} | {holder} |")
    out += ["", "## Where everyone was", "",
            "| Suspect | " + " | ".join(f"H{h}" for h in range(1, 7)) + " |",
            "| :--- |" + " :-: |" * 6]
    for s in SUSPECTS:
        out.append(f"| {s} {NAMES[s]} | " + " | ".join(
            ROOM_NAMES[ROOMS[h][s]].replace("The ", "") for h in range(1, 7)) + " |")
    out += ["", "Notation: `R#C#` means row (1 to 6, north to south) and column (1 to 6, west "
            "to east) of the walkable floor. Each step names the single technique used. "
            "*Row/column claim:* a suspect confined to one row or column owns it. *Hidden "
            "single:* only one suspect can still reach a row or column. *Counting:* sensor or "
            "feature totals. *Relation:* same room, diagonal, or north/west comparisons. Each "
            "step follows from the steps before it, so no guessing is needed. The 🔑 marks each "
            "hour's hardest step, which is the best place to give a hint.", ""]
    for h in range(1, 7):
        hd = HOURS[h]
        ev = tl[h - 1]
        out.append(f"## Hour {h} — Detective {hd['detective']} — difficulty {hour_difficulty(h):.1f}/10")
        out.append("")
        ask = partner_ask(h)
        out.append(f"**Partner input:** {'none, solved alone' if not ask else 'ask ' + ask.replace('**', '')}.")
        out.append("")
        out.append("**Clues**")
        out.append("")
        for i, c in enumerate(hd["clues"], 1):
            out.append(f"{i}. {c['text']}")
        out.append("")
        out.append("**Deduction**")
        out.append("")
        out.append(walkthrough(h))
        out.append("")
        out.append("**Solution**")
        out.append("")
        out.append(grid_md(h, ev["holder_after"]))
        out.append("")
        out.append(f"**Jewel:** {event_line(ev)}")
        out.append("")
        if hd["partner_info"] and len(hd["partner_info"]["suspects"]) < 6:
            out.append(f"*Hint if stuck:* this hour can't be solved without the partner's facts. "
                       f"Without them the clues allow several layouts.")
            out.append("")
    return "\n".join(out) + "\n"


def main():
    files = {
        "puzzle_spec.md": spec_doc(),
        "clues_detective_a.md": clue_list([1, 3, 5]),
        "clues_detective_b.md": clue_list([2, 4, 6]),
        "clues_all_hours.md": clue_list(range(1, 7)),
        "solve_guide.md": guide_doc(),
    }
    for name, text in files.items():
        (ROOT / name).write_text(text)
        print(f"wrote {name}")
    inst = ROOT / "instructions.md"
    if inst.exists() and "--reset-instructions" not in sys.argv:
        print("kept instructions.md (hand-edited; --reset-instructions to regenerate)")
    else:
        inst.write_text(instructions_doc())
        print("wrote instructions.md")


if __name__ == "__main__":
    main()
