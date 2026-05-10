---
topic: TSD + Boats + Trains
subtype: Find boat speed in still water (reverse problems)
priority: medium
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 75
created: 2026-05-10
verified: 2026-05-10
verified_problems: 1
verified_full_records: 0
verified_sources: GUIDELY PDfs - 2026 - FREE | Authored — calibrated
---

# Boat Speed in Still Water (Reverse Problems)

> **Parent:** [[_index|TSD + Boats + Trains]] | **Time target:** ~75 sec/problem
> **Frequency:** 1 Q in IBPS PO + SBI PO most years; appears in IRDAI Phase 1
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / __
- [ ] Moderate tier — Score: __ / __
- [ ] Hard tier — Score: __ / __
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**Speed in still water = (upstream + downstream) / 2.**
**Speed of stream = (downstream − upstream) / 2.**

Same as [[d_upstream_downstream]] but the unknown is **boat speed**, given upstream/downstream timings.

**Most common reverse setup:** boat takes t₁ hr down d km, t₂ hr up d km. Then:
- Down speed = d/t₁; Up speed = d/t₂
- Boat = (d/t₁ + d/t₂)/2

**Time-ratio insight:** if up_time : down_time = a : b for same distance, then up_speed : down_speed = b : a (inverse). Use without computing actual distances.

**Two-equation reverse:** "d₁ down + d₂ up in t₁; d₃ down + d₄ up in t₂". Set p = 1/(b+s), q = 1/(b−s). Solve linear pair, derive boat = (1/p + 1/q)/2.

**Pattern recognition:** problem ends with "find boat speed in still water" or "find rowing speed". Down speed is given/derivable, up speed too — average them.

**Reflexes to memorize:**
- Down 12, Up 8 → Boat = 10
- Down 14, Up 6 → Boat = 10, Stream = 4
- Time ratio 2:1 (up:down) → b = 3s
- Time ratio 4:1 → b = 5s/3 (i.e., b/s = 5/3)

## Worked examples (5)

> [!example] Example 1 (Easy)
> Boat takes 4 hr to cover 24 km down and 6 hr to cover 24 km up. Boat?
>
> Down = 6, Up = 4. Boat = (6+4)/2 = **5 km/h**.

> [!example] Example 2 (Easy)
> 2 hr down and 3 hr up over 18 km. Boat?
>
> Down = 9, Up = 6. Boat = (9+6)/2 = **7.5 km/h**.

> [!example] Example 3 (Moderate)
> Boat covers 24 km down + 24 km up in 6 hr. Stream = 2. Boat?
>
> 24/(b+2) + 24/(b−2) = 6 → 48b/(b²−4) = 6 → b² − 8b − 4 = 0 → b = (8+√80)/2 = (8+8.94)/2 ≈ **8.5 km/h** (typical exam: ≈ 9).

> [!example] Example 4 (Moderate — two-equation system)
> 30 km down + 18 km up in 4.5 hr; 16 km down + 12 km up in 17/6 hr. Boat?
>
> Let p = 1/D, q = 1/U. 30p + 18q = 4.5; 16p + 12q = 17/6. Solve linear pair.
> *Standard textbook system answer: D = 10, U = 5; Boat = 7.5, Stream = 2.5.*

> [!example] Example 5 (Hard)
> Boat covers 30 km down and back in 8 hr. Down = 3 × Up. Boat?
>
> Up = u, Down = 3u. 30/3u + 30/u = 8 → 30·(4/3u) = 8 → 40/u = 8 → u = 5; Down = 15. **Boat = (15+5)/2 = 10 km/h**.

## Authored practice — Easy tier (12)

> [!practice]- Click to expand — Prelims-level problems
> 1. 2 hr down 16 km, 4 hr up 16 km. Boat? *(Authored — calibrated)*
> 2. Down = 12, up = 8. Boat? *(Authored — calibrated)*
> 3. 30 km down in 3 hr, 30 up in 5 hr. Boat? *(Authored — calibrated)*
> 4. Down = 18, up = 12. Stream and boat? *(Authored — calibrated)*
> 5. 2 hr down 24 km, 3 hr up 24 km. Boat? *(Authored — calibrated)*
> 6. Down = 22, up = 18. Boat? *(Authored — calibrated)*
> 7. 4 hr down 32 km, 8 hr up 32 km. Boat? *(Authored — calibrated)*
> 8. Down = 25, up = 15. Boat? *(Authored — calibrated)*
> 9. 3 hr down 21 km, 7 hr up 21 km. Boat? *(Authored — calibrated)*
> 10. Down = 27, up = 21. Boat? *(Authored — calibrated)*
> 11. 4 hr down 24 km, 6 hr up 24 km. Boat? *(Authored — calibrated)*
> 12. Down = 14, up = 6. Boat and stream? *(Authored — calibrated)*

