"""Shared model for the Jewel Heist puzzle.

Map geometry, clue semantics (predicate + text), Jewel tracking, and the
rule-based human-logic simulator. Standard library only.

Coordinates are (row, col) on the 6x6 playable interior, rows 1..6 north to
south, cols 1..6 west to east.
"""
from itertools import combinations

SUSPECTS = "ABCDEF"
NAMES = {"A": "Arthur", "B": "Beatrice", "C": "Charles",
         "D": "David", "E": "Edgar", "F": "Fiona"}

ROOM_NAMES = {
    "E": "The Egyptian Gallery",
    "S": "The Solarium",
    "L": "The Landscape Gallery",
    "M": "The Marble Foyer",
    "B": "The Bronze Room",
    "G": "The Grand Hall",
}
ROOM_ORDER = "ESLMBG"

GRID = [
    "SSMMMG",
    "ESSMGG",
    "ESSGGG",
    "ELLGGG",
    "ELLBGG",
    "LLBBBG",
]
CELLS = [(r, c) for r in range(1, 7) for c in range(1, 7)]
ROOM_OF = {(r, c): GRID[r - 1][c - 1] for r, c in CELLS}
ROOM_CELLS = {R: frozenset(x for x in CELLS if ROOM_OF[x] == R) for R in ROOM_ORDER}

DOORS = [
    ("E", "S", (2, 1), (1, 1)),
    ("E", "L", (5, 1), (6, 1)),
    ("S", "L", (3, 2), (4, 2)),
    ("S", "M", (1, 2), (1, 3)),
    ("L", "B", (6, 2), (6, 3)),
    ("M", "G", (2, 4), (3, 4)),
    ("B", "G", (5, 4), (4, 4)),
    ("S", "G", (3, 3), (3, 4)),
    ("L", "G", (4, 3), (4, 4)),
]
ADJ = {R: set() for R in ROOM_ORDER}
for _a, _b, _ca, _cb in DOORS:
    ADJ[_a].add(_b)
    ADJ[_b].add(_a)

FEATURE_CELLS = {
    "bench": frozenset({(2, 3), (5, 3), (3, 6), (4, 6)}),
    "window": frozenset({(1, 1), (1, 2), (2, 6), (5, 6), (6, 1), (6, 2)}),
    "painting": frozenset({(2, 2), (5, 2), (1, 6), (2, 5), (5, 5), (6, 6)}),
    "statue": frozenset({(1, 3), (1, 4), (6, 3), (6, 4)}),
    "column": frozenset({(2, 1), (5, 1), (1, 6), (6, 6)}),
    "sarcophagus": frozenset({(3, 1), (4, 1)}),
    "jewel": frozenset({(3, 6), (4, 6)}),
    "door": frozenset(x for d in DOORS for x in d[2:]),
}
FEATURE_CELLS["nothing"] = frozenset(
    set(CELLS).difference(*FEATURE_CELLS.values()))

FEATURE_LABEL = {
    "bench": "bench", "window": "window", "painting": "painting",
    "statue": "statue", "column": "column", "sarcophagus": "sarcophagus",
    "jewel": "Jewel", "door": "door",
}

# Max simultaneous occupants of each room under the 1-per-row/col rule.
def _capacity(cells):
    best = 0
    cells = sorted(cells)
    def rec(i, rows, cols, n):
        nonlocal best
        best = max(best, n)
        for j in range(i, len(cells)):
            r, c = cells[j]
            if r not in rows and c not in cols:
                rec(j + 1, rows | {r}, cols | {c}, n + 1)
    rec(0, frozenset(), frozenset(), 0)
    return best

CAPACITY = {R: _capacity(ROOM_CELLS[R]) for R in ROOM_ORDER}


def and_list(items):
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " or " + items[-1]


def names_and(items):
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def cell_name(cell):
    r, c = cell
    feats = [FEATURE_LABEL[f] for f in FEATURE_LABEL if cell in FEATURE_CELLS[f]]
    room = ROOM_NAMES[ROOM_OF[cell]].replace("The ", "")
    extra = ", ".join([room] + feats)
    return f"R{r}C{c} ({extra})"


def short(cell):
    return f"R{cell[0]}C{cell[1]}"


def is_rook(placement):
    rows = {p[0] for p in placement}
    cols = {p[1] for p in placement}
    return len(rows) == 6 and len(cols) == 6


