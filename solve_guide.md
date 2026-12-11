# Jewel Heist — Solve Guide (HOST ONLY)

**Answer: Charles (C) holds the Jewel at the end of Hour 6.**

## Jewel timeline

| Hour | Event | Holder at end of hour |
| :-: | :--- | :-: |
| 1 | No theft. The Grand Hall holds David and Fiona, so nobody is alone with the Jewel. | — (in case) |
| 2 | **Theft!** Beatrice is alone in The Grand Hall and takes the Jewel. | Beatrice (B) |
| 3 | No handoff. The holder, Beatrice, is in The Solarium with two others, so nothing changes hands. | Beatrice (B) |
| 4 | **Handoff.** Beatrice shares The Landscape Gallery with only David, so David now has the Jewel. | David (D) |
| 5 | No handoff. The holder, David, is alone in The Egyptian Gallery. | David (D) |
| 6 | **Handoff.** David shares The Solarium with only Charles, so Charles now has the Jewel. | Charles (C) |

## Where everyone was

| Suspect | H1 | H2 | H3 | H4 | H5 | H6 |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| A Arthur | Landscape Gallery | Bronze Room | Grand Hall | Marble Foyer | Grand Hall | Bronze Room |
| B Beatrice | Marble Foyer | Grand Hall | Solarium | Landscape Gallery | Grand Hall | Landscape Gallery |
| C Charles | Marble Foyer | Solarium | Grand Hall | Bronze Room | Landscape Gallery | Solarium |
| D David | Grand Hall | Landscape Gallery | Grand Hall | Landscape Gallery | Egyptian Gallery | Solarium |
| E Edgar | Landscape Gallery | Egyptian Gallery | Solarium | Grand Hall | Bronze Room | Grand Hall |
| F Fiona | Grand Hall | Marble Foyer | Solarium | Egyptian Gallery | Solarium | Marble Foyer |

Notation: `R#C#` means row (1 to 6, north to south) and column (1 to 6, west to east) of the walkable floor. Each step names the single technique used. *Row/column claim:* a suspect confined to one row or column owns it. *Hidden single:* only one suspect can still reach a row or column. *Counting:* sensor or feature totals. *Relation:* same room, diagonal, or north/west comparisons. Each step follows from the steps before it, so no guessing is needed. The 🔑 marks each hour's hardest step, which is the best place to give a hint.

## Hour 1 — Detective A — difficulty 4.2/10

**Partner input:** none, solved alone.

**Clues**

1. Arthur was standing in front of a painting.
2. The motion sensor in The Marble Foyer recorded exactly two people.
3. Edgar was standing by a window.
4. Beatrice was standing in front of a statue.
5. David was sitting on a bench.
6. Fiona was in The Grand Hall.
7. Charles was standing diagonally next to Fiona (corner to corner).
8. Arthur was in The Landscape Gallery.

**Deduction**