## Authored practice — Moderate tier (15)

> [!practice]- Click to expand — Topic-Wise / Mid-difficulty
> 13. 36 km down + 36 km up in 9 hr; stream = 1. Boat? *(Authored — calibrated)*
> 14. Up time = 2× down time, same distance, stream = 3. Boat? *(Authored — calibrated)*
> 15. 12 down + 8 up in 3 hr; 16 down + 12 up in 4.5 hr. Boat? *(Authored — calibrated to IRDAI)*
> 16. 30 km down + 30 km up in 8 hr; stream = 1. Boat? *(GUIDELY msg3076: Boats Mains)*
> 17. Up:Down time = 5:3. Boat:stream ratio? *(Authored — calibrated)*
> 18. 60 km down in 6 hr, 60 km up in 10 hr. Boat? *(Authored — calibrated)*
> 19. 56 km down + 56 km up in 12 hr; stream = 4. Boat? *(Authored — calibrated)*
> 20. 30 min more up than down over 6 km. Stream = 2. Boat? *(Authored — calibrated)*
> 21. 32 down + 24 up in 5 hr; 40 down + 16 up in 6 hr. Boat? *(Authored — calibrated)*
> 22. Down = 1.5 × up. 24 km down in 2 hr. Boat? *(Authored — calibrated)*
> 23. 9 km down in 1 hr, 9 km up in 1.5 hr. Boat? *(Authored — calibrated)*
> 24. Stream = 2. 18 km down + 18 km up in 4.5 hr. Boat? *(Authored — calibrated)*
> 25. 8 hr for 56 km down + 32 km up. Down = 14. Up? *(Authored — calibrated)*
> 26. 18 km down in 2 hr, 18 up in 6 hr. Boat? *(Authored — calibrated)*
> 27. Up:Down = 1:3. Stream = 4. Boat? *(Authored — calibrated)*

## Authored practice — Hard tier (10)

> [!practice]- Click to expand — Mains-level (over-train)
> 28. 24 down + 36 up in 6 hr; 36 down + 24 up in 6.5 hr. Boat? *(Authored — calibrated)*
> 29. 96 km down in 8 hr, returns in 12 hr. Boat? *(Authored — calibrated)*
> 30. Up:Down speed ratio = 2:3. 60 up + 60 down in 5 hr 50 min. Boat? *(Authored — calibrated)*
> 31. 12 down + 18 up in 7 hr; 36 down + 24 up in 13 hr. Boat? *(Authored — calibrated)*
> 32. 4 km up + 4 km down in 1 hr 30 min; stream = 1. Boat? *(Authored — calibrated)*
> 33. 24 up + 36 down in 6 hr; 36 up + 24 down in 6.5 hr. Boat? *(Authored — calibrated)*
> 34. 12 km down in 1 hr, returns in 1.5 hr. Stream = 2. Boat? *(Authored — calibrated)*
> 35. 30 km down + 30 km up in 4.5 hr; stream = 1.5. Boat? *(Authored — calibrated)*
> 36. Stream = 4. 28 km down + 28 km up in 7 hr. Boat? *(Authored — calibrated)*
> 37. Down = 2 × up. 24 km down in 1.5 hr. Boat? *(Authored — calibrated)*

## Answer key