def rooms_of(placement):
    return tuple(ROOM_OF[p] for p in placement)


def occupancy(placement):
    occ = {R: [] for R in ROOM_ORDER}
    for s, p in zip(SUSPECTS, placement):
        occ[ROOM_OF[p]].append(s)
    return occ


# ---------------------------------------------------------------- clues
#
# A clue is a plain dict. Structured fields carry the meaning; "text" is the
# editable prose. Types:
#   in_room        suspect, room
#   not_in_room    suspect, room
#   on_feature     suspect, feature        (feature key from FEATURE_CELLS)
#   alone          suspect                 (only person in their room)
#   same_room      suspect, other
#   diagonal       suspect, other          (squares touch corner to corner)
#   north_of       suspect, other          (suspect's row is nearer the north wall)
#   west_of        suspect, other          (suspect's column is nearer the west wall)
#   room_count     room, count
#   feature_count  feature, count

UNARY = {"in_room", "not_in_room", "on_feature"}
RELATION = {"same_room", "diagonal", "north_of", "west_of"}
COUNT = {"room_count", "feature_count"}


def unary_cells(clue):
    t = clue["type"]
    if t == "in_room":
        return ROOM_CELLS[clue["room"]]
    if t == "not_in_room":
        return frozenset(CELLS) - ROOM_CELLS[clue["room"]]
    if t == "on_feature":
        return FEATURE_CELLS[clue["feature"]]
    raise ValueError(t)


def count_cells(clue):
    if clue["type"] == "room_count":
        return ROOM_CELLS[clue["room"]]
    return FEATURE_CELLS[clue["feature"]]


def rel_ok(clue, a, b):
    t = clue["type"]
    if t == "same_room":
        return ROOM_OF[a] == ROOM_OF[b]
    if t == "diagonal":
        return abs(a[0] - b[0]) == 1 and abs(a[1] - b[1]) == 1
    if t == "north_of":
        return a[0] < b[0]
    if t == "west_of":
        return a[1] < b[1]
    raise ValueError(t)


def clue_holds(clue, placement):
    pos = dict(zip(SUSPECTS, placement))
    t = clue["type"]
    if t in UNARY:
        return pos[clue["suspect"]] in unary_cells(clue)
    if t in RELATION:
        return rel_ok(clue, pos[clue["suspect"]], pos[clue["other"]])
    if t in COUNT:
        cells = count_cells(clue)
        return sum(p in cells for p in placement) == clue["count"]
    if t == "alone":
        room = ROOM_OF[pos[clue["suspect"]]]
        return sum(ROOM_OF[p] == room for p in placement) == 1
    raise ValueError(t)


FEATURE_PHRASE = {
    "bench": "was sitting on a bench",
    "window": "was standing by a window",
    "painting": "was standing in front of a painting",
    "statue": "was standing in front of a statue",
    "column": "was standing beside a stone column",
    "sarcophagus": "was standing in front of the sarcophagus",
    "jewel": "was standing right in front of the Jewel",
    "door": "was standing in front of a door",
    "nothing": "was standing well away from every feature and door",
}
FEATURE_COUNT_PHRASE = {
    "bench": ("sitting on a bench", "sitting on benches"),
    "window": ("standing by a window", "standing by windows"),
    "painting": ("standing in front of a painting", "standing in front of paintings"),
    "door": ("standing in front of a door", "standing in front of doors"),
}
NUMBER = {0: "no one", 1: "exactly one person", 2: "exactly two people",
          3: "exactly three people", 4: "exactly four people"}


def clue_text(clue):
    t = clue["type"]
    n = NAMES.get(clue.get("suspect"), "")
    o = NAMES.get(clue.get("other"), "")
    if t == "in_room":
        return f"{n} was in {ROOM_NAMES[clue['room']]}."
    if t == "not_in_room":
        return f"{n} was not in {ROOM_NAMES[clue['room']]}."
    if t == "on_feature":
        return f"{n} {FEATURE_PHRASE[clue['feature']]}."
    if t == "alone":
        return f"{n} had their room entirely to themselves."
    if t == "same_room":
        return f"{n} and {o} were in the same room."
    if t == "diagonal":
        return f"{n} was standing diagonally next to {o} (corner to corner)."
    if t == "north_of":
        return f"{n} was standing further north than {o}."
    if t == "west_of":
        return f"{n} was standing further west than {o}."
    if t == "room_count":
        k = clue["count"]
        room = ROOM_NAMES[clue["room"]]
        if k == 0:
            return f"The motion sensor in {room} recorded no one at all."
        return f"The motion sensor in {room} recorded {NUMBER[k]}."
    if t == "feature_count":
        k = clue["count"]
        one, many = FEATURE_COUNT_PHRASE[clue["feature"]]
        if k == 0:
            return f"No one was {one}."
        if k == 1:
            return f"Exactly one person was {one}."
        return f"{NUMBER[k][0].upper()}{NUMBER[k][1:]} were {many}."
    raise ValueError(t)


