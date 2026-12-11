# Verification report — 0 failure(s)

## 0. Data consistency with locked map
PASS grid matches puzzle_core
PASS 9 doors, each joins two orthogonally adjacent squares of the stated rooms
PASS room capacities {'E': 1, 'S': 3, 'L': 3, 'M': 2, 'B': 2, 'G': 3} match spec table

## 0b. Difficulty calibration
PASS calibration puzzle (original Hour 1) solvable
     original Hour 1 raw effort 17.88 = 8/10 (designer playtest rating)

## 1. Schedule validity & heist arc
PASS Hour 1: valid 6x6 rook placement
PASS Hour 2: valid 6x6 rook placement
PASS Hour 3: valid 6x6 rook placement
PASS Hour 4: valid 6x6 rook placement
PASS Hour 5: valid 6x6 rook placement
PASS Hour 6: valid 6x6 rook placement
PASS Hour 1->2: every suspect moves through a door to a new room
PASS Hour 2->3: every suspect moves through a door to a new room
PASS Hour 3->4: every suspect moves through a door to a new room
PASS Hour 4->5: every suspect moves through a door to a new room
PASS Hour 5->6: every suspect moves through a door to a new room
PASS all mandatory arc beats hold
PASS all preferred arc options hold (H1 G=2-3, H5 alone in Egyptian, H6 recipient != thief)
     Hour 1: no_theft, holder after = None
     Hour 2: theft, holder after = B
     Hour 3: no_transfer, holder after = B
     Hour 4: transfer, holder after = D
     Hour 5: no_transfer, holder after = D
     Hour 6: transfer, holder after = C
PASS jewel_timeline in JSON matches recomputation
PASS answer field matches

## Hour 1 — Detective A — tier solo — 8 clues
PASS H1-1 true in schedule: Arthur was standing in front of a painting.
PASS H1-2 true in schedule: The motion sensor in The Marble Foyer recorded exactly two people.
PASS H1-3 true in schedule: Edgar was standing by a window.
PASS H1-4 true in schedule: Beatrice was standing in front of a statue.
PASS H1-5 true in schedule: David was sitting on a bench.
PASS H1-6 true in schedule: Fiona was in The Grand Hall.
PASS H1-7 true in schedule: Charles was standing diagonally next to Fiona (corner to corner).
PASS H1-8 true in schedule: Arthur was in The Landscape Gallery.
PASS no partner info used
PASS 2. solo uniqueness: 1 solution(s)
PASS clue count 8 within target 5-12
PASS 5. human-deducible without guessing: 14 steps, rules used ['count', 'given', 'line', 'relation']
PASS difficulty 4.2/10 within band [3, 5)
     solvable with basic rules only (no subsets): yes
PASS 6. H1-1 non-redundant (removing it breaks difficulty band (rises to 5.4))
PASS 6. H1-2 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H1-3 non-redundant (removing it breaks difficulty band (rises to 7.2))
PASS 6. H1-4 non-redundant (removing it breaks difficulty band (rises to 6.3))
PASS 6. H1-5 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H1-6 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H1-7 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H1-8 non-redundant (removing it breaks difficulty band (rises to 5.4))

## Hour 2 — Detective B — tier solo — 8 clues
PASS H2-1 true in schedule: Fiona was standing in front of a statue.
PASS H2-2 true in schedule: Edgar was standing in front of the sarcophagus.
PASS H2-3 true in schedule: Charles was standing in front of a door.
PASS H2-4 true in schedule: Exactly one person was standing in front of a door.
PASS H2-5 true in schedule: Arthur was in The Bronze Room.
PASS H2-6 true in schedule: David was sitting on a bench.
PASS H2-7 true in schedule: The motion sensor in The Landscape Gallery recorded exactly one person.
PASS H2-8 true in schedule: Charles was in The Solarium.
PASS no partner info used
PASS 2. solo uniqueness: 1 solution(s)
PASS clue count 8 within target 5-12
PASS 5. human-deducible without guessing: 17 steps, rules used ['count', 'given', 'line']
PASS difficulty 4.2/10 within band [3, 5)
     solvable with basic rules only (no subsets): yes
PASS 6. H2-1 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H2-2 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H2-3 non-redundant (removing it breaks human deducibility)
PASS 6. H2-4 non-redundant (removing it breaks human deducibility)
PASS 6. H2-5 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H2-6 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H2-7 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H2-8 non-redundant (removing it breaks uniqueness + human deducibility)