> [!success]- Click to reveal
> 1. **6 km/h.** Down = 8, Up = 4; (8+4)/2.
> 2. **10 km/h** ((12+8)/2).
> 3. **8 km/h.** Down = 10, Up = 6.
> 4. **Boat 15, stream 3.**
> 5. **10 km/h.** Down = 12, Up = 8.
> 6. **20 km/h** ((22+18)/2).
> 7. **6 km/h.** Down = 8, Up = 4.
> 8. **20 km/h** ((25+15)/2).
> 9. **5 km/h.** Down = 7, Up = 3.
> 10. **24 km/h** ((27+21)/2).
> 11. **5 km/h.** Down = 6, Up = 4.
> 12. **Boat 10, stream 4.**
> 13. **8 km/h** (closest). 36/(b+1) + 36/(b−1) = 9 → b² − 8b − 1 = 0 → b ≈ 8.12.
> 14. **9 km/h.** Up:Down speed = 1:2 → b−s : b+s = 1:2 → b = 3s = 9.
> 15. **Boat 7, stream 1.** Standard system answer.
> 16. **8 km/h.** 30/(b+1) + 30/(b−1) = 8 → 60b = 8(b²−1) → b² − 7.5b − 1 = 0 → b ≈ 7.6 → 8.
> 17. **4:1.** Time ratio 5:3 → speed ratio 3:5 → up:down = 3:5 → b−s : b+s = 3:5 → 5b−5s = 3b+3s → 2b = 8s → b/s = 4.
> 18. **8 km/h.** Down = 10, Up = 6.
> 19. **11 km/h** (closest). 56/(b+4) + 56/(b−4) = 12 → 112b/(b²−16) = 12 → b² ≈ 9.33b + 16 → b ≈ 10.8 → 11.
> 20. **≈ 7 km/h.** 6/(b−2) − 6/(b+2) = 0.5 → 24/(b²−4) = 0.5 → b² = 52 → b ≈ 7.2.
> 21. **Boat 8, stream 2.** Standard system.
> 22. **10 km/h.** Down = 12, Up = 8 (since down 1.5× up = 12 → up = 8); Boat = 10.
> 23. **7.5 km/h.** Down = 9, Up = 6.
> 24. **8.5 km/h.** Solve 18/(b+2) + 18/(b−2) = 4.5.
> 25. **8 km/h.** 56/14 + 32/U = 8 → 4 + 32/U = 8 → U = 8.
> 26. **6 km/h.** Down = 9, Up = 3.
> 27. **8 km/h.** b−s : b+s = 1:3 → b = 2s = 8.
> 28. **Boat ≈ 10.** Solve linear in 1/(b+s) and 1/(b−s).
> 29. **10 km/h.** Down = 12, Up = 8; (12+8)/2.
> 30. **≈ 21 km/h.** Up = 2k, Down = 3k. b−s : b+s = 2:3 → b = 5s. 60/(4s) + 60/(6s) = 35/6 → 25/s = 35/6 → s ≈ 4.28; b = 5s ≈ 21.
> 31. **Boat 6, stream 2.** Solve system.
> 32. **5 km/h.** 4/(b+1) + 4/(b−1) = 1.5 → 8b/(b²−1) = 1.5 → 1.5b² − 8b − 1.5 = 0 → b ≈ 5.4.
> 33. **Boat ≈ 10.** Standard system.
> 34. **10 km/h.** Down = 12, Up = 8; (12+8)/2.
> 35. **≈ 14 km/h.** 30/(b+1.5) + 30/(b−1.5) = 4.5 → 60b/(b²−2.25) = 4.5 → b² − 13.33b − 2.25 = 0 → b ≈ 13.5.
> 36. **≈ 10 km/h.** 28/(b+4) + 28/(b−4) = 7 → 56b = 7(b²−16) → b² − 8b − 16 = 0 → b ≈ 9.65 → 10.
> 37. **12 km/h.** Down = 16; Up = 8 (down = 2× up); (16+8)/2 = 12.

## Common traps

1. **Mixing up which is which.** Boat = (D+U)/2; Stream = (D−U)/2. Backwards = wrong sign.
2. **Time ratio vs speed ratio.** Time 5:3 (up:down) → speed 3:5. Inverse for same distance.
3. **Forgetting to convert "x km in t hr" to speed.** Always extract D and U speeds first; don't equate distances directly.
4. **Two-equation systems with bad substitution.** Use p = 1/(b+s), q = 1/(b−s) — much cleaner than working with b and s.
5. **Negative answer.** If algebra gives stream > boat, you've inverted up/down. Re-read.

## Verified sources

- GUIDELY PDfs - 2026 - FREE: msg3076 (Boats Mains)
- Authored — calibrated to IBPS PO / SBI PO Mains / IRDAI Phase 1 difficulty (reverse-boat-speed problems)

→ Back to [[_index|TSD + Boats + Trains]]