1. *Clue 1.* Arthur was standing in front of a painting. → Arthur → 6 squares left (Solarium / Landscape Gallery / Grand Hall)
2. *Clue 3.* Edgar was standing by a window. → Edgar → 6 squares left (Solarium / Landscape Gallery / Grand Hall)
3. *Clue 4.* Beatrice was standing in front of a statue. → Beatrice → R1C3, R1C4, R6C3, R6C4
4. *Clue 5.* David was sitting on a bench. → David → R2C3, R3C6, R4C6, R5C3
5. *Clue 6.* Fiona was in The Grand Hall. → Fiona → 12 squares left (Grand Hall)
6. *Clue 8.* Arthur was in The Landscape Gallery. → Arthur → R5C2 **✔ Arthur (A) is at R5C2 (Landscape Gallery, painting).**
7. *Row/column claim.* Arthur is at R5C2 (Landscape Gallery, painting); no one else can use row 5 or column 2.
8. *🔑 key step · Counting · clue 2.* The motion sensor in The Marble Foyer recorded exactly two people. Only Beatrice and Charles can still be there, so both must be. → Beatrice → R1C3, R1C4; Charles → R1C3, R1C4, R1C5, R2C4
9. *Row/column claim.* All of Beatrice's remaining squares (R1C3, R1C4) lie in row 1, so no one else can be there. **✔ Charles (C) is at R2C4 (Marble Foyer, door).**
10. *Row/column claim.* Charles is at R2C4 (Marble Foyer, door); no one else can use row 2 or column 4. **✔ Beatrice (B) is at R1C3 (Marble Foyer, statue, door).** **✔ Edgar (E) is at R6C1 (Landscape Gallery, window, door).**
11. *Row/column claim.* Edgar is at R6C1 (Landscape Gallery, window, door); no one else can use row 6 or column 1.
12. *Row/column claim.* All of David's remaining squares (R3C6, R4C6) lie in column 6, so no one else can be there.
13. *Relation · clue 7.* Charles was standing diagonally next to Fiona (corner to corner). Given where Charles can still be, that rules out R4C5 for Fiona. → Fiona → R3C5 **✔ Fiona (F) is at R3C5 (Grand Hall).**
14. *Row/column claim.* Fiona is at R3C5 (Grand Hall); no one else can use row 3 or column 5. **✔ David (D) is at R4C6 (Grand Hall, bench, Jewel).**

**Solution**

|    | C1 | C2 | C3 | C4 | C5 | C6 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| R1 | <sub>So</sub> | <sub>So</sub> | **B** | <sub>Ma</sub> | <sub>Ma</sub> | <sub>Gr</sub> |
| R2 | <sub>Eg</sub> | <sub>So</sub> | <sub>So</sub> | **C** | <sub>Gr</sub> | <sub>Gr</sub> |
| R3 | <sub>Eg</sub> | <sub>So</sub> | <sub>So</sub> | <sub>Gr</sub> | **F** | <sub>Gr</sub> |
| R4 | <sub>Eg</sub> | <sub>La</sub> | <sub>La</sub> | <sub>Gr</sub> | <sub>Gr</sub> | **D** |
| R5 | <sub>Eg</sub> | **A** | <sub>La</sub> | <sub>Br</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R6 | **E** | <sub>La</sub> | <sub>Br</sub> | <sub>Br</sub> | <sub>Br</sub> | <sub>Gr</sub> |

**Jewel:** No theft. The Grand Hall holds David and Fiona, so nobody is alone with the Jewel.

## Hour 2 — Detective B — difficulty 4.2/10

**Partner input:** none, solved alone.

**Clues**

1. Fiona was standing in front of a statue.
2. Edgar was standing in front of the sarcophagus.
3. Charles was standing in front of a door.
4. Exactly one person was standing in front of a door.
5. Arthur was in The Bronze Room.
6. David was sitting on a bench.
7. The motion sensor in The Landscape Gallery recorded exactly one person.
8. Charles was in The Solarium.

**Deduction**