def ctext(clue):
    return clue.get("text") or clue_text(clue)


def clue_key(clue):
    return tuple((k, clue[k]) for k in sorted(clue) if k not in ("text", "id"))


def clue_suspects(clue):
    return [clue[k] for k in ("suspect", "other") if k in clue]


# ------------------------------------------------------------- partner info

def partner_constraints(partner_info, schedule_rooms):
    """Turn partner info into unary constraints [(suspect, cells, why)].

    partner_info: {"hour": h, "suspects": [...]} ; schedule_rooms[h][s] = room.
    A suspect in room R at hour h is in a door-adjacent room at hour h+1.
    """
    out = []
    if not partner_info:
        return out
    h = partner_info["hour"]
    for s in partner_info["suspects"]:
        prev = schedule_rooms[h][s]
        nxt = sorted(ADJ[prev], key=ROOM_ORDER.index)
        cells = frozenset().union(*(ROOM_CELLS[R] for R in nxt))
        why = (f"In Hour {h} {NAMES[s]} was in {ROOM_NAMES[prev]}, so now "
               f"{NAMES[s]} must have walked through a door into "
               + and_list(ROOM_NAMES[R] for R in nxt) + ".")
        out.append((s, cells, why))
    return out


# ------------------------------------------------------------ jewel arc

def jewel_timeline(rooms_by_hour):
    """rooms_by_hour: list of 6 dicts suspect->room. Returns per-hour events."""
    holder = None
    events = []
    for h, rooms in enumerate(rooms_by_hour, start=1):
        occ = {R: [s for s in SUSPECTS if rooms[s] == R] for R in ROOM_ORDER}
        ev = {"hour": h, "grand_hall": occ["G"], "holder_before": holder}
        if holder is None:
            if len(occ["G"]) == 1:
                holder = occ["G"][0]
                ev["event"] = "theft"
            else:
                ev["event"] = "no_theft"
        else:
            room = rooms[holder]
            mates = [s for s in occ[room] if s != holder]
            ev["holder_room"] = room
            ev["holder_room_occupancy"] = len(occ[room])
            if len(mates) == 1:
                holder = mates[0]
                ev["event"] = "transfer"
            else:
                ev["event"] = "no_transfer"
        ev["holder_after"] = holder
        events.append(ev)
    return events


def check_arc(events, require_prefs=True):
    """Return list of failed arc beats (empty = all beats hold)."""
    fails = []
    e = events
    g1 = len(e[0]["grand_hall"])
    if e[0]["event"] != "no_theft":
        fails.append("H1: theft occurred")
    if require_prefs and g1 not in (2, 3):
        fails.append(f"H1: Grand Hall has {g1}, preferred 2-3")
    if e[1]["event"] != "theft":
        fails.append("H2: no theft")
    if e[2].get("holder_room_occupancy") != 3:
        fails.append("H3: holder not in 3-person room")
    if e[3].get("holder_room_occupancy") != 2:
        fails.append("H4: no handoff")
    occ5 = e[4].get("holder_room_occupancy")
    if occ5 not in (1, 3):
        fails.append("H5: holder room occupancy not 1 or 3")
    if require_prefs and not (occ5 == 1 and e[4].get("holder_room") == "E"):
        fails.append("H5: holder not alone in Egyptian Gallery (preferred)")
    if e[5].get("holder_room_occupancy") != 2:
        fails.append("H6: no final handoff")
    thief = e[1]["holder_after"]
    if require_prefs and e[5]["holder_after"] == thief:
        fails.append("H6: final holder is the original thief (preferred distinct)")
    return fails


