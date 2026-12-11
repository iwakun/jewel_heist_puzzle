#!/usr/bin/env python3
"""Jewel Heist: deterministic generator and independent verifier.

    python3 solve_and_verify.py generate [--seed N]   # search -> puzzle_data.json
    python3 solve_and_verify.py verify                 # prove every criterion

`generate` uses bitmask solution counting (fast, for search). `verify` re-checks
everything with a separate brute-force backtracking counter that evaluates the
clue predicates directly, so the two implementations cross-check each other.
Standard library only.
"""
import argparse
import json
import math
import random
import sys
import time
from itertools import permutations, product
from pathlib import Path

import puzzle_core as pc
from puzzle_core import (SUSPECTS, NAMES, ROOM_ORDER, ROOM_CELLS, ROOM_OF, ADJ,
                         CELLS, FEATURE_CELLS, HumanSim, clue_text, clue_holds,
                         unary_cells, partner_constraints, jewel_timeline, check_arc)

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "puzzle_data.json"

DETECTIVE = {1: "A", 2: "B", 3: "A", 4: "B", 5: "A", 6: "B"}
TIER = {1: "solo", 2: "solo", 3: "balanced", 4: "balanced", 5: "movement", 6: "movement"}
CLUE_TARGET = {"solo": (5, 12), "balanced": (5, 7), "movement": (3, 4)}
# Difficulty bands on the 1-10 scale (designer requests 2026-12-10): hours 1-2
# at 2-3 (lowered from 3-4 after a second playtest), hours 3-4 at 5-6, hours 5-6 at 7-9. A band covers the displayed
# score, e.g. 3-4 means 3.0 <= score < 5.0. 10 is the cap, so 9.95 is the top.
DIFF_TARGET = {"solo": (2.0, 4.0), "balanced": (5.0, 7.0), "movement": (7.0, 9.95)}
TIER_WEIGHT = {
    # easy hours lean on direct "where is X" clues; hard hours on relations/counts
    "solo": {"in_room": 1.6, "on_feature": 1.7, "room_count": 1.1, "same_room": 0.7,
             "diagonal": 0.4, "north_of": 0.3, "west_of": 0.3, "not_in_room": 0.4},
    "balanced": {},
    "movement": {"diagonal": 1.1, "same_room": 1.2, "room_count": 1.3, "in_room": 0.7},
}
MIN_SOLO_SOLUTIONS = {"balanced": 2, "movement": 10}

# ================================================================ bitmasks
#
# Every rook placement of the 6 labelled suspects is indexed as
# iR * 720 + iC, where PERMS[iR][s] is suspect s's row and PERMS[iC][s] its
# column (0-based). A set of placements is a 518,400-bit Python int.

PERMS = list(permutations(range(6)))
NP = len(PERMS)
N = NP * NP
FULL = (1 << N) - 1
BLOCK = (1 << NP) - 1
REP = FULL // BLOCK  # bit 0 of every 720-bit block