## Hour 3 — Detective A — tier balanced — 7 clues
PASS H3-1 true in schedule: The motion sensor in The Solarium recorded exactly three people.
PASS H3-2 true in schedule: The motion sensor in The Grand Hall recorded exactly three people.
PASS H3-3 true in schedule: Fiona was standing further west than Beatrice.
PASS H3-4 true in schedule: Fiona was standing in front of a painting.
PASS H3-5 true in schedule: Charles was standing in front of a door.
PASS H3-6 true in schedule: David was standing further west than Arthur.
PASS H3-7 true in schedule: Fiona was not in The Grand Hall.
PASS 3. co-op necessity: 30 solutions without partner info (need >= 2)
PASS 4. co-op sufficiency with shared facts (Beatrice, Edgar @ Hour 2): 1 solution(s), matches schedule
PASS balanced tier shares 1-2 room facts
PASS    fact about Beatrice is necessary (11 solutions without it)
PASS    fact about Edgar is necessary (6 solutions without it)
PASS 4. co-op sufficiency with ALL Hour 2 rooms: 1 solution(s)
PASS 5. human-deducible with all Hour 2 rooms too
PASS clue count 7 within target 5-7
PASS 5. human-deducible without guessing: 16 steps, rules used ['count', 'given', 'line', 'partner', 'relation']
PASS difficulty 6.2/10 within band [5, 7)
     solvable with basic rules only (no subsets): yes
PASS 6. H3-1 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H3-2 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H3-3 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H3-4 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H3-5 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H3-6 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H3-7 non-redundant (removing it breaks difficulty band (rises to 7.6))

## Hour 4 — Detective B — tier balanced — 6 clues
PASS H4-1 true in schedule: Fiona was in The Egyptian Gallery.
PASS H4-2 true in schedule: Edgar was standing beside a stone column.
PASS H4-3 true in schedule: The motion sensor in The Solarium recorded no one at all.
PASS H4-4 true in schedule: David was sitting on a bench.
PASS H4-5 true in schedule: Beatrice and David were in the same room.
PASS H4-6 true in schedule: Fiona was standing further north than Charles.
PASS 3. co-op necessity: 14 solutions without partner info (need >= 2)
PASS 4. co-op sufficiency with shared facts (Arthur, Charles @ Hour 3): 1 solution(s), matches schedule
PASS balanced tier shares 1-2 room facts
PASS    fact about Arthur is necessary (4 solutions without it)
PASS    fact about Charles is necessary (6 solutions without it)
PASS 4. co-op sufficiency with ALL Hour 3 rooms: 1 solution(s)
PASS 5. human-deducible with all Hour 3 rooms too
PASS clue count 6 within target 5-7
PASS 5. human-deducible without guessing: 17 steps, rules used ['count', 'given', 'line', 'partner', 'relation']
PASS difficulty 5.8/10 within band [5, 7)
     solvable with basic rules only (no subsets): yes
PASS 6. H4-1 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H4-2 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H4-3 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H4-4 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H4-5 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H4-6 non-redundant (removing it breaks uniqueness + human deducibility)

## Hour 5 — Detective A — tier movement — 4 clues
PASS H5-1 true in schedule: David was standing in front of the sarcophagus.
PASS H5-2 true in schedule: Beatrice was standing right in front of the Jewel.
PASS H5-3 true in schedule: The motion sensor in The Bronze Room recorded exactly one person.
PASS H5-4 true in schedule: Arthur was standing diagonally next to Beatrice (corner to corner).
PASS 3. co-op necessity: 48 solutions without partner info (need >= 10)
PASS 4. co-op sufficiency with shared facts (Arthur, Beatrice, Charles, David, Edgar, Fiona @ Hour 4): 1 solution(s), matches schedule
PASS clue count 4 within target 3-4
PASS 5. human-deducible without guessing: 20 steps, rules used ['count', 'given', 'hidden', 'line', 'partner', 'relation']
PASS difficulty 8.4/10 within band [7, 9.95)
     solvable with basic rules only (no subsets): yes
PASS 6. H5-1 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H5-2 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H5-3 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H5-4 non-redundant (removing it breaks uniqueness + human deducibility)

## Hour 6 — Detective B — tier movement — 4 clues
PASS H6-1 true in schedule: Edgar had their room entirely to themselves.
PASS H6-2 true in schedule: Beatrice was standing by a window.
PASS H6-3 true in schedule: Charles and David were in the same room.
PASS H6-4 true in schedule: David was sitting on a bench.
PASS 3. co-op necessity: 808 solutions without partner info (need >= 10)
PASS 4. co-op sufficiency with shared facts (Arthur, Beatrice, Charles, David, Edgar, Fiona @ Hour 5): 1 solution(s), matches schedule
PASS clue count 4 within target 3-4
PASS 5. human-deducible without guessing: 19 steps, rules used ['alone', 'given', 'line', 'partner', 'relation', 'subset']
PASS difficulty 8.6/10 within band [7, 9.95)
     uses 1 advanced subset step(s)
     solvable with basic rules only (no subsets): no
PASS 6. H6-1 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H6-2 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H6-3 non-redundant (removing it breaks uniqueness + human deducibility)
PASS 6. H6-4 non-redundant (removing it breaks uniqueness + human deducibility)
