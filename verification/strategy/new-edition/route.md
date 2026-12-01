# The nine steps and the six stations in the condensed edition

Part 3 of the video series tells the route of the claimed proof in six stations, and the
commentary [`../README.md`](../README.md) divides the same route into nine steps. Both describe
the formal text of 24 November 2026. This document checks whether the nine steps and the six
stations still describe the condensed edition that replaced that text on 25 November. Its
verdict is that the frame holds and that the weight inside it has moved. All nine steps keep
their places in the order of the argument. Three of them reach their results by other
arguments, and the step of the lower bound, which Part 3 told in a few sentences, is now the
larger half of the formal text.

A language model, Claude, made the check on 29 November 2026 at the commit e4ff7a533c0 of
upstream main. It read the reading guide `GUIDE.md`, the first table of `INDEX.md`, the opening
comments of `New/Reduction/MainInequality.lean`, `New/Reduction/PrimeSums.lean`,
`New/Reduction/Data/Sizes.lean` and `New/Reduction/Data/Existence.lean`, the proofs of
`eventually_primeRemainder_natCast_le` and `grh`, and the reading of station 1 in
[`station-1.md`](station-1.md). It counted the files and lines of each folder from git. It used
the comparison [`new-edition-comparison.md`](../../review/strategy-route-check/new-edition-comparison.md)
of 27 and 28 November for the steps that this check did not read again. Lean was not run, and
no mathematician has checked this document.

## The argument of the condensed edition in one chain

The reading guide and the opening comment of the main inequality give the chain from the top
down.

1. The five theorems follow from `grh`, the statement that no Dirichlet L-function vanishes to
   the right of the line re s = 1/2.
2. `grh` follows from a one-sided bound for a remainder R(x) of a weighted sum over the prime
   powers of one residue class, for all large x and every prime d of one class, by Landau's
   lemma and a choice of d.
3. The one-sided bound follows at each large integer x from the inequality
   R(x) ≤ φ(q₀)·(log b)⁶/m + |R(x₁)| + log b·|R₁(x₁)| of `Data.primeRemainder_le`, where the data
   are built at x with m in [√x, 2√x] and log b at most 2x^ε. The prime number theorem makes the
   two terms at the second cut-off x₁ smaller than x^(−2), and the first term is at most a
   multiple of x^(−1/2 + 6ε).
4. That inequality follows from the main inequality `star_inequality`. One quantity, the
   logarithm of a covolume corrected by twice an index and divided by a dimension, lies between
   a lower bound and an upper bound. The main amount cancels between them, and what is left
   bounds m times the total remainder, which `totalRemainder_eq` expresses through R.
5. The upper bound comes from Theorems A and B. Theorem A says that a multiple of a projected
   Poincaré series has short lifts and small index, and Theorem B says that few translates span
   almost all of the target forms.
6. The lower bound is Theorem C, that covolume and twice the index are together at least about
   the main amount. It rests on a twist for each prime and on a height bound for a ratio of two
   determinants of chains of lifts.

## The nine steps

| Step | Short name in the commentary | In the condensed edition | Verdict |
|---:|---|---|---|
| 1 | Reduction of the five theorems to zero-freeness above 1/2 | `Main.lean` and `New/Main.lean`, read in full in `station-1.md` | holds |
| 2 | Landau argument from a bound x^θ on the prime sum `Gm` | a one-sided bound for all large x in place of a bound on windows, and Landau's lemma applied directly, read in full in `station-1.md` | holds with another argument |
| 3 | Host field that holds the kept characters, and a bound for the other characters | one prime d, chosen by a zero-density count so that the quadratic twists have no zero in a box, and the field E = K(ζ) over K = ℚ(√−d) with its a-places and b-places | the role holds, the content is new |
| 4 | Fourier inversion from the sum over characters to `ASK` | the total remainder expressed through R by a count of places (`totalRemainder_eq`, `sum_aPlaces_primeSum`) | holds with another argument |
| 5 | Upper and lower bound on the slope of one lattice | covolume and index of a twisted lattice between Theorem C and Theorems A and B, `star_inequality` | holds, with covolume and index in place of a slope |
| 6 | Chain of m kernels for the pairing of each word | the chain of m theta lifts from Y₀ to Y_m, with the ranks k + j(t + 1), and the composite lift glued in pairs | holds |
| 7 | Upper bound for one lift from interlacing weights and a hook product | the size of the composite lift through jets of theta functions and Stirling's formula, and its divisibility, which together give Theorem A | the role holds, the method is another |
| 8 | Lower bound from many maps into one lattice | Theorem C, the determinant of the chain with a twist for each prime, and Theorem B, a second moment that shows that translates span the target | the role holds, and the step is now two theorems |
| 9 | Window for m that keeps the error terms x/m and m near √x | m in [√x, 2√x] and the one term (log b)⁶/m | changed |

Step 9 is the one change that touches the account of the exponent one half. In the older text
two error terms of about x/m and about m met at m near √x. In the condensed edition only the
term (log b)⁶/m depends on m, and the data choose m as the least power of 2 above √x
(`exists_isLeast_two_pow_three_pow`). The bound improves with a larger m, so the exponent one
half comes from the reason that m is not taken larger.