1. *Clue 1.* Fiona was standing in front of a statue. → Fiona → R1C3, R1C4, R6C3, R6C4
2. *Clue 2.* Edgar was standing in front of the sarcophagus. → Edgar → R3C1, R4C1
3. *Clue 3.* Charles was standing in front of a door. → Charles → 16 squares left (Egyptian Gallery / Solarium / Landscape Gallery / Marble Foyer / Bronze Room / Grand Hall)
4. *Clue 5.* Arthur was in The Bronze Room. → Arthur → R5C4, R6C3, R6C4, R6C5
5. *Clue 6.* David was sitting on a bench. → David → R2C3, R3C6, R4C6, R5C3
6. *Clue 8.* Charles was in The Solarium. → Charles → R1C1, R1C2, R3C2, R3C3
7. *Row/column claim.* All of Edgar's remaining squares (R3C1, R4C1) lie in column 1, so no one else can be there.
8. *Counting · clue 4.* Exactly one person was standing in front of a door. That total is already reached by Charles, so everyone else is kept out. → Arthur → R6C4, R6C5; Beatrice → 18 squares left (Solarium / Landscape Gallery / Marble Foyer / Bronze Room / Grand Hall); Fiona → R1C4, R6C4
9. *Row/column claim.* All of Arthur's remaining squares (R6C4, R6C5) lie in row 6, so no one else can be there. **✔ Fiona (F) is at R1C4 (Marble Foyer, statue).**
10. *Row/column claim.* Fiona is at R1C4 (Marble Foyer, statue); no one else can use row 1 or column 4. **✔ Arthur (A) is at R6C5 (Bronze Room).**
11. *Row/column claim.* Arthur is at R6C5 (Bronze Room); no one else can use row 6 or column 5.
12. *Row/column claim.* All of Charles's remaining squares (R3C2, R3C3) lie in row 3, so no one else can be there. **✔ Edgar (E) is at R4C1 (Egyptian Gallery, sarcophagus).**
13. *Row/column claim.* Edgar is at R4C1 (Egyptian Gallery, sarcophagus); no one else can use row 4 or column 1.
14. *Row/column claim.* All of David's remaining squares (R2C3, R5C3) lie in column 3, so no one else can be there. **✔ Charles (C) is at R3C2 (Solarium, door).**
15. *Row/column claim.* Charles is at R3C2 (Solarium, door); no one else can use row 3 or column 2.
16. *🔑 key step · Counting · clue 7.* The motion sensor in The Landscape Gallery recorded exactly one person. Only David can still be there, so David must be. → David → R5C3 **✔ David (D) is at R5C3 (Landscape Gallery, bench).**
17. *Row/column claim.* David is at R5C3 (Landscape Gallery, bench); no one else can use row 5 or column 3. **✔ Beatrice (B) is at R2C6 (Grand Hall, window).**

**Solution**

|    | C1 | C2 | C3 | C4 | C5 | C6 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| R1 | <sub>So</sub> | <sub>So</sub> | <sub>Ma</sub> | **F** | <sub>Ma</sub> | <sub>Gr</sub> |
| R2 | <sub>Eg</sub> | <sub>So</sub> | <sub>So</sub> | <sub>Ma</sub> | <sub>Gr</sub> | **B**💎 |
| R3 | <sub>Eg</sub> | **C** | <sub>So</sub> | <sub>Gr</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R4 | **E** | <sub>La</sub> | <sub>La</sub> | <sub>Gr</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R5 | <sub>Eg</sub> | <sub>La</sub> | **D** | <sub>Br</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R6 | <sub>La</sub> | <sub>La</sub> | <sub>Br</sub> | <sub>Br</sub> | **A** | <sub>Gr</sub> |

**Jewel:** **Theft!** Beatrice is alone in The Grand Hall and takes the Jewel.

## Hour 3 — Detective A — difficulty 6.2/10

**Partner input:** ask which rooms Beatrice and Edgar were in during Hour 2.

**Clues**

1. The motion sensor in The Solarium recorded exactly three people.
2. The motion sensor in The Grand Hall recorded exactly three people.
3. Fiona was standing further west than Beatrice.
4. Fiona was standing in front of a painting.
5. Charles was standing in front of a door.
6. David was standing further west than Arthur.
7. Fiona was not in The Grand Hall.

**Deduction**