class Masks:
    def __init__(self):
        self.row = [[0] * 7 for _ in SUSPECTS]
        self.col = [[0] * 7 for _ in SUSPECTS]
        for si in range(6):
            for iR, p in enumerate(PERMS):
                self.row[si][p[si] + 1] |= BLOCK << (NP * iR)
            pats = [0] * 7
            for iC, p in enumerate(PERMS):
                pats[p[si] + 1] |= 1 << iC
            for c in range(1, 7):
                self.col[si][c] = pats[c] * REP
        self.at = [{(r, c): self.row[si][r] & self.col[si][c] for r, c in CELLS}
                   for si in range(6)]
        self.inroom = [{R: self.cells_mask(si, ROOM_CELLS[R]) for R in ROOM_ORDER}
                       for si in range(6)]
        self.cache = {}

    def cells_mask(self, si, cells):
        m = 0
        for x in cells:
            m |= self.at[si][x]
        return m

    def exactly(self, sets, k):
        """Placements where exactly k of the per-suspect masks hold."""
        out = 0
        for combo in range(64):
            if bin(combo).count("1") != k:
                continue
            m = FULL
            for si in range(6):
                m &= sets[si] if combo >> si & 1 else FULL ^ sets[si]
                if not m:
                    break
            out |= m
        return out

    def clue(self, cl):
        key = pc.clue_key(cl)
        if key in self.cache:
            return self.cache[key]
        t = cl["type"]
        si = SUSPECTS.index(cl["suspect"]) if "suspect" in cl else None
        oi = SUSPECTS.index(cl["other"]) if "other" in cl else None
        if t in pc.UNARY:
            m = self.cells_mask(si, unary_cells(cl))
        elif t == "alone":
            m = 0
            for R in ROOM_ORDER:
                x = self.inroom[si][R]
                for o in range(6):
                    if o != si:
                        x &= FULL ^ self.inroom[o][R]
                m |= x
        elif t == "same_room":
            m = 0
            for R in ROOM_ORDER:
                m |= self.inroom[si][R] & self.inroom[oi][R]
        elif t == "diagonal":
            m = 0
            for (r, c) in CELLS:
                nb = [(r + dr, c + dc) for dr in (-1, 1) for dc in (-1, 1)
                      if 1 <= r + dr <= 6 and 1 <= c + dc <= 6]
                m |= self.at[si][(r, c)] & self.cells_mask(oi, nb)
        elif t in ("north_of", "west_of"):
            tab = self.row if t == "north_of" else self.col
            m = 0
            for a in range(1, 7):
                later = 0
                for b in range(a + 1, 7):
                    later |= tab[oi][b]
                m |= tab[si][a] & later
        elif t in pc.COUNT:
            cells = pc.count_cells(cl)
            m = self.exactly([self.cells_mask(s, cells) for s in range(6)], cl["count"])
        else:
            raise ValueError(t)
        self.cache[key] = m
        return m

    def partner(self, partner_info, rooms):
        m = FULL
        for s, cells, _ in partner_constraints(partner_info, rooms):
            m &= self.cells_mask(SUSPECTS.index(s), cells)
        return m


def decode(idx):
    iR, iC = divmod(idx, NP)
    R, C = PERMS[iR], PERMS[iC]
    return tuple((R[s] + 1, C[s] + 1) for s in range(6))


def set_bits(m, limit=None):
    b = bin(m)[:1:-1]
    out = []
    i = b.find("1")
    while i >= 0:
        out.append(i)
        if limit and len(out) >= limit:
            break
        i = b.find("1", i + 1)
    return out


# ================================================================ clue pool

TYPE_WEIGHT = {
    "in_room": 1.0, "not_in_room": 0.45, "on_feature": 1.3, "alone": 1.0,
    "same_room": 1.0, "diagonal": 0.8, "north_of": 0.55, "west_of": 0.55,
    "room_count": 1.2, "feature_count": 0.9,
}


def flavor(c):
    t = c["type"]
    if t == "on_feature" or t == "feature_count":
        return f"{t}:{c['feature']}"
    if t == "room_count":
        return "room_empty" if c["count"] == 0 else f"room_count:{c['count']}"
    if t == "in_room" and c["room"] == "E":
        return "in_egyptian"
    return t


# "nothing" ("well away from every feature and door") read as confusing in review.
EXCLUDED_FEATURES = {"nothing"}


def clue_pool(P):
    pos = dict(zip(SUSPECTS, P))
    occ = pc.occupancy(P)
    pool = []
    for s in SUSPECTS:
        R = ROOM_OF[pos[s]]
        pool.append({"type": "in_room", "suspect": s, "room": R})
        for R2 in ROOM_ORDER:
            if R2 != R and R2 != "E":
                pool.append({"type": "not_in_room", "suspect": s, "room": R2})
        for f, cells in FEATURE_CELLS.items():
            if f in EXCLUDED_FEATURES:
                continue
            if pos[s] in cells:
                pool.append({"type": "on_feature", "suspect": s, "feature": f})
        if len(occ[R]) == 1 and R != "E":
            pool.append({"type": "alone", "suspect": s})
    for i, s in enumerate(SUSPECTS):
        for o in SUSPECTS[i + 1:]:
            a, b = pos[s], pos[o]
            if ROOM_OF[a] == ROOM_OF[b]:
                pool.append({"type": "same_room", "suspect": s, "other": o})
            if abs(a[0] - b[0]) == 1 and abs(a[1] - b[1]) == 1:
                pool.append({"type": "diagonal", "suspect": s, "other": o})
            x, y = (s, o) if a[0] < b[0] else (o, s)
            pool.append({"type": "north_of", "suspect": x, "other": y})
            x, y = (s, o) if a[1] < b[1] else (o, s)
            pool.append({"type": "west_of", "suspect": x, "other": y})
    for R in ROOM_ORDER:
        pool.append({"type": "room_count", "room": R, "count": len(occ[R])})
    for f in ("bench", "window", "painting", "door"):
        pool.append({"type": "feature_count", "feature": f,
                     "count": sum(p in FEATURE_CELLS[f] for p in P)})
    for cl in pool:
        assert clue_holds(cl, P), cl
    return pool