A reading at the upstream commit f38b36337eb of 1 December 2026 found that reason in the
divisibility at the level N. The upper bound of Theorem A pays a loss at each prime p, and
`sum_allowedLoss_mul_log_le` in `New/UpperBound/Size/Estimates.lean` requires that these losses,
each weighted by log p, add up to at most the unit of loss f·a·(log b)³, where a = x·b. At the
level N the loss is 2·m·f·b (`allowedLoss`), because the lift loses at most m·f·b powers of N per
dimension of the source (`exists_colengthDvd_upIntegralForms_pow` in
`New/UpperBound/Divisibility/LocalDivisibility.lean`). The level itself grows with m. It is chosen
near N₋ = κ̄^m·(M·rd_E/2π)^(m−1)·b^(−15/2), so that log N cancels the excesses of the m lifts in the
main inequality, and `log_N_mem_Icc` gives m·log b ≤ log N ≤ 30·m·log b. The term of N is therefore
at most 60·m²·f·b·log b, and it has to stay below 4·f·x·b·(log b)²·log x₁. Both sides carry f and b,
so the condition is m² ≤ x·log b·log x₁/15. With log b near x^ε and log x₁ near x^(ε/6), m can be
at most about x^(1/2 + 7ε/12). The term (log b)⁶/m then gives at best the exponent −1/2 plus a
multiple of ε.

The exponent one half thus comes from a balance between two effects of m. The main inequality
divides the error by m, and the loss at the level N grows like m², because both the loss per
dimension and log N are proportional to m. The data take m as the least power of 2 above √x, and
the bound at N holds with a margin of a few powers of log b and log x₁. The lower end √x ≤ m is
also used elsewhere. `mul_rank_lt_two_pow` needs 2^s = m²² to exceed 2·l₀·(k·t + 1), which is
about x¹⁰, and m ≥ √x gives m²² ≥ x¹¹. That use fixes the exponent 22 and does not limit m from
above.

## The six stations

| Station of Part 3 | Steps | In the condensed edition | Verdict |
|---|---|---|---|
| 1, a statement about zeros with a window | 1, 2 | zeros from a one-sided bound, with no window | holds, the name changes |
| 2, an auxiliary field and two primes | 3 | one prime d with a zero-free box for the twists, and the CM field E built on d | holds as the station of the field, the content is new |
| 3, from characters to primes in classes | 4 | from the prime sums at the places of E to the remainder R of one class | holds |
| 4, one slope between two bounds | 5, 8 | one covolume with an index between Theorem C and Theorems A and B | holds as the frame, and its lower half is now the largest part of the text |
| 5, a chain of lifts | 6, 7 | the chain of m theta lifts, the composite lift and Theorem A | holds |
| 6, the exponent one half | 9 | m near √x and the term (log b)⁶/m | holds as the place of the exponent, the account changes |

## Where the weight lies

The folders of `src/New` follow the order of the argument. The table gives their size at the
commit e4ff7a533c0 and the station they belong to.

| Folder | Files | Lines | What it holds, by `GUIDE.md` | Station |
|---|---:|---:|---|---|
| `Reduction` | 17 | 6,001 | the zeros, the lattices, the data, the three theorems combined and the main inequality | 1, 2, 3, 4, 6 |
| `Derivatives` | 23 | 12,363 | derivatives of theta functions that count primes, the field, the formal group | 5 |
| `UpperBound` | 54 | 35,487 | the composite lift, the seesaw identity, divisibility and size | 5 |
| `Spanning` | 90 | 58,410 | the second moment and the spanning theorem, Theorem B | 4 |
| `Determinant` | 32 | 21,304 | the lower bound by the determinant | 4 |
| `OneLift` | 24 | 17,817 | the lower bound for one lift and Hecke values | 4 |
| `Congruences` | 55 | 35,158 | congruences, Galois representations and Selmer groups for the choice of twists | 4 |
| `Appendix` | 8 | 4,226 | discrete series with a large gap | 4 |

Theorems B and C hold 209 of the 303 files of these folders and about 137,000 of their 191,000
lines. Part 3 told them in its station 4 in three sentences, that the second condition is
derived with many further lattices of small dimension, that the maps nearly keep lengths in the
mean and that the images fill the first lattice evenly. The folder `Lib` holds a further 495
files of background results, which the reading guide classes as known.

## What this means for the series

- The six stations and their order stay a correct frame for the condensed edition, so Parts 4
  to 8 can keep the pictograms and the route map of Part 3.
- Stations 1, 2 and 6 need new words. Station 1 has no window, station 2 has one prime d and a
  CM field, and station 6 has m near √x with one term that depends on m.
- The plan of the parts in `docs/series_plan.md` of the riemann repository gives station 4 one
  part. In the condensed edition that station holds Theorems B and C, which are about seven
  tenths of the argument, so one part cannot give it without a gap.