1. *Partner info.* In Hour 2 Beatrice was in The Grand Hall, so now Beatrice must have walked through a door into The Solarium, The Landscape Gallery, The Marble Foyer or The Bronze Room. → Beatrice → 20 squares left (Solarium / Landscape Gallery / Marble Foyer / Bronze Room)
2. *Partner info.* In Hour 2 Edgar was in The Egyptian Gallery, so now Edgar must have walked through a door into The Solarium or The Landscape Gallery. → Edgar → 12 squares left (Solarium / Landscape Gallery)
3. *Clue 4.* Fiona was standing in front of a painting. → Fiona → 6 squares left (Solarium / Landscape Gallery / Grand Hall)
4. *Clue 5.* Charles was standing in front of a door. → Charles → 16 squares left (Egyptian Gallery / Solarium / Landscape Gallery / Marble Foyer / Bronze Room / Grand Hall)
5. *Clue 7.* Fiona was not in The Grand Hall. → Fiona → R2C2, R5C2
6. *Row/column claim.* All of Fiona's remaining squares (R2C2, R5C2) lie in column 2, so no one else can be there.
7. *Relation · clue 3.* Fiona was standing further west than Beatrice. Given where Fiona can still be, that rules out R1C1, R6C1 for Beatrice. → Beatrice → 12 squares left (Solarium / Landscape Gallery / Marble Foyer / Bronze Room)
8. *🔑 key step · Counting · clue 2.* The motion sensor in The Grand Hall recorded exactly three people. Only Arthur, Charles and David can still be there, so all of them must be. → Arthur → 12 squares left (Grand Hall); Charles → R3C4, R4C4; David → 12 squares left (Grand Hall)
9. *Row/column claim.* All of Charles's remaining squares (R3C4, R4C4) lie in column 4, so no one else can be there.
10. *Counting · clue 1.* The motion sensor in The Solarium recorded exactly three people. Only Beatrice, Edgar and Fiona can still be there, so all of them must be. → Beatrice → R2C3, R3C3; Edgar → R1C1, R2C3, R3C3; Fiona → R2C2 **✔ Fiona (F) is at R2C2 (Solarium, painting).**
11. *Row/column claim.* Fiona is at R2C2 (Solarium, painting); no one else can use row 2 or column 2. **✔ Beatrice (B) is at R3C3 (Solarium, door).**
12. *Row/column claim.* Beatrice is at R3C3 (Solarium, door); no one else can use row 3 or column 3. **✔ Charles (C) is at R4C4 (Grand Hall, door).** **✔ Edgar (E) is at R1C1 (Solarium, window, door).**
13. *Row/column claim.* Charles is at R4C4 (Grand Hall, door); no one else can use row 4 or column 4.
14. *Row/column claim.* Edgar is at R1C1 (Solarium, window, door); no one else can use row 1 or column 1.
15. *Relation · clue 6.* David was standing further west than Arthur. Given where Arthur can still be, that rules out R5C6, R6C6 for David. → David → R5C5 **✔ David (D) is at R5C5 (Grand Hall, painting).**
16. *Row/column claim.* David is at R5C5 (Grand Hall, painting); no one else can use row 5 or column 5. **✔ Arthur (A) is at R6C6 (Grand Hall, painting, column).**

**Solution**

|    | C1 | C2 | C3 | C4 | C5 | C6 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| R1 | **E** | <sub>So</sub> | <sub>Ma</sub> | <sub>Ma</sub> | <sub>Ma</sub> | <sub>Gr</sub> |
| R2 | <sub>Eg</sub> | **F** | <sub>So</sub> | <sub>Ma</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R3 | <sub>Eg</sub> | <sub>So</sub> | **B**💎 | <sub>Gr</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R4 | <sub>Eg</sub> | <sub>La</sub> | <sub>La</sub> | **C** | <sub>Gr</sub> | <sub>Gr</sub> |
| R5 | <sub>Eg</sub> | <sub>La</sub> | <sub>La</sub> | <sub>Br</sub> | **D** | <sub>Gr</sub> |
| R6 | <sub>La</sub> | <sub>La</sub> | <sub>Br</sub> | <sub>Br</sub> | <sub>Br</sub> | **A** |

**Jewel:** No handoff. The holder, Beatrice, is in The Solarium with two others, so nothing changes hands.

*Hint if stuck:* this hour can't be solved without the partner's facts. Without them the clues allow several layouts.

## Hour 4 — Detective B — difficulty 5.8/10

**Partner input:** ask which rooms Arthur and Charles were in during Hour 3.