# ================================================================ generation

def human_ok(clues, partner):
    sim = HumanSim(clues, partner)
    return sim.run(), sim


def difficulty(clues, partner):
    """Difficulty on the 1-10 scale, or None if not human-solvable."""
    sim = HumanSim(clues, partner)
    return sim.difficulty() if sim.run() else None


def sim_progress(clues, partner):
    sim = HumanSim(clues, partner)
    sim.run()
    return sum(len(d) for d in sim.dom.values())


def gen_clues(M, P, base_mask, partner, rng, usage, target, band, tier):
    pool = clue_pool(P)
    masks = [M.clue(c) for c in pool]
    cur = base_mask
    chosen = []
    seen_suspect = {s: 0 for s in SUSPECTS}

    def weight(c):
        w = TYPE_WEIGHT[c["type"]] * TIER_WEIGHT[tier].get(c["type"], 1.0)
        w /= 1 + 0.5 * usage.get(flavor(c), 0)
        if not usage.get(flavor(c)):
            w *= 1.4
        for s in pc.clue_suspects(c):
            w /= 1 + 0.6 * seen_suspect[s]
        return w

    # phase 1: greedy information gain until unique
    n = cur.bit_count()
    while n > 1:
        best, best_s = None, 0
        for i, c in enumerate(pool):
            if c in chosen:
                continue
            k = (cur & masks[i]).bit_count()
            if k == 0 or k == n:
                continue
            score = math.log2(n / k) * weight(c) * rng.uniform(0.6, 1.4)
            if score > best_s:
                best, best_s = i, score
        if best is None:
            return None
        chosen.append(pool[best])
        for s in pc.clue_suspects(pool[best]):
            seen_suspect[s] += 1
        cur &= masks[best]
        n = cur.bit_count()

    # phase 2: add clues until the human simulator gets there unaided
    ok, _ = human_ok(chosen, partner)
    guard = 0
    while not ok:
        guard += 1
        if guard > 6:
            return None
        base_left = sim_progress(chosen, partner)
        best, best_v = None, base_left
        cands = [c for c in pool if c not in chosen]
        rng.shuffle(cands)
        for c in cands[:45]:
            v = sim_progress(chosen + [c], partner) / (0.5 + weight(c))
            if v < best_v:
                best, best_v = c, v
        if best is None:
            return None
        chosen.append(best)
        ok, _ = human_ok(chosen, partner)

    # phase 2b: while too hard, add the clue that eases it most
    lo_d, hi_d = band
    d = difficulty(chosen, partner)
    while d >= hi_d:
        if len(chosen) >= target[1]:
            return None
        best, best_v = None, None
        cands = [c for c in pool if c not in chosen]
        rng.shuffle(cands)
        for c in cands[:60]:
            v = difficulty(chosen + [c], partner)
            if v is None or v >= d:
                continue
            score = v - 0.5 * weight(c)
            if best_v is None or score < best_v:
                best, best_v = c, score
        if best is None:
            return None
        chosen.append(best)
        d = difficulty(chosen, partner)

    # phase 3: prune anything not needed for uniqueness + human solvability
    order = list(range(len(chosen)))
    rng.shuffle(order)
    keep = list(chosen)
    for i in order:
        c = chosen[i]
        trial = [x for x in keep if x is not c]
        m = base_mask
        for x in trial:
            m &= M.clue(x)
        if m.bit_count() == 1:
            dt = difficulty(trial, partner)
            if dt is not None and dt < hi_d:
                keep = trial
    lo, hi = target
    if not (lo <= len(keep) <= hi):
        return None
    d = difficulty(keep, partner)
    if d is None or not (lo_d <= d < hi_d):
        return None
    return keep


