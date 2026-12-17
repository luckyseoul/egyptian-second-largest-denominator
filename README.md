# The second-largest denominator in an Egyptian fraction for 1

Research note, 16 December 2026 · [PDF](egyptian-second-largest-denominator.pdf) · [LaTeX source](egyptian-second-largest-denominator.tex)

DOI: [10.5281/zenodo.25310050](https://doi.org/10.5281/zenodo.25310050)

**Draft. The arguments have not been peer reviewed.**

## Credit

G. Martin proved in 2000 (*Acta Arithmetica* 95, "Denser Egyptian fractions") that all but finitely many integers occur as the second-largest denominator, and suggested that only 2 and 4 fail. G. Martin and Y. Shi stated this as Conjecture 5.1 (*Involve* 18, 2025) and checked it through 6000. The key counting step uses a subset-sum bound of M. DeVos, L. Goddyn, B. Mohar and R. Šámal, and explicit prime estimates of P. Dusart. This note completes their work by covering every d above 6000.

## The question in plain words

The number 1 can be written as a sum of different unit fractions in many ways, for example

1 = 1/2 + 1/4 + 1/5 + 1/20

Here the largest denominator is 20 and the second largest is 5. Which numbers can be the second-largest denominator?

![1 = 1/2 + 1/4 + 1/5 + 1/20, with 5 as the second-largest denominator](figures/fig1_example.png)

## What was found

- **The full answer.** The second-largest denominator can be 3 or any integer from 5 on, and nothing else. 2 and 4 are impossible for short reasons, and 3 comes from 1 = 1/2 + 1/3 + 1/6.
- **What is new.** Martin's theorem left an unknown finite set of exceptions, and the earlier check stopped at 6000. This note gives an explicit construction for every d above 6000, so with the table of 5,996 base cases the conjecture is settled.
- **How the construction works.** Even d reduces to d/2 by doubling every denominator and adding 1/2. For odd d it picks a largest denominator that is a multiple of d, chosen so that the leftover has only small prime-power factors, then fills the gap with short sums of reciprocals of divisors of one highly divisible number. The chances of four ways it can fail add up to at most 0.943, which is less than one, so a working choice always exists.
- **Other positions.** As Martin observed, splitting the largest term then gives the same answer for the third-largest, fourth-largest and every later position.

![What was known before and what this note adds](figures/fig2_ranges.png)

### How the argument runs

```mermaid
flowchart TD
  A["d from 5 to 6000"] --> B["explicit table of 5,996 rows<br/>(martin_shi_witnesses.csv)"]
  C["d above 6000"] --> D{"d even?"}
  D -->|"yes"| E["take the row for d/2,<br/>double every denominator, add 1/2"]
  D -->|"no"| F["choose the largest denominator c·d<br/>so the leftover has small prime powers"]
  F --> G["fill the leftover with short sums<br/>of divisors of one fixed number"]
  G --> H["four failure modes,<br/>each bounded (sieve + analysis)"]
```

## Files

| Path | Contents |
|---|---|
| `egyptian-second-largest-denominator.pdf` / `.tex` | the note |
| `figures/` | the two figures and `make_figures.py` |
| `scripts/martin_shi_witnesses.csv` | one row for each d from 5 to 6000: d, then the denominators in increasing order (no header) |
| `scripts/martin_shi_base.py` | regenerates and verifies the table |
| `scripts/verify.cpp`, `scripts/run.txt` | C++ check of the subset sums, prime lifts, harmonic bounds and the sieve, with its output |
| `scripts/proof.md` | longer write-up of the argument |
| `scripts/independent/` | separate checks written from the statements, with outputs |
| `CHANGES.md` | changes from the first draft |

## Running the checks

Python 3.10 or later and a C++17 compiler (OpenMP optional).

```
cd scripts
python3 martin_shi_base.py --verify martin_shi_witnesses.csv
g++ -std=c++17 -O3 -fopenmp verify.cpp -o verify && ./verify
python3 independent/egyptian_check.py
python3 independent/egyptian_finite_check.py martin_shi_witnesses.csv
```

## Cite

Nicholas Perry, *The second-largest denominator in an Egyptian fraction for 1*, research note, Zenodo, 2026. doi:[10.5281/zenodo.25310050](https://doi.org/10.5281/zenodo.25310050)