**Clues**

1. Fiona was in The Egyptian Gallery.
2. Edgar was standing beside a stone column.
3. The motion sensor in The Solarium recorded no one at all.
4. David was sitting on a bench.
5. Beatrice and David were in the same room.
6. Fiona was standing further north than Charles.

**Deduction**

1. *Partner info.* In Hour 3 Arthur was in The Grand Hall, so now Arthur must have walked through a door into The Solarium, The Landscape Gallery, The Marble Foyer or The Bronze Room. → Arthur → 20 squares left (Solarium / Landscape Gallery / Marble Foyer / Bronze Room)
2. *Partner info.* In Hour 3 Charles was in The Grand Hall, so now Charles must have walked through a door into The Solarium, The Landscape Gallery, The Marble Foyer or The Bronze Room. → Charles → 20 squares left (Solarium / Landscape Gallery / Marble Foyer / Bronze Room)
3. *Clue 1.* Fiona was in The Egyptian Gallery. → Fiona → R2C1, R3C1, R4C1, R5C1
4. *Clue 2.* Edgar was standing beside a stone column. → Edgar → R1C6, R2C1, R5C1, R6C6
5. *Clue 4.* David was sitting on a bench. → David → R2C3, R3C6, R4C6, R5C3
6. *Row/column claim.* All of Fiona's remaining squares (R2C1, R3C1, R4C1, R5C1) lie in column 1, so no one else can be there.
7. *Row/column claim.* All of Edgar's remaining squares (R1C6, R6C6) lie in column 6, so no one else can be there.
8. *Row/column claim.* All of David's remaining squares (R2C3, R5C3) lie in column 3, so no one else can be there.
9. *Counting · clue 3.* The motion sensor in The Solarium recorded no one at all. So nobody can stand there. → Arthur → 9 squares left (Landscape Gallery / Marble Foyer / Bronze Room); Beatrice → 15 squares left (Landscape Gallery / Marble Foyer / Bronze Room / Grand Hall); Charles → 9 squares left (Landscape Gallery / Marble Foyer / Bronze Room); David → R5C3 **✔ David (D) is at R5C3 (Landscape Gallery, bench).**
10. *Row/column claim.* David is at R5C3 (Landscape Gallery, bench); no one else can use row 5 or column 3.
11. *Relation · clue 6.* Fiona was standing further north than Charles. Given where Fiona can still be, that rules out R1C4, R1C5, R2C4 for Charles. → Charles → R4C2, R6C2, R6C4, R6C5
12. *🔑 key step · Relation · clue 5.* Beatrice and David were in the same room. Given where David can still be, that rules out 10 of their remaining squares for Beatrice. → Beatrice → R4C2, R6C2
13. *Row/column claim.* All of Beatrice's remaining squares (R4C2, R6C2) lie in column 2, so no one else can be there.
14. *Row/column claim.* All of Charles's remaining squares (R6C4, R6C5) lie in row 6, so no one else can be there. **✔ Beatrice (B) is at R4C2 (Landscape Gallery, door).** **✔ Edgar (E) is at R1C6 (Grand Hall, painting, column).**
15. *Row/column claim.* Beatrice is at R4C2 (Landscape Gallery, door); no one else can use row 4 or column 2.
16. *Row/column claim.* Edgar is at R1C6 (Grand Hall, painting, column); no one else can use row 1 or column 6. **✔ Arthur (A) is at R2C4 (Marble Foyer, door).**
17. *Row/column claim.* Arthur is at R2C4 (Marble Foyer, door); no one else can use row 2 or column 4. **✔ Charles (C) is at R6C5 (Bronze Room).** **✔ Fiona (F) is at R3C1 (Egyptian Gallery, sarcophagus).**

**Solution**