def rooms_dict(P):
    return dict(zip(SUSPECTS, pc.rooms_of(P)))


def score_result(clues, sim, tier, usage):
    flavors = [flavor(c) for c in clues]
    diversity = len(set(flavors)) / len(flavors)
    novelty = len({f for f in flavors if not usage.get(f)})
    adv = sum(st["rule"] == "subset" for st in sim.steps)
    weak = sum(c["type"] in ("north_of", "west_of", "not_in_room") for c in clues)
    lo, hi = CLUE_TARGET[tier]
    mid = (lo + hi) / 2 if tier != "solo" else 8
    lo_d, hi_d = DIFF_TARGET[tier]
    off_centre = abs(sim.difficulty() - (lo_d + hi_d) / 2)
    return (diversity * 3 + novelty * 0.8 - adv * 3 - weak * 0.5
            - abs(len(clues) - mid) * 0.4 - off_centre * 1.5)


def solve_hour(M, h, room_assign, schedule_rooms, rng, usage, tries, fixed=None):
    """Pick a placement for hour h consistent with room_assign and clue it.

    With fixed=P, keep that placement and just make `tries` clueing attempts.
    """
    tier = TIER[h]
    if fixed:
        candidates = [fixed] * tries
    else:
        mask = FULL
        for si, s in enumerate(SUSPECTS):
            mask &= M.inroom[si][room_assign[s]]
        idxs = set_bits(mask)
        rng.shuffle(idxs)
        candidates = [decode(i) for i in idxs[:tries]]
    best = None
    for P in candidates:
        if tier == "solo":
            options = [None]
        elif tier == "movement":
            options = [list(SUSPECTS)]
        else:
            options = [[s] for s in SUSPECTS] + [[a, b] for i, a in enumerate(SUSPECTS)
                                                 for b in SUSPECTS[i + 1:]]
            rng.shuffle(options)
            options = options[:8]
        for sus in options:
            pinfo = {"hour": h - 1, "suspects": sus} if sus else None
            partner = partner_constraints(pinfo, schedule_rooms) if pinfo else []
            base = M.partner(pinfo, schedule_rooms) if pinfo else FULL
            clues = gen_clues(M, P, base, partner, rng, usage, CLUE_TARGET[tier],
                              DIFF_TARGET[tier], tier)
            if not clues:
                continue
            solo = FULL
            for c in clues:
                solo &= M.clue(c)
            nsolo = solo.bit_count()
            if tier != "solo" and nsolo < MIN_SOLO_SOLUTIONS[tier]:
                continue
            if tier == "balanced":
                # each shared fact must be needed
                needed = True
                for s in sus:
                    rest = {"hour": h - 1, "suspects": [x for x in sus if x != s]}
                    if (solo & M.partner(rest, schedule_rooms)).bit_count() == 1:
                        needed = False
                if not needed:
                    continue
            ok, sim = human_ok(clues, partner)
            assert ok and sim.solution() == P
            sc = score_result(clues, sim, tier, usage)
            if tier != "solo":
                sc += 0.15 * min(nsolo, 20)  # reward hours that truly need the partner
            if best is None or sc > best[0]:
                best = (sc, P, clues, pinfo, nsolo)
    return best


def arc_step_ok(h, rooms, state):
    """Check hour-h room assignment against the heist arc; update state copy."""
    occ = {R: [s for s in SUSPECTS if rooms[s] == R] for R in ROOM_ORDER}
    st = dict(state)
    if any(len(occ[R]) > pc.CAPACITY[R] for R in ROOM_ORDER):
        return None
    if h == 1:
        return st if len(occ["G"]) in (2, 3) else None
    if h == 2:
        if len(occ["G"]) != 1:
            return None
        st["holder"] = st["thief"] = occ["G"][0]
        return st
    room = rooms[st["holder"]]
    mates = [s for s in occ[room] if s != st["holder"]]
    if h == 3:
        return st if len(mates) == 2 else None
    if h == 4:
        if len(mates) != 1:
            return None
        st["holder"] = mates[0]
        return st
    if h == 5:
        return st if room == "E" and not mates else None
    if h == 6:
        if len(mates) != 1 or mates[0] == st["thief"]:
            return None
        st["holder"] = mates[0]
        return st


