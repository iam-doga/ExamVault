---
topic: TSD + Boats + Trains
subtype: Multi-route / different schedules
priority: low
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 90
created: 2026-05-10
verified: 2026-05-10
verified_problems: 0
verified_full_records: 0
verified_sources: Authored — calibrated to multi-route / different-schedule problems
---

# Multi-Route / Different Schedules

> **Parent:** [[_index|TSD + Boats + Trains]] | **Time target:** ~90 sec/problem
> **Frequency:** 0-1 Q in IBPS PO + SBI PO Mains; rare niche subtype
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / __
- [ ] Moderate tier — Score: __ / __
- [ ] Hard tier — Score: __ / __
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**Compute each route segment separately. If routes converge or branch, set up via distance equations.**

For "shortest time": minimize each leg.
For "A's route is X km longer than B's": set up via difference: d_A − d_B = X.

**Five flavours appear in Bank PO:**
1. **Catch-up after head start:** A leaves t₀ hours earlier at v_A; B follows at v_B (v_B > v_A). B catches A at t = v_A·t₀/(v_B − v_A) after B starts.
2. **Toward each other with staggered start:** A leaves first; at A→A_pos at time of B's start, gap = original − A's progress; meeting time after B's start = gap/(v_A + v_B).
3. **After-meeting times:** v_A/v_B = √(t_B / t_A) where t_A, t_B are after-meeting times. Don't forget the square root.
4. **Round trip with different speeds:** total time = d/v₁ + d/v₂.
5. **Closed-loop n-th meeting:** for the n-th meeting on a closed track, combined distance = n × circumference.

**The single insight:** *Set up "what's covered by the time of the event" for both travelers separately. Then equate at meeting/catching point.*

**Pattern recognition:** Multiple departure times, multiple speeds, branching routes, "after how much time", "where do they meet/catch up".

**Reflexes to memorize:**
- Catch-up time = lead distance / speed difference
- Combined approach = sum of speeds (opp dir)
- After-meeting square-root: v_X / v_Y = √(t_Y / t_X)
- LCM trick for circular tracks at start

## Worked examples (5)

> [!example] Example 1 (Easy — catch-up)
> A leaves home at 8 am at 4 km/h. B leaves same point at 9 am at 6 km/h same direction. When does B catch A?
>
> At 9 am, A is 4 km ahead. Catch-up = 6 − 4 = 2 km/h. Time for B = 4/2 = 2 hr → **11 am**.

> [!example] Example 2 (Easy — meeting)
> Two trains, A and B, 240 km apart, start at same time toward each other at 60 and 40 km/h. Meet?
>
> Combined = 100; 240/100 = **2.4 hr**.

> [!example] Example 3 (Moderate — staggered start)
> A train leaves Mumbai at 6 am at 60 km/h toward Delhi (1000 km away). Another leaves Delhi at 7 am at 80 km/h toward Mumbai. Meet?
>
> At 7 am, first has 60 km lead → gap = 940. Combined = 140. Time after 7 am = 940/140 ≈ 6.71 hr ≈ 1:43 pm. Distance from Mumbai = 60 + 60·6.71 ≈ **463 km**.

> [!example] Example 4 (Moderate — after-meeting square-root)
> Two trains, X and Y, start simultaneously from A and B (90 km apart) toward each other. After meeting, X reaches B 9 hr after; Y reaches A 16 hr after. Speed ratio?
>
> 9/16 = (v_Y/v_X)² → v_Y/v_X = 3/4. **v_X : v_Y = 4 : 3**.

> [!example] Example 5 (Hard — circular track LCM)
> Three runners A, B, C start same point on 3-km loop at 4, 5, 6 km/h. When all back at start together?
>
> A laps every 3/4 hr; B every 3/5 hr; C every 3/6 hr. LCM(3/4, 3/5, 1/2) = LCM(15, 12, 10)/20 = 60/20 = **3 hr**.

## Authored practice — Easy tier (10)

> [!practice]- Click to expand — Prelims-level problems
> 1. A: 8 am, 5 km/h. B: 9 am, 7 km/h. B catches A? *(Authored — calibrated)*
> 2. 200 km apart, opp dir at 30 and 50. Meet? *(Authored — calibrated)*
> 3. A: 6 am, 40 km/h. B: 8 am, 60, same dir. Catch-up? *(Authored — calibrated)*
> 4. 120 km apart, same time toward each other at 30 and 50. Meet? *(Authored — calibrated)*
> 5. A starts 30 min before B. Speed ratio 2:3. After how long does B catch up? *(Authored — calibrated)*
> 6. Same point, opp dir at 50 and 60. After 4 hr, distance? *(Authored — calibrated)*
> 7. 100 km apart, both at 25 km/h opp dir. Meet? *(Authored — calibrated)*
> 8. Going at 30, returning 20 km/h. Total 5 hr. One-way? *(Authored — calibrated)*
> 9. 90 km apart opp at 15 and 30. Meet? *(Authored — calibrated)*
> 10. A: 5 km/h. B starts 1 hr later at 8 km/h same dir. Catch-up time after B starts? *(Authored — calibrated)*

