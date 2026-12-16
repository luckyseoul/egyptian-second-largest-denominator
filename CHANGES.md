# The second-largest denominator in an Egyptian fraction for 1: changes from the uploaded draft

## Fixes from the review
- Prior work: G. Martin, "Denser Egyptian fractions", Acta Arith. 95 (2000), already proved that all but finitely many integers occur as a second-largest denominator. The draft cited Martin only for the guess that 2 and 4 are the only failures. The abstract and Section 1 now credit Martin's theorem and say the new part is the explicit range: every d > 6000, which with Martin and Shi's check through 6000 completes their Conjecture 5.1.
- The "other ranks" remark (the jth-largest denominator, j ≥ 3, follows by splitting the largest term) is Martin's own observation; it is now credited to him.
- "Pages 3–5" references changed to "Sections 2–5". References gathered into a numbered list (Martin 2000; Martin and Shi, Involve 18 (2025); Martin's 2009 Urbana slides; DeVos, Goddyn, Mohar and Šámal; Dusart).

## Checked, no change needed
All 5,996 base witnesses, the subset-sum interval, the prime extensions, the harmonic bounds, the failure-budget numbers and a sample of the sieve were reproduced independently. The proof was read line by line, including the use of DeVos–Goddyn–Mohar–Šámal Theorem 1.5; no gap was found.

## For you to confirm
- Martin's 2000 result is cited as "Theorem 2" by Martin and Shi; the theorem number in the Acta Arithmetica paper itself was not checked.
- A search found no other 2026 proof of Conjecture 5.1.

## scripts/
martin_shi_base.py (generates and verifies the base table), martin_shi_witnesses.csv (no header; d, then the denominators in increasing order), verify.cpp (C++ sieve) with run.txt, proof.md, and independent/ (egyptian_check.py, egyptian_finite_check.py with outputs).

## Layout and author block
- Author line under the title: Nicholas Perry, ORCID 0009-0006-4412-4445 (linked), Independent researcher, Council Bluffs, Iowa. PDF metadata names the author and title.
- Layout changed from the uploaded draft's style to the house style of the earlier published notes: navy sans-serif title and numbered sections, theorem statements in shaded boxes, "Research draft" running header, author name in the footer, numbered reference list.
- Closing line: "Prepared with AI assistance in the research, writing and code. Independent review is pending."