def random_room_schedule(M, rng):
    def feasible(rooms):
        m = FULL
        for si, s in enumerate(SUSPECTS):
            m &= M.inroom[si][rooms[s]]
            if not m:
                return False
        return True

    def rec(h, prev, state, acc):
        if h > 6:
            return acc
        if prev is None:
            choices = [dict(zip(SUSPECTS, combo)) for combo in product(ROOM_ORDER, repeat=6)]
        else:
            nbrs = [sorted(ADJ[prev[s]], key=ROOM_ORDER.index) for s in SUSPECTS]
            choices = [dict(zip(SUSPECTS, combo)) for combo in product(*nbrs)]
        rng.shuffle(choices)
        tried = 0
        for rooms in choices:
            st = arc_step_ok(h, rooms, state)
            if st is None or not feasible(rooms):
                continue
            res = rec(h + 1, rooms, st, acc + [rooms])
            if res:
                return res
            tried += 1
            if tried > 3:
                return None
        return None

    while True:
        res = rec(1, None, {}, [])
        if res:
            return res


def generate(seed, max_schedules, tries, keep):
    t0 = time.time()
    rng = random.Random(seed)
    print("building placement masks ...", flush=True)
    M = Masks()
    print(f"  done in {time.time() - t0:.1f}s", flush=True)
    found = []
    for attempt in range(1, max_schedules + 1):
        rooms = random_room_schedule(M, rng)
        usage = {}
        hours = {}
        total = 0.0
        ok = True
        for h in range(1, 7):
            res = solve_hour(M, h, rooms[h - 1], {i + 1: r for i, r in enumerate(rooms)},
                             rng, usage, tries)
            if res is None:
                print(f"schedule {attempt}: hour {h} failed ({time.time() - t0:.0f}s)", flush=True)
                ok = False
                break
            sc, P, clues, pinfo, nsolo = res
            total += sc
            for c in clues:
                usage[flavor(c)] = usage.get(flavor(c), 0) + 1
            hours[h] = (P, clues, pinfo, nsolo)
        if ok:
            print(f"schedule {attempt}: all hours clued, score {total:.2f}, "
                  f"{len(usage)} clue flavours ({time.time() - t0:.0f}s)", flush=True)
            found.append((total, attempt, hours))
            if len(found) >= keep:
                break
    if not found:
        sys.exit("no schedule met every target; raise --schedules")
    total, attempt, hours = max(found, key=lambda x: x[0])
    print(f"chose schedule {attempt} (score {total:.2f})")
    return seed, attempt, hours


def reclue(hour, seed, tries, repose=False):
    """Regenerate one hour's clues, keeping the schedule (and so the answer).

    With repose=True the hour's squares may change too, but every suspect stays
    in the same room, so movement, the Jewel arc and the answer are unchanged.
    """
    data, sched, rooms = load()
    M = Masks()
    rng = random.Random(seed)
    usage = {}
    for h, hd in data["hours"].items():
        if int(h) != hour:
            for c in hd["clues"]:
                usage[flavor(c)] = usage.get(flavor(c), 0) + 1
    res = solve_hour(M, hour, rooms[hour], rooms, rng, usage, tries,
                     fixed=None if repose else sched[hour])
    if res is None:
        sys.exit(f"could not re-clue hour {hour}; try another --seed or more --tries")
    _, P, clues, pinfo, _ = res
    assert rooms_dict(P) == rooms[hour]
    data["schedule"][str(hour)] = {s: list(p) for s, p in zip(SUSPECTS, P)}
    data["hours"][str(hour)]["clues"] = [
        {"id": f"H{hour}-{i}", **c, "text": clue_text(c)} for i, c in enumerate(clues, 1)]
    data["hours"][str(hour)]["partner_info"] = pinfo
    data["meta"].setdefault("reclued", [])
    data["meta"]["reclued"] = [r for r in data["meta"]["reclued"] if r["hour"] != hour]
    data["meta"]["reclued"].append({"hour": hour, "seed": seed, "tries": tries,
                                    "repose": repose})
    DATA.write_text(json.dumps(data, indent=2) + "\n")
    partner = partner_constraints(pinfo, rooms) if pinfo else []
    print(f"Hour {hour}: {len(clues)} clues, difficulty {difficulty(clues, partner):.1f}, "
          f"partner info {pinfo['suspects'] if pinfo else 'none'}")
    for c in data["hours"][str(hour)]["clues"]:
        print(f"  {c['id']}: {c['text']}")