|    | C1 | C2 | C3 | C4 | C5 | C6 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| R1 | <sub>So</sub> | <sub>So</sub> | <sub>Ma</sub> | <sub>Ma</sub> | <sub>Ma</sub> | **E** |
| R2 | <sub>Eg</sub> | <sub>So</sub> | <sub>So</sub> | **A** | <sub>Gr</sub> | <sub>Gr</sub> |
| R3 | **F** | <sub>So</sub> | <sub>So</sub> | <sub>Gr</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R4 | <sub>Eg</sub> | **B** | <sub>La</sub> | <sub>Gr</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R5 | <sub>Eg</sub> | <sub>La</sub> | **D**💎 | <sub>Br</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R6 | <sub>La</sub> | <sub>La</sub> | <sub>Br</sub> | <sub>Br</sub> | **C** | <sub>Gr</sub> |

**Jewel:** **Handoff.** Beatrice shares The Landscape Gallery with only David, so David now has the Jewel.

*Hint if stuck:* this hour can't be solved without the partner's facts. Without them the clues allow several layouts.

## Hour 5 — Detective A — difficulty 8.4/10

**Partner input:** ask where everyone was in Hour 4.

**Clues**

1. David was standing in front of the sarcophagus.
2. Beatrice was standing right in front of the Jewel.
3. The motion sensor in The Bronze Room recorded exactly one person.
4. Arthur was standing diagonally next to Beatrice (corner to corner).

**Deduction**

1. *Partner info.* In Hour 4 Arthur was in The Marble Foyer, so now Arthur must have walked through a door into The Solarium or The Grand Hall. → Arthur → 18 squares left (Solarium / Grand Hall)
2. *Partner info.* In Hour 4 Beatrice was in The Landscape Gallery, so now Beatrice must have walked through a door into The Egyptian Gallery, The Solarium, The Bronze Room or The Grand Hall. → Beatrice → 26 squares left (Egyptian Gallery / Solarium / Bronze Room / Grand Hall)
3. *Partner info.* In Hour 4 Charles was in The Bronze Room, so now Charles must have walked through a door into The Landscape Gallery or The Grand Hall. → Charles → 18 squares left (Landscape Gallery / Grand Hall)
4. *Partner info.* In Hour 4 David was in The Landscape Gallery, so now David must have walked through a door into The Egyptian Gallery, The Solarium, The Bronze Room or The Grand Hall. → David → 26 squares left (Egyptian Gallery / Solarium / Bronze Room / Grand Hall)
5. *Partner info.* In Hour 4 Edgar was in The Grand Hall, so now Edgar must have walked through a door into The Solarium, The Landscape Gallery, The Marble Foyer or The Bronze Room. → Edgar → 20 squares left (Solarium / Landscape Gallery / Marble Foyer / Bronze Room)
6. *Partner info.* In Hour 4 Fiona was in The Egyptian Gallery, so now Fiona must have walked through a door into The Solarium or The Landscape Gallery. → Fiona → 12 squares left (Solarium / Landscape Gallery)
7. *Clue 1.* David was standing in front of the sarcophagus. → David → R3C1, R4C1
8. *Clue 2.* Beatrice was standing right in front of the Jewel. → Beatrice → R3C6, R4C6
9. *Row/column claim.* All of Beatrice's remaining squares (R3C6, R4C6) lie in column 6, so no one else can be there.
10. *Row/column claim.* All of David's remaining squares (R3C1, R4C1) lie in column 1, so no one else can be there.
11. *Relation · clue 4.* Arthur was standing diagonally next to Beatrice (corner to corner). Given where Beatrice can still be, that rules out 7 of their remaining squares for Arthur. → Arthur → R2C5, R3C5, R4C5, R5C5
12. *Row/column claim.* All of Arthur's remaining squares (R2C5, R3C5, R4C5, R5C5) lie in column 5, so no one else can be there.
13. *🔑 key step · Counting · clue 3.* The motion sensor in The Bronze Room recorded exactly one person. Only Edgar can still be there, so Edgar must be. → Edgar → R5C4, R6C3, R6C4
14. *Hidden single.* Only Fiona can still reach row 1, and every row needs exactly one person, so Fiona must be in row 1. → Fiona → R1C2 **✔ Fiona (F) is at R1C2 (Solarium, window, door).**
15. *Row/column claim.* Fiona is at R1C2 (Solarium, window, door); no one else can use row 1 or column 2.
16. *Hidden single.* Only Arthur can still reach row 2, and every row needs exactly one person, so Arthur must be in row 2. → Arthur → R2C5 **✔ Arthur (A) is at R2C5 (Grand Hall, painting).**
17. *Relation · clue 4.* Arthur was standing diagonally next to Beatrice (corner to corner). Given where Arthur can still be, that rules out R4C6 for Beatrice. → Beatrice → R3C6 **✔ Beatrice (B) is at R3C6 (Grand Hall, bench, Jewel).**
18. *Row/column claim.* Beatrice is at R3C6 (Grand Hall, bench, Jewel); no one else can use row 3 or column 6. **✔ David (D) is at R4C1 (Egyptian Gallery, sarcophagus).**
19. *Row/column claim.* David is at R4C1 (Egyptian Gallery, sarcophagus); no one else can use row 4 or column 1. **✔ Charles (C) is at R5C3 (Landscape Gallery, bench).**
20. *Row/column claim.* Charles is at R5C3 (Landscape Gallery, bench); no one else can use row 5 or column 3. **✔ Edgar (E) is at R6C4 (Bronze Room, statue).**

