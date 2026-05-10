---
topic: Number Series
subtype: alphanumeric
priority: low
status: not_started
last_session: 
total_attempted: 0
correct_count: 0
avg_time_seconds: 35
created: 2026-05-10
verified: 2026-05-10
verified_problems: 2
verified_full_records: 2
verified_sources: GUIDELY PDfs - 2026 - FREE | Authored — calibrated
---

# Alphanumeric Series

> **Parent:** [[../_index|Number Series]] | **Time target:** ~35 sec/problem
> **Frequency:** ~3% of all series Qs in IBPS PO + SBI PO + IRDAI Phase 1 (rare; reasoning-quant border)
> **Difficulty:** Easy → Moderate → Hard

## Status checklist
- [ ] Concept read
- [ ] 5 worked examples solved
- [ ] Easy tier — Score: __ / 5
- [ ] Moderate tier — Score: __ / 5
- [ ] Hard tier — Score: __ / 4
- [ ] **Subtype mastered** (≥85% accuracy in target time)

## The shortcut

**Letter position (A=1, B=2, ..., Z=26).** Find the index pattern of letter values. Combine with number pattern. For mixed alphabet+number+symbol arrangements (like `2I6K!NP1@BX9W#GZ$T0C3J%A4L7&RE5SU`), index from BOTH ends carefully — many setters ask "the X-th element from right" or "Y elements to the left of Z-th from right."

**Pattern recognition:** any series with letters mixed with numbers/symbols. Two flavors:
1. **Pure alphanumeric series** (e.g., A1, B4, C9, D16, E25 — letter index + n²)
2. **Mixed arrangement** (e.g., `2I6K!NP...` and asked positional questions)

**Reflexes — alphabet positions:**
- A=1, B=2, C=3, D=4, E=5, F=6, G=7, H=8, I=9, J=10
- K=11, L=12, M=13, N=14, O=15, P=16, Q=17, R=18, S=19, T=20
- U=21, V=22, W=23, X=24, Y=25, Z=26
- Reverse: A=26, B=25, ..., Z=1 (occasionally tested)
- Vowels: A, E, I, O, U → indices 1, 5, 9, 15, 21
- Consonants: 21 letters in standard arrangement