def write_data(seed, attempt, hours):
    schedule = {str(h): {s: list(p) for s, p in zip(SUSPECTS, hours[h][0])} for h in hours}
    rooms = [rooms_dict(hours[h][0]) for h in range(1, 7)]
    events = jewel_timeline(rooms)
    data = {
        "meta": {"title": "Jewel Heist", "generator_seed": seed,
                 "schedule_attempt": attempt,
                 "note": ("Clue 'text' fields are free to edit. Structured fields carry the "
                          "meaning; change them only together with a re-run of verify.")},
        "cast": NAMES,
        "map": {
            "grid": pc.GRID,
            "rooms": {R: {"name": pc.ROOM_NAMES[R],
                          "cells": sorted(list(x) for x in ROOM_CELLS[R]),
                          "capacity": pc.CAPACITY[R]} for R in ROOM_ORDER},
            "doors": [{"rooms": [a, b], "cells": [list(x), list(y)]} for a, b, x, y in pc.DOORS],
            "adjacency": {R: sorted(ADJ[R], key=ROOM_ORDER.index) for R in ROOM_ORDER},
            "features": {f: sorted(list(x) for x in cells) for f, cells in FEATURE_CELLS.items()},
        },
        "schedule": schedule,
        "rooms_by_hour": {str(h): rooms[h - 1] for h in range(1, 7)},
        "jewel_timeline": events,
        "answer": {"final_holder": events[-1]["holder_after"],
                   "final_holder_name": NAMES[events[-1]["holder_after"]]},
        "hours": {},
    }
    for h in range(1, 7):
        P, clues, pinfo, nsolo = hours[h]
        out = []
        for i, c in enumerate(clues, 1):
            d = {"id": f"H{h}-{i}", **c, "text": clue_text(c)}
            out.append(d)
        data["hours"][str(h)] = {
            "detective": DETECTIVE[h], "tier": TIER[h],
            "partner_info": pinfo, "clues": out,
        }
    DATA.write_text(json.dumps(data, indent=2) + "\n")
    print(f"wrote {DATA}")


# ================================================================ verification

def brute_count(clues, unary_extra=(), cap=None):
    """Independent counter: backtracking + direct clue predicates.

    Returns (count, solutions[:5]).
    """
    dom = {s: set(CELLS) for s in SUSPECTS}
    for c in clues:
        if c["type"] in pc.UNARY:
            dom[c["suspect"]] &= set(unary_cells(c))
    for s, cells, _ in unary_extra:
        dom[s] &= set(cells)
    order = sorted(SUSPECTS, key=lambda s: len(dom[s]))
    rest = [c for c in clues if c["type"] not in pc.UNARY]
    count = 0
    sols = []
    pos = {}

    def rec(i, rows, cols):
        nonlocal count
        if cap and count >= cap:
            return
        if i == 6:
            P = tuple(pos[s] for s in SUSPECTS)
            if all(clue_holds(c, P) for c in rest):
                count += 1
                if len(sols) < 5:
                    sols.append(P)
            return
        s = order[i]
        for x in dom[s]:
            if x[0] in rows or x[1] in cols:
                continue
            pos[s] = x
            rec(i + 1, rows | {x[0]}, cols | {x[1]})
        pos.pop(s, None)

    rec(0, frozenset(), frozenset())
    return count, sols