**Solution**

|    | C1 | C2 | C3 | C4 | C5 | C6 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| R1 | <sub>So</sub> | **F** | <sub>Ma</sub> | <sub>Ma</sub> | <sub>Ma</sub> | <sub>Gr</sub> |
| R2 | <sub>Eg</sub> | <sub>So</sub> | <sub>So</sub> | <sub>Ma</sub> | **A** | <sub>Gr</sub> |
| R3 | <sub>Eg</sub> | <sub>So</sub> | <sub>So</sub> | <sub>Gr</sub> | <sub>Gr</sub> | **B** |
| R4 | **D**💎 | <sub>La</sub> | <sub>La</sub> | <sub>Gr</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R5 | <sub>Eg</sub> | <sub>La</sub> | **C** | <sub>Br</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R6 | <sub>La</sub> | <sub>La</sub> | <sub>Br</sub> | **E** | <sub>Br</sub> | <sub>Gr</sub> |

**Jewel:** No handoff. The holder, David, is alone in The Egyptian Gallery.

## Hour 6 — Detective B — difficulty 8.6/10

**Partner input:** ask where everyone was in Hour 5.

**Clues**

1. Edgar had their room entirely to themselves.
2. Beatrice was standing by a window.
3. Charles and David were in the same room.
4. David was sitting on a bench.

**Deduction**