# ------------------------------------------------------ human simulator
#
# Domain-elimination solver that never guesses. At every point it lists all
# deductions currently available and takes the CHEAPEST one, where cost models
# how much a person must hold in their head to see it (U = suspects not yet
# placed):
#
#   placement cross-out   a placed suspect blocks their row and column    0
#   line claim            a suspect's options all lie in one row/column   1
#   alone in room         "X had the room to themselves"                  1
#   counting (quota)      a room/feature total is already met            0.5 + 0.25/excluded suspect
#   counting (forced)     only k suspects can reach a k-total            1 + 0.5 per other unplaced suspect checked
#   hidden single         a row/column only one suspect can reach        0.5 + 0.5 per other unplaced suspect checked
#   relation              same room / diagonal / north-of / west-of      1 + 0.08 per candidate square considered
#   subset (advanced)     k suspects locked to k rows/cols, or reverse   4 + k
#
# An hour's raw difficulty is the sum of step costs plus the single hardest
# step. DIFFICULTY_ANCHOR maps that onto 1-10 so the original Hour 1 (which the
# designer rated 8/10 in playtest) scores 8.

RULE_LABEL = {
    "given": "Clue", "partner": "Partner info", "line": "Row/column claim",
    "hidden": "Hidden single", "count": "Counting", "alone": "Alone in room",
    "relation": "Relation", "subset": "Subset (advanced)",
}

# The original Hour 1 clue set, playtested by the designer on 2026-12-09 and
# rated 8/10. Kept verbatim as the fixed calibration point for the scale.
CALIBRATION_CLUES = [
    {"type": "room_count", "room": "M", "count": 2},
    {"type": "on_feature", "suspect": "B", "feature": "statue"},
    {"type": "on_feature", "suspect": "D", "feature": "bench"},
    {"type": "on_feature", "suspect": "E", "feature": "window"},
    {"type": "diagonal", "suspect": "C", "other": "F"},
    {"type": "on_feature", "suspect": "A", "feature": "painting"},
    {"type": "in_room", "suspect": "C", "room": "M"},
]
CALIBRATION_RATING = 8.0
DIFFICULTY_ANCHOR = None  # computed after HumanSim is defined


def difficulty_from_raw(raw):
    return min(10.0, 1.0 + (CALIBRATION_RATING - 1.0) * raw / DIFFICULTY_ANCHOR)


class Contradiction(Exception):
    pass


def _fmt_cells(cells):
    return ", ".join(short(c) for c in sorted(cells))


def _rooms_phrase(cells):
    rooms = sorted({ROOM_OF[c] for c in cells}, key=ROOM_ORDER.index)
    return " / ".join(ROOM_NAMES[R].replace("The ", "") for R in rooms)


