# Jewel Heist — Puzzle Spec & Host Overview

A two-player cooperative logic puzzle that combines Murdoku-style grid deduction with Kronologic-style movement tracking. Target time is 35 to 50 minutes.

## Cast

**A** Arthur · **B** Beatrice · **C** Charles · **D** David · **E** Edgar · **F** Fiona

## Rules (as printed in instructions.md)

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
5. **Goal:** who holds the Jewel at the end of Hour 6?

## The Museum

The floor plan is the locked template `assets/museum_floorplan_template.svg`. The walkable floor is a 6×6 grid. Every exhibit (statues, columns, the sarcophagus and the Jewel case) sits in an alcove off that grid and can't be stood on.

| Room | Squares | Most people it can hold | Doors lead to |
| :--- | :-: | :-: | :--- |
| The Egyptian Gallery | 4 | 1 | The Solarium, The Landscape Gallery |
| The Solarium | 6 | 3 | The Egyptian Gallery, The Landscape Gallery, The Marble Foyer, The Grand Hall |
| The Landscape Gallery | 6 | 3 | The Egyptian Gallery, The Solarium, The Bronze Room, The Grand Hall |
| The Marble Foyer | 4 | 2 | The Solarium, The Grand Hall |
| The Bronze Room | 4 | 2 | The Landscape Gallery, The Grand Hall |
| The Grand Hall | 12 | 3 | The Solarium, The Landscape Gallery, The Marble Foyer, The Bronze Room |

The Egyptian Gallery is one square wide (a single column), so it can never hold more than one person.

## Clue phrasing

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
north/south/east/west of each other or side by side.

Coordinates `R#C#` appear only in host material. Rows are numbered 1 to 6 from north to south and columns 1 to 6 from west to east, counting walkable squares only.

## How the two detectives interlock

| Hour | Detective | Tier | Needs from partner | Clues | Difficulty |
| :-: | :-: | :--- | :--- | :-: | :-: |
| 1 | A | Solo-solvable | — | 7 | 2.8 / 10 |
| 2 | B | Solo-solvable | — | 8 | 3.2 / 10 |
| 3 | A | Balanced co-op | Beatrice and Edgar's rooms, Hour 2 | 7 | 6.2 / 10 |
| 4 | B | Balanced co-op | Arthur and Charles's rooms, Hour 3 | 6 | 5.8 / 10 |
| 5 | A | Movement-heavy co-op | all rooms, Hour 4 | 4 | 8.4 / 10 |
| 6 | B | Movement-heavy co-op | all rooms, Hour 5 | 4 | 8.6 / 10 |

Difficulty climbs from about 3–4 (Hours 1–2) through 5–6 (Hours 3–4) to 7–9 (Hours 5–6). It's measured by `solve_and_verify.py`: the human-logic simulator always takes the easiest step available, each step costs effort according to how much you must hold in your head, and the total is scaled so the first playtested Hour 1 (rated 8/10) scores 8. Treat it as a model to check against playtests, not a measurement.

Play runs as a relay. Both detectives start together: A solves Hour 1 while B solves Hour 2, and neither needs the other for these. B then passes the needed Hour 2 facts to A for Hour 3, A passes Hour 3 facts to B for Hour 4, and so on. Players are not told which facts to share, so working that out is part of the puzzle. The column above is the minimum each hour needs, which makes a good hint. Sharing every room is also proven to work for each hour. Hours 1 and 2 also give a free error check, because every suspect's Hour 2 room must be through a door from their Hour 1 room.

## Host overview

- **Materials:** six copies of the blank map per team (or three per detective), `instructions.md` (one copy each), `clues_detective_a.md` (Hours 1, 3, 5) and `clues_detective_b.md` (Hours 2, 4, 6), and pencils. `clues_all_hours.md` has every hour on one sheet, for solo play or for the host.
- **Answer key:** `svg/solution_hour1.svg` to `solution_hour6.svg`. The ringed letter with the gold diamond is whoever holds the Jewel at the end of that hour.
- **Hints and full walkthrough:** `solve_guide.md`, which also has the final answer.
- **Proof:** `verification_report.md`, produced by `python3 solve_and_verify.py verify`.

### Regenerating

```bash
python3 solve_and_verify.py verify   # re-prove everything after editing clues
python3 build_docs.py                # rebuild these .md files from puzzle_data.json
python3 render_assets.py             # rebuild svg/solution_hour*.svg
python3 build_pdf.py                 # rebuild jewel_heist_packet.pdf (player packet)
# history: the commands that produced this puzzle. puzzle_data.json is the
# source of truth; replaying them in order is not guaranteed to be byte-identical.
python3 solve_and_verify.py generate --seed 1225
python3 solve_and_verify.py reclue --hour 4 --seed 1 --tries 40
python3 solve_and_verify.py reclue --hour 5 --seed 1 --tries 60 --repose
python3 solve_and_verify.py reclue --hour 6 --seed 2 --tries 60 --repose
python3 solve_and_verify.py reclue --hour 3 --seed 1 --tries 80 --repose
python3 solve_and_verify.py reclue --hour 1 --seed 1 --tries 60
python3 solve_and_verify.py reclue --hour 2 --seed 1 --tries 60
```

You can reword any clue's `text` field in `puzzle_data.json` without re-proving anything. The proof depends only on the structured fields (`type`, `suspect`, `room`, …). If you change one of those, run `verify` again.