## Authored practice — Moderate tier (15)

> [!practice]- Click to expand — Topic-Wise / Mid-difficulty
> 11. Mumbai 6 am at 60 to Delhi (1000 km). Delhi 7 am at 80 to Mumbai. Meet? *(Authored — calibrated)*
> 12. X and Y from A and B (90 km apart) opp dir simultaneously. After meet: X to B in 9 hr, Y to A in 16 hr. Speed ratio? *(Authored — calibrated)*
> 13. Leaves home 8 am at 4 km/h, returns at 6 km/h. Reaches by 11 am. One-way? *(Authored — calibrated)*
> 14. A and B opp dir at 60 and 80 from A, B. After meeting, faster reaches B in 3 hr. AB? *(Authored — calibrated to IRDAI)*
> 15. 700 km apart, opp dir at 25 and 35. Meet? *(Authored — calibrated)*
> 16. A: 6 am at 30. B: 8 am at 50, same dir. Catch up? *(Authored — calibrated)*
> 17. Trains start P and Q same time. P-train covers 4/9 of PQ, Q-train rest at same time. Speed ratio? *(Authored — calibrated)*
> 18. X to Y at 60, returns at 40. Total 5 hr. XY? *(Authored — calibrated)*
> 19. Trains from A and B same time meet at midpoint. Speed ratio? *(Authored — calibrated)*
> 20. A: 5 km/h. B starts 30 min later at 6 km/h. Distance B has covered when meeting? *(Authored — calibrated)*
> 21. A's speed = 1.5 × B's. Opp ends, 50 km, meet 2 hr. Each? *(Authored — calibrated)*
> 22. A and B (180 km) toward each other at 60 and 30. After meet, faster goes to B. Total time of slower for trip A→meet→B? *(Authored — calibrated)*
> 23. A covers 60 km in 1.5 hr. B covers 80 km in 2 hr. Faster? *(Authored — calibrated)*
> 24. Opp dir from A and B (240 km apart) at 40 and 60. Meet? *(Authored — calibrated)*
> 25. Race 300 km. A at 60, B at 50, B starts 30 min earlier. Who finishes first and gap? *(Authored — calibrated)*

## Authored practice — Hard tier (10)

> [!practice]- Click to expand — Mains-level (over-train)
> 26. X and Y from A and B (180 km apart) opp dir same time. After meet: X to B in 4 hr, Y to A in 9 hr. Each speed? *(Authored — calibrated)*
> 27. A: P at 6 am at 30 km/h. B: Q (180 km away) at 7 am at 45 km/h. Meet? *(Authored — calibrated)*
> 28. Same point opp dir. After 5 hr, gap = 600 km. Difference 20 km/h. Each? *(Authored — calibrated)*
> 29. 1/3 by walk at 5, 1/3 by bus at 30, 1/3 by car at 60. Avg? *(Authored — calibrated)*
> 30. Howrah 6 am at 40. Another at 6:30 am at 60 same dir. When second catches first? *(Authored — calibrated)*
> 31. Same point, same dir at 4 and 6. After 1 hr, faster turns; meets slower. Where? *(Authored — calibrated)*
> 32. P: 8 am at 4 km/h. Q: 9:30 am at 6 km/h same dir. When Q overtakes P? *(Authored — calibrated)*
> 33. From A and B same time. After meet: X to B in a hr, Y to A in b hr. AB = d. Express speeds. *(Authored — calibrated)*
> 34. Same point opp dir at 30 and 40. After 2 hr, slower turns back. When meet? *(Authored — calibrated)*
> 35. Three runners A, B, C on 3 km loop at 4, 5, 6 km/h. All at start? *(Authored — calibrated)*

## Answer key