class HumanSim:
    def __init__(self, clues, partner=(), max_subset=3):
        self.clues = list(clues)
        self.partner = list(partner)
        self.max_subset = max_subset
        self.dom = {s: set(CELLS) for s in SUSPECTS}
        self.steps = []
        self.placed = set()

    # -- bookkeeping
    def _restrict(self, removals):
        done = {}
        for s, cells in removals.items():
            gone = self.dom[s] & cells
            if gone:
                self.dom[s] -= gone
                done[s] = gone
                if not self.dom[s]:
                    raise Contradiction(s)
        return done

    def _log(self, rule, why, done, ref=None, cost=0.0):
        newly = []
        for s in SUSPECTS:
            if len(self.dom[s]) == 1 and s not in self.placed:
                self.placed.add(s)
                newly.append((s, next(iter(self.dom[s]))))
        effects = []
        for s in SUSPECTS:
            if s in done:
                rem = self.dom[s]
                if len(rem) <= 4:
                    effects.append(f"{NAMES[s]} → {_fmt_cells(rem)}")
                else:
                    effects.append(f"{NAMES[s]} → {len(rem)} squares left "
                                   f"({_rooms_phrase(rem)})")
        self.steps.append({
            "rule": rule, "ref": ref, "why": why, "effects": effects,
            "removed": sum(len(v) for v in done.values()),
            "placed": [(s, list(c)) for s, c in newly], "cost": round(cost, 3),
        })

    def _unplaced(self):
        return [s for s in SUSPECTS if len(self.dom[s]) > 1]

    def _effective(self, rem):
        return any(self.dom[s] & cells for s, cells in rem.items())

    # -- candidate finders: each yields (cost, rule, why_fn, removals, ref)
    def _line(self):
        for s in SUSPECTS:
            d = self.dom[s]
            rows = {c[0] for c in d}
            cols = {c[1] for c in d}
            rem = {}
            parts = []
            if len(rows) == 1:
                r = next(iter(rows))
                for t in SUSPECTS:
                    if t != s:
                        rem.setdefault(t, set()).update(x for x in self.dom[t] if x[0] == r)
                parts.append(f"row {r}")
            if len(cols) == 1:
                c = next(iter(cols))
                for t in SUSPECTS:
                    if t != s:
                        rem.setdefault(t, set()).update(x for x in self.dom[t] if x[1] == c)
                parts.append(f"column {c}")
            if rem and self._effective(rem):
                if len(d) == 1:
                    cell = next(iter(d))
                    why = (lambda s=s, cell=cell, parts=parts:
                           f"{NAMES[s]} is at {cell_name(cell)}; no one else can use "
                           f"{' or '.join(parts)}.")
                    yield (0.0, "line", why, rem, None)
                else:
                    dd = set(d)
                    why = (lambda s=s, dd=dd, parts=parts:
                           f"All of {NAMES[s]}'s remaining squares ({_fmt_cells(dd)}) lie in "
                           f"{' and '.join(parts)}, so no one else can be there.")
                    yield (1.0, "line", why, rem, None)

    def _hidden(self):
        unplaced = len(self._unplaced())
        for kind, idx in (("row", 0), ("column", 1)):
            for v in range(1, 7):
                who = [s for s in SUSPECTS if any(x[idx] == v for x in self.dom[s])]
                if not who:
                    raise Contradiction(f"{kind} {v} empty")
                if len(who) == 1:
                    s = who[0]
                    rem = {s: {x for x in self.dom[s] if x[idx] != v}}
                    if self._effective(rem):
                        others = max(0, unplaced - (1 if len(self.dom[s]) > 1 else 0))
                        why = (lambda s=s, kind=kind, v=v:
                               f"Only {NAMES[s]} can still reach {kind} {v}, and every {kind} "
                               f"needs exactly one person, so {NAMES[s]} must be in {kind} {v}.")
                        yield (0.5 + 0.5 * others, "hidden", why, rem, None)

    def _counting(self):
        unplaced = set(self._unplaced())
        for i, cl in enumerate(self.clues):
            t = cl["type"]
            if t in COUNT:
                cells = count_cells(cl)
                k = cl["count"]
                must = [s for s in SUSPECTS if self.dom[s] <= cells]
                may = [s for s in SUSPECTS if self.dom[s] & cells]
                if len(must) > k or len(may) < k:
                    raise Contradiction("count")
                if len(must) == k:
                    out = [s for s in may if s not in must]
                    rem = {s: set(cells) for s in out}
                    if self._effective(rem):
                        why = (lambda cl=cl, must=list(must):
                               f"{ctext(cl)} That total is already reached by "
                               f"{names_and(NAMES[s] for s in must)}, so everyone else is kept out."
                               if must else f"{ctext(cl)} So nobody can stand there.")
                        yield (0.5 + 0.25 * len(out), "count", why, rem, i)
                if len(may) == k:
                    rem = {s: self.dom[s] - cells for s in may}
                    if self._effective(rem):
                        checked = len(unplaced - set(may))
                        why = (lambda cl=cl, may=list(may):
                               f"{ctext(cl)} Only {names_and(NAMES[s] for s in may)} can still be "
                               f"there, so " + (f"{NAMES[may[0]]} must be." if len(may) == 1 else
                                               "both must be." if len(may) == 2 else
                                               "all of them must be."))
                        yield (1.0 + 0.5 * checked, "count", why, rem, i)
            elif t == "alone":
                s = cl["suspect"]
                for R in ROOM_ORDER:
                    cells = ROOM_CELLS[R]
                    if self.dom[s] <= cells:
                        rem = {u: set(cells) for u in SUSPECTS if u != s}
                        if self._effective(rem):
                            why = (lambda cl=cl, s=s, R=R:
                                   f"{ctext(cl)} {NAMES[s]} is in {ROOM_NAMES[R]}, so nobody else is.")
                            yield (1.0, "alone", why, rem, i)
                    blockers = [u for u in SUSPECTS if u != s and self.dom[u] <= cells]
                    if blockers:
                        rem = {s: set(cells)}
                        if self._effective(rem):
                            why = (lambda cl=cl, s=s, R=R, b=blockers[0]:
                                   f"{ctext(cl)} {NAMES[b]} is already in {ROOM_NAMES[R]}, "
                                   f"so {NAMES[s]} can't be.")
                            yield (1.0, "alone", why, rem, i)

    def _relation(self):
        for i, cl in enumerate(self.clues):
            if cl["type"] not in RELATION:
                continue
            x, y = cl["suspect"], cl["other"]
            for p, q, fwd in ((x, y, True), (y, x, False)):
                bad = set()
                for a in self.dom[p]:
                    ok = False
                    for b in self.dom[q]:
                        if a[0] == b[0] or a[1] == b[1]:
                            continue
                        if (rel_ok(cl, a, b) if fwd else rel_ok(cl, b, a)):
                            ok = True
                            break
                    if not ok:
                        bad.add(a)
                if bad:
                    cost = 1.0 + 0.08 * (len(self.dom[p]) + len(self.dom[q]))
                    why = (lambda cl=cl, p=p, q=q, bad=bad:
                           f"{ctext(cl)} Given where {NAMES[q]} can still be, that rules out "
                           + (_fmt_cells(bad) if len(bad) <= 6
                              else f"{len(bad)} of their remaining squares")
                           + f" for {NAMES[p]}.")
                    yield (cost, "relation", why, {p: bad}, i)

    def _subset(self):
        for k in range(2, self.max_subset + 1):
            for kind, idx in (("rows", 0), ("columns", 1)):
                lines = {s: {x[idx] for x in self.dom[s]} for s in SUSPECTS}
                for group in combinations(SUSPECTS, k):
                    u = set().union(*(lines[s] for s in group))
                    if len(u) == k:
                        rem = {t: {x for x in self.dom[t] if x[idx] in u}
                               for t in SUSPECTS if t not in group}
                        if self._effective(rem):
                            why = (lambda group=group, u=sorted(u), kind=kind:
                                   f"{names_and(NAMES[s] for s in group)} are confined to {kind} "
                                   f"{u} between them, so those {kind} are full; nobody else can use them.")
                            yield (4.0 + k, "subset", why, rem, None)
                for ls in combinations(range(1, 7), k):
                    who = [s for s in SUSPECTS if lines[s] & set(ls)]
                    if len(who) == k:
                        rem = {s: {x for x in self.dom[s] if x[idx] not in ls} for s in who}
                        if self._effective(rem):
                            why = (lambda who=who, ls=list(ls), kind=kind:
                                   f"Only {names_and(NAMES[s] for s in who)} can reach {kind} {ls}, "
                                   f"so they must fill those {kind} and can't be anywhere else.")
                            yield (4.0 + k, "subset", why, rem, None)

    def _best(self):
        best = None
        for finder in (self._line, self._counting, self._hidden, self._relation):
            for cand in finder():
                if best is None or cand[0] < best[0]:
                    best = cand
                    if best[0] == 0.0:
                        return best
        if best is None and self.max_subset >= 2:
            for cand in self._subset():
                if best is None or cand[0] < best[0]:
                    best = cand
        return best

    def run(self):
        try:
            for s, cells, why in self.partner:
                done = self._restrict({s: set(CELLS) - set(cells)})
                self._log("partner", why, done)
            for i, cl in enumerate(self.clues):
                if cl["type"] in UNARY:
                    s = cl["suspect"]
                    done = self._restrict({s: set(CELLS) - set(unary_cells(cl))})
                    self._log("given", ctext(cl), done, ref=i)
            while not all(len(d) == 1 for d in self.dom.values()):
                best = self._best()
                if best is None:
                    return False
                cost, rule, why, rem, ref = best
                done = self._restrict(rem)
                self._log(rule, why(), done, ref=ref, cost=cost)
            return is_rook(self.solution())
        except Contradiction:
            return False

    def solution(self):
        return tuple(next(iter(self.dom[s])) for s in SUSPECTS)

    def used_rules(self):
        return {st["rule"] for st in self.steps}

    def raw_difficulty(self):
        costs = [st["cost"] for st in self.steps]
        return sum(costs) + max(costs, default=0.0)

    def difficulty(self):
        return difficulty_from_raw(self.raw_difficulty())


def _anchor():
    sim = HumanSim(CALIBRATION_CLUES)
    assert sim.run(), "calibration puzzle must be solvable"
    return sim.raw_difficulty()


DIFFICULTY_ANCHOR = _anchor()