1. *Partner info.* In Hour 5 Arthur was in The Grand Hall, so now Arthur must have walked through a door into The Solarium, The Landscape Gallery, The Marble Foyer or The Bronze Room. → Arthur → 20 squares left (Solarium / Landscape Gallery / Marble Foyer / Bronze Room)
2. *Partner info.* In Hour 5 Beatrice was in The Grand Hall, so now Beatrice must have walked through a door into The Solarium, The Landscape Gallery, The Marble Foyer or The Bronze Room. → Beatrice → 20 squares left (Solarium / Landscape Gallery / Marble Foyer / Bronze Room)
3. *Partner info.* In Hour 5 Charles was in The Landscape Gallery, so now Charles must have walked through a door into The Egyptian Gallery, The Solarium, The Bronze Room or The Grand Hall. → Charles → 26 squares left (Egyptian Gallery / Solarium / Bronze Room / Grand Hall)
4. *Partner info.* In Hour 5 David was in The Egyptian Gallery, so now David must have walked through a door into The Solarium or The Landscape Gallery. → David → 12 squares left (Solarium / Landscape Gallery)
5. *Partner info.* In Hour 5 Edgar was in The Bronze Room, so now Edgar must have walked through a door into The Landscape Gallery or The Grand Hall. → Edgar → 18 squares left (Landscape Gallery / Grand Hall)
6. *Partner info.* In Hour 5 Fiona was in The Solarium, so now Fiona must have walked through a door into The Egyptian Gallery, The Landscape Gallery, The Marble Foyer or The Grand Hall. → Fiona → 26 squares left (Egyptian Gallery / Landscape Gallery / Marble Foyer / Grand Hall)
7. *Clue 2.* Beatrice was standing by a window. → Beatrice → R1C1, R1C2, R6C1, R6C2
8. *Clue 4.* David was sitting on a bench. → David → R2C3, R5C3
9. *Row/column claim.* All of David's remaining squares (R2C3, R5C3) lie in column 3, so no one else can be there.
10. *Relation · clue 3.* Charles and David were in the same room. Given where David can still be, that rules out 20 of their remaining squares for Charles. → Charles → R1C1, R1C2, R3C2
11. *Relation · clue 3.* Charles and David were in the same room. Given where Charles can still be, that rules out R5C3 for David. → David → R2C3 **✔ David (D) is at R2C3 (Solarium, bench).**
12. *Row/column claim.* David is at R2C3 (Solarium, bench); no one else can use row 2 or column 3.
13. *🔑 key step · Subset (advanced).* Beatrice and Charles are confined to columns [1, 2] between them, so those columns are full; nobody else can use them. → Arthur → 5 squares left (Marble Foyer / Bronze Room); Edgar → 10 squares left (Grand Hall); Fiona → 12 squares left (Marble Foyer / Grand Hall)
14. *Alone in room · clue 1.* Edgar had their room entirely to themselves. Edgar is in The Grand Hall, so nobody else is. → Fiona → R1C4, R1C5
15. *Row/column claim.* All of Fiona's remaining squares (R1C4, R1C5) lie in row 1, so no one else can be there. **✔ Charles (C) is at R3C2 (Solarium, door).**
16. *Row/column claim.* Charles is at R3C2 (Solarium, door); no one else can use row 3 or column 2. **✔ Beatrice (B) is at R6C1 (Landscape Gallery, window, door).**
17. *Row/column claim.* Beatrice is at R6C1 (Landscape Gallery, window, door); no one else can use row 6 or column 1. **✔ Arthur (A) is at R5C4 (Bronze Room, door).**
18. *Row/column claim.* Arthur is at R5C4 (Bronze Room, door); no one else can use row 5 or column 4. **✔ Fiona (F) is at R1C5 (Marble Foyer).**
19. *Row/column claim.* Fiona is at R1C5 (Marble Foyer); no one else can use row 1 or column 5. **✔ Edgar (E) is at R4C6 (Grand Hall, bench, Jewel).**

**Solution**

|    | C1 | C2 | C3 | C4 | C5 | C6 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| R1 | <sub>So</sub> | <sub>So</sub> | <sub>Ma</sub> | <sub>Ma</sub> | **F** | <sub>Gr</sub> |
| R2 | <sub>Eg</sub> | <sub>So</sub> | **D** | <sub>Ma</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R3 | <sub>Eg</sub> | **C**💎 | <sub>So</sub> | <sub>Gr</sub> | <sub>Gr</sub> | <sub>Gr</sub> |
| R4 | <sub>Eg</sub> | <sub>La</sub> | <sub>La</sub> | <sub>Gr</sub> | <sub>Gr</sub> | **E** |
| R5 | <sub>Eg</sub> | <sub>La</sub> | <sub>La</sub> | **A** | <sub>Gr</sub> | <sub>Gr</sub> |
| R6 | **B** | <sub>La</sub> | <sub>Br</sub> | <sub>Br</sub> | <sub>Br</sub> | <sub>Gr</sub> |

**Jewel:** **Handoff.** David shares The Solarium with only Charles, so Charles now has the Jewel.