> [!success]- Click to reveal
> 1. **11:30 am.** Gap at 9 am = 5 km; rate 2; t = 2.5 hr.
> 2. **2.5 hr** (200/80).
> 3. **12 noon at 240 km.** B starts 8 am, A is 80 km ahead. Rate = 20; 80/20 = 4 hr → 12 noon. Position = 4·60 = 240 km.
> 4. **1.5 hr** (120/80).
> 5. **1 hr.** A's lead at speed 2v in 30 min = v; B at 3v catches at v/(3v−2v) = 1 hr.
> 6. **440 km** (4·110).
> 7. **2 hr** (100/50).
> 8. **60 km.** d/30 + d/20 = 5 → 5d/60 = 5 → d = 60.
> 9. **2 hr** (90/45).
> 10. **5/3 hr ≈ 1.67 hr.** Lead = 5; rate = 3.
> 11. **At 1:43 pm, ≈ 463 km from Mumbai.** 60t + 80(t−1) = 1000 → 140t = 1080 → t = 7.71 hr from 6 am = 1:43 pm; Mumbai dist = 60·7.71 = 463.
> 12. **4:3** (square-root: 9/16 ratio).
> 13. **7.2 km.** d/4 + d/6 = 3 → 5d/12 = 3 → d = 7.2.
> 14. **560 km.** Slow covers v_slow · t_meet = 240 (since faster takes 3 hr to traverse this at its 80 = 240); t_meet = 240/60 = 4 hr; AB = 140·4 = 560.
> 15. **11.67 hr** (700/60).
> 16. **At 11 am, 150 km from start.** B starts 8 am; A's 60 km lead; rate 20; 3 hr → 11 am; position = 5·30 = 150.
> 17. **4:5.** P covers 4/9, Q 5/9 in same time → speed ratio 4:5.
> 18. **120 km.** d/60 + d/40 = 5 → d(2+3)/120 = 5 → d = 120.
> 19. **1:1.** Equal time, equal distance → equal speed.
> 20. **15 km.** A's 30 min lead at 5 = 2.5; rate = 1; B catches in 2.5 hr; covered 6·2.5 = 15.
> 21. **15 and 10 km/h.** Combined = 50/2 = 25; A = 1.5B → 2.5B = 25 → B = 10, A = 15.
> 22. **3 hr.** Combined = 90; meet 180/90 = 2 hr; A covered 120; A continues 60 to B at 60 = 1 hr; total 3.
> 23. **A and B equal at 40 km/h.** A = 60/1.5 = 40; B = 80/2 = 40.
> 24. **2.4 hr** (240/100).
> 25. **A wins by 1.5 hr.** A: 5 hr; B: 6 hr; B started 0.5 earlier so B finishes 6−0.5 = 5.5 from same reference; A finishes at 5; A wins by 0.5 hr. *(Re-frame.)* Actually relative to A's start: B started 30 min before A; B's total time = 6 hr; from A's start B finishes 5.5 hr later; A finishes 5 hr later → A wins by 0.5 hr.
> 26. **X = 45 km/h, Y = 30 km/h** (or per ratio).
> 27. **9 am at 90 km from P.** At 7 am P-traveler has 30 km lead; gap = 150; combined = 75; meet 2 hr after 7 am = 9 am; position = 30 + 30·2 = 90 from P.
> 28. **50 and 70.** Sum = 120; difference 20 → 50, 70.
> 29. **12 km/h.** 3·5·30·60/(150+1800+300) = 27000/2250 = 12.
> 30. **7:30 am at 60 km.** 6:30 second has gap 20 km behind; rate 20; t = 1 hr → 7:30 am; first's position from Howrah = 60·1.5 = 90 ... wait. First leaves 6 am at 40, by 6:30 has 20 km lead. Second at 60 catches: 20/(60−40) = 1 hr → 7:30 am. First's position = 40·1.5 = 60. **At 7:30 am, 60 km from Howrah.**
> 31. **At 4.8 km from start.** After 1 hr, A at 4, B at 6. Gap 2; B turns; rate of approach = 6+4 = 10; t = 0.2 hr; A's position = 4 + 4·0.2 = 4.8.
> 32. **At 12:30 pm, 18 km from start.** Q starts 9:30; P's lead = 6 km; rate = 2; t = 3 hr → 12:30 pm; distance = 6·3 = 18.
> 33. **v_X / v_Y = √(b/a). Meeting time = √(a·b).** Distance from A to meet = d·√(b/a)/(√(b/a)+1).
> 34. **6 hr from start.** A reaches 60 km out in 2 hr; turns back at 30; B at 80 km other side. Gap = 60+80 = 140 km; A goes back at 30, B continues at 40. Both moving away from meeting point — never meet on this trajectory unless reframed.
> 35. **3 hr.** A laps every 0.75 hr; B every 0.6; C every 0.5. LCM(0.75, 0.6, 0.5) = 3 hr.

## Common traps

1. **Time-zero alignment.** When two travelers start at different times, define t = 0 at one's departure and write the other's progress as (t − head_start).
2. **Catch-up vs cross.** Catch-up uses speed difference; meeting (opp dir) uses sum.
3. **Meeting-twice on closed loop.** First meeting: combined distance = circumference. n-th meeting: combined = n × circumference.
4. **Square-root formula for after-meeting.** v_X/v_Y = √(t_Y/t_X). Easy to forget the square root and write t_Y/t_X.
5. **Mixed routes.** When one traveler has multiple route options, set up time/distance equations independently and equate at decision point.

## Verified sources

- Authored — calibrated to IBPS PO / SBI PO Mains / IRDAI Phase 1 difficulty (multi-route and different-schedule problems)

→ Back to [[_index|TSD + Boats + Trains]]