class Report:
    def __init__(self):
        self.lines = []
        self.failures = 0

    def check(self, ok, msg):
        self.lines.append(("PASS " if ok else "FAIL ") + msg)
        if not ok:
            self.failures += 1
        return ok

    def note(self, msg):
        self.lines.append("     " + msg)

    def head(self, msg):
        self.lines.append("")
        self.lines.append(f"## {msg}")


def load():
    data = json.loads(DATA.read_text())
    sched = {int(h): tuple(tuple(data["schedule"][h][s]) for s in SUSPECTS)
             for h in data["schedule"]}
    rooms = {h: rooms_dict(sched[h]) for h in sched}
    return data, sched, rooms


def verify():
    data, sched, rooms = load()
    rep = Report()

    rep.head("0. Data consistency with locked map")
    rep.check(data["map"]["grid"] == pc.GRID, "grid matches puzzle_core")
    rep.check(len(pc.DOORS) == 9 and all(ROOM_OF[x] == a and ROOM_OF[y] == b and
                                          abs(x[0] - y[0]) + abs(x[1] - y[1]) == 1
                                          for a, b, x, y in pc.DOORS),
              "9 doors, each joins two orthogonally adjacent squares of the stated rooms")
    rep.check(pc.CAPACITY == {"E": 1, "S": 3, "L": 3, "M": 2, "B": 2, "G": 3},
              f"room capacities {pc.CAPACITY} match spec table")

    rep.head("0b. Difficulty calibration")
    rep.check(HumanSim(pc.CALIBRATION_CLUES).run(), "calibration puzzle (original Hour 1) solvable")
    rep.note(f"original Hour 1 raw effort {pc.DIFFICULTY_ANCHOR:.2f} = {pc.CALIBRATION_RATING:g}/10 "
             f"(designer playtest rating)")

    rep.head("1. Schedule validity & heist arc")
    for h in range(1, 7):
        rep.check(pc.is_rook(sched[h]), f"Hour {h}: valid 6x6 rook placement")
    for h in range(1, 6):
        bad = [s for s in SUSPECTS if rooms[h + 1][s] not in ADJ[rooms[h][s]]]
        rep.check(not bad, f"Hour {h}->{h + 1}: every suspect moves through a door to a new room"
                  + (f" (violations: {bad})" if bad else ""))
    events = jewel_timeline([rooms[h] for h in range(1, 7)])
    strict = check_arc(events, require_prefs=False)
    prefs = check_arc(events, require_prefs=True)
    rep.check(not strict, "all mandatory arc beats hold" + (f": {strict}" if strict else ""))
    rep.check(not prefs, "all preferred arc options hold (H1 G=2-3, H5 alone in Egyptian, "
              "H6 recipient != thief)" + (f": {prefs}" if prefs else ""))
    for ev in events:
        rep.note(f"Hour {ev['hour']}: {ev['event']}, holder after = {ev['holder_after']}")
    rep.check(data["jewel_timeline"] == json.loads(json.dumps(events)),
              "jewel_timeline in JSON matches recomputation")
    rep.check(data["answer"]["final_holder"] == events[-1]["holder_after"], "answer field matches")

    hours = data["hours"]
    for h in range(1, 7):
        hd = hours[str(h)]
        clues = hd["clues"]
        tier = hd["tier"]
        P = sched[h]
        rep.head(f"Hour {h} — Detective {hd['detective']} — tier {tier} — {len(clues)} clues")
        for c in clues:
            rep.check(clue_holds(c, P), f"{c['id']} true in schedule: {c['text']}")
        pinfo = hd["partner_info"]
        partner = partner_constraints(pinfo, rooms) if pinfo else []

        nsolo, _ = brute_count(clues)
        if tier == "solo":
            rep.check(pinfo is None, "no partner info used")
            rep.check(nsolo == 1, f"2. solo uniqueness: {nsolo} solution(s)")
        else:
            need = MIN_SOLO_SOLUTIONS[tier]
            rep.check(nsolo >= need, f"3. co-op necessity: {nsolo} solutions without partner info "
                      f"(need >= {need})")
            n, sols = brute_count(clues, partner)
            rep.check(n == 1 and sols[0] == P,
                      f"4. co-op sufficiency with shared facts "
                      f"({', '.join(NAMES[s] for s in pinfo['suspects'])} @ Hour {pinfo['hour']}): "
                      f"{n} solution(s), matches schedule")
            if tier == "balanced":
                rep.check(len(pinfo["suspects"]) in (1, 2), "balanced tier shares 1-2 room facts")
                for s in pinfo["suspects"]:
                    rest = {"hour": pinfo["hour"], "suspects": [x for x in pinfo["suspects"] if x != s]}
                    n2, _ = brute_count(clues, partner_constraints(rest, rooms))
                    rep.check(n2 > 1, f"   fact about {NAMES[s]} is necessary ({n2} solutions without it)")
                full = {"hour": h - 1, "suspects": list(SUSPECTS)}
                n3, s3 = brute_count(clues, partner_constraints(full, rooms))
                rep.check(n3 == 1 and s3[0] == P,
                          f"4. co-op sufficiency with ALL Hour {h - 1} rooms: {n3} solution(s)")
                ok3, _ = human_ok(clues, partner_constraints(full, rooms))
                rep.check(ok3, "5. human-deducible with all Hour {} rooms too".format(h - 1))
        lo, hi = CLUE_TARGET[tier]
        rep.check(lo <= len(clues) <= hi, f"clue count {len(clues)} within target {lo}-{hi}")

        ok, sim = human_ok(clues, partner)
        rep.check(ok and sim.solution() == P,
                  f"5. human-deducible without guessing: {len(sim.steps)} steps, rules used "
                  f"{sorted(sim.used_rules())}")
        lo_d, hi_d = DIFF_TARGET[tier]
        dval = sim.difficulty() if ok else None
        rep.check(dval is not None and lo_d <= dval < hi_d,
                  f"difficulty {dval:.1f}/10 within band [{lo_d:g}, {hi_d:g})" if dval is not None
                  else "difficulty: not solvable")
        adv = sum(st["rule"] == "subset" for st in sim.steps)
        if adv:
            rep.note(f"uses {adv} advanced subset step(s)")
        basic = HumanSim(clues, partner, max_subset=1)
        rep.note("solvable with basic rules only (no subsets): "
                 + ("yes" if basic.run() else "no"))

        for c in clues:
            trial = [x for x in clues if x is not c]
            n, _ = brute_count(trial, partner, cap=2)
            hok, tsim = human_ok(trial, partner)
            reason = []
            if n > 1:
                reason.append("uniqueness")
            if not hok:
                reason.append("human deducibility")
            elif tsim.difficulty() >= hi_d:
                reason.append(f"difficulty band (rises to {tsim.difficulty():.1f})")
            rep.check(bool(reason), f"6. {c['id']} non-redundant (removing it breaks "
                      f"{' + '.join(reason) or 'nothing'})")

    rep.lines.insert(0, f"# Verification report — {rep.failures} failure(s)")
    out = ROOT / "verification_report.md"
    out.write_text("\n".join(rep.lines) + "\n")
    print("\n".join(rep.lines))
    print(f"\nwrote {out}")
    return rep.failures


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("generate")
    g.add_argument("--seed", type=int, default=1225)
    g.add_argument("--schedules", type=int, default=60)
    g.add_argument("--tries", type=int, default=12, help="placements tried per hour")
    g.add_argument("--keep", type=int, default=10, help="complete schedules to compare")
    r = sub.add_parser("reclue", help="regenerate one hour's clues, keep the schedule")
    r.add_argument("--hour", type=int, nargs="+", required=True)
    r.add_argument("--seed", type=int, default=1)
    r.add_argument("--tries", type=int, default=40)
    r.add_argument("--repose", action="store_true",
                   help="also re-pick squares (same rooms, so the story is unchanged)")
    sub.add_parser("verify")
    a = ap.parse_args()
    if a.cmd == "generate":
        seed, attempt, hours = generate(a.seed, a.schedules, a.tries, a.keep)
        write_data(seed, attempt, hours)
    elif a.cmd == "reclue":
        for h in a.hour:
            reclue(h, a.seed, a.tries, a.repose)
        print(f"wrote {DATA}")
    else:
        sys.exit(1 if verify() else 0)


if __name__ == "__main__":
    main()