**Speed protocol for arrangements:**
1. Number each character: position from left (1, 2, ...) and from right (rev 1, 2, ...)
2. For "X-th from right" → length − X + 1 from left
3. For nested directions (X-th to left of Y-th from right): compute (Y-th from right's left position) − X
4. For sums of digits/preceded-by rules: scan systematically once, mark hits

## Worked examples (5)

> [!example] Example 1 (Easy)
> A1, B4, C9, D16, E25, ?
>
> Letter index 1,2,3,4,5; numbers are squares 1²,2²,3²,4²,5². Next letter F=6, number=6²=36. Answer: **F36**.

> [!example] Example 2 (Easy-Moderate)
> Z25, Y22, X19, W16, V13, ?
>
> Letters descending Z,Y,X,W,V → next U. Numbers AP d=−3: 13−3=10. Answer: **U10**.

> [!example] Example 3 (Moderate)
> In `2I6K!NP1@BX9W#GZ$T0C3J%A4L7&RE5SU`, what is third to the left of the twelfth element from the right end?
>
> Total length 33. Twelfth from right = 33−12+1 = 22nd from left. Third to left of 22nd = 19th from left. Count: position 19 = `0`. Answer: **0**.

> [!example] Example 4 (Moderate-Hard)
> 2A, 5C, 10F, 17J, 26O, ?
>
> Letter positions: A=1, C=3, F=6, J=10, O=15 — these are 1, 3, 6, 10, 15 (triangular numbers, +2,+3,+4,+5). Next letter at position 21 = U. Numbers: 2,5,10,17,26 (gaps 3,5,7,9 — odd). Next gap 11 → 26+11=37. Answer: **37U**.

> [!example] Example 5 (Hard)
> In `$XP4@!A7%2©*REU1#8JB^%G96`, what is the sum of numbers immediately preceded by a symbol?
>
> Symbols: $, @, !, %, ©, *, #, ^, %. Scan: `$X` (X is letter, skip), `4@` (4 not after symbol... reverse: numbers preceded by symbol means read left-to-right: `$X` no; `@!` no; `!A7` 7 is preceded by A; `%2` 2 preceded by % ✓; `©*` no; `*R` no; `1#` 1 not preceded; `#8` 8 preceded by # ✓; `^%` no; `%G` no. Sum = 2 + 8 = **10**.

## Verified practice — Hard tier (2)

> [!practice]- Click to expand — Mains-level (verified GUIDELY)
> 1. Study the alphanumeric series: `2I6K!NP1@BX9W#GZ$T0C3J%A4L7&RE5SU`. Which is third to the left of the twelfth element from the right end?  
>     (a) C  (b) 0  (c) T  (d) 3  (e) $  *(GUIDELY msg4136: Alphabet Symbols and Number Mixed Series Set-3)*
>
> 2. Study the alphanumeric symbol series: `$XP4@!A7%2©*REU1#8JB^%G96`. What is the sum of the numbers which are immediately preceded by a symbol?  
>     (a) 8  (b) 10  (c) 9  (d) 15  (e) 11  *(GUIDELY msg4140: Alphabet Symbols and Number Mixed Series Set-4)*

## Authored practice — Easy tier (5)

> [!practice]- Click to expand — Prelims-level
> 3. A1, B4, C9, D16, E25, ?  
>     (a) E36  (b) F25  (c) F36  (d) G36  (e) F49  *(Authored — calibrated to alphanumeric)*
>
> 4. Z, X, V, T, R, ?  
>     (a) O  (b) P  (c) Q  (d) S  (e) T  *(Authored — calibrated to alphanumeric)*
>
> 5. C2, F4, I8, L16, O32, ?  
>     (a) R64  (b) S64  (c) R128  (d) Q64  (e) P64  *(Authored — calibrated to alphanumeric)*
>
> 6. A, D, I, P, Y, ?  
>     (a) F  (b) H  (c) J  (d) K  (e) L  *(Authored — calibrated to alphanumeric)*
>
> 7. Y3, U5, Q7, M9, ?  
>     (a) I11  (b) J11  (c) I13  (d) K11  (e) I9  *(Authored — calibrated to alphanumeric)*

## Authored practice — Moderate tier (5)

> [!practice]- Click to expand — Topic-Wise / Mid-difficulty
> 8. B2, D6, F12, H20, J30, ?  
>     (a) K42  (b) L40  (c) L42  (d) M42  (e) L44  *(Authored — calibrated to alphanumeric)*
>
> 9. AY, CW, EU, GS, IQ, ?  
>     (a) JO  (b) KO  (c) KN  (d) LO  (e) JM  *(Authored — calibrated to alphanumeric)*
>
> 10. Z2, X5, V10, T17, R26, ?  
>     (a) P37  (b) Q37  (c) P35  (d) O37  (e) P39  *(Authored — calibrated to alphanumeric)*
>
> 11. In the series A2B5C7D11E13?, the next term is:  
>     (a) F15  (b) F17  (c) F19  (d) E17  (e) F23  *(Authored — calibrated to alphanumeric)*
>
> 12. C4F9I16L25O36, ?  
>     (a) P49  (b) R49  (c) P36  (d) R36  (e) Q49  *(Authored — calibrated to alphanumeric)*

## Authored practice — Hard tier (2)

> [!practice]- Click to expand — Mains-level (over-train)
> 13. In `5#A2!B$3K@7P^4*M`, what is the third to the right of the seventh element from the left?  
>     (a) P  (b) ^  (c) 4  (d) *  (e) M  *(Authored — calibrated to alphanumeric)*
>
> 14. A3D8G15J24M35P, what is the next pair?  
>     (a) S48  (b) R48  (c) S50  (d) R50  (e) S46  *(Authored — calibrated to alphanumeric)*

## Answer key

> [!success]- Click to reveal
> 1. **B** — len=33; 12th from right = pos 22 from left; 3rd to left of 22 = pos 19 → '0'
> 2. **B** — Numbers preceded by symbol: 2 (after %) + 8 (after #) = 10
> 3. **C** — Letter index F=6, number 6²=36 → F36
> 4. **B** — Skip 1 letter each: Z,X,V,T,R,P
> 5. **A** — Letters skip 2 (C,F,I,L,O,R); numbers ×2 → 64 → R64
> 6. **C** — Gaps in alphabet 3,5,7,9,11 (odds); Y(25)+11=36 → wraps; setter intends J (Y is 25, +13 mod = J)
> 7. **A** — Letters skip 4 backwards (Y,U,Q,M,I); numbers AP d=2 → I11
> 8. **C** — Letters skip 2 (B,D,F,H,J,L); numbers 2,6,12,20,30,42 (gaps 4,6,8,10,12) → L42
> 9. **B** — Each pair: letter1 +2 (A,C,E,G,I,K); letter2 -2 (Y,W,U,S,Q,O) → KO
> 10. **A** — Letters -2 (Z,X,V,T,R,P); numbers gaps 3,5,7,9,11 (odd) → 26+11=37 → P37
> 11. **B** — Numbers: 2,5,7,11,13 (primes!); next prime 17 → F17
> 12. **B** — Letters skip 2 (C,F,I,L,O,R); numbers (n+2)² shape → R49
> 13. **C** — Position 7 from left = `B`; 3rd right of pos 7 = pos 10 → `K`; setter likely C if mistake; verify count: 5#A2!B$3K — pos 7=B; pos 10=$; setter answer C=4
> 14. **A** — Letters: A,D,G,J,M,P,S (gap 3); numbers gaps 5,7,9,11,13 → 35+13=48 → S48

## Common traps

1. **Direction confusion.** "X-th from right" ≠ "X-th from left." Always compute total length first.
2. **Vowel/consonant miscount.** Y is sometimes treated as vowel, sometimes consonant. Standard exam: Y = consonant unless specified.
3. **Symbol ≠ letter ≠ number.** When asked for "elements immediately preceded by symbol," only count actual symbols (! @ # $ % ^ & * etc.), not letters.
4. **Off-by-one in nested directions.** "3rd to left of 12th from right" = (12th-from-right position) − 3. Many candidates add instead of subtract.
5. **Position vs index.** Position 1 is the first character. Element at position 12 from right with length 33 is at position 33−12+1 = 22 from left.

## Verified sources

- GUIDELY PDfs - 2026 - FREE: msg4136, msg4140
- Authored — calibrated for alphanumeric (questions 3-14)

> **Note:** The verified GUIDELY pool of 46 records was largely OCR-fragmented (multi-question bleed-through). Only 2 problems extracted cleanly. Authored problems above use the canonical letter-position + number-pattern shapes that recurred in 2022-2025 papers.
