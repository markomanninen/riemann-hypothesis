# Station 1 in the condensed edition, from a one-sided bound to the zeros

The formal text is a claimed proof of the Riemann hypothesis for Dirichlet L-functions, written
for the proof checker Lean. Its condensed edition of 25 November 2026 proves that no Dirichlet
L-function has a zero with real part above 1/2 from two inputs. One is an upper bound for a
remainder of a weighted sum over prime powers, which the section on the theorem `grh` states.
The other is a lemma that supplies a prime with a property of its own. This document follows
the passage through the Lean text, from the five theorems down to those two inputs, and derives
the formulas for the Dirichlet series, the transform and the residues on the way. It is the
reading for Part 4 of the video series. Part 3 of the series divides the proof into six parts
that it calls stations, and Part 4 deepens the first of them.

A language model, Claude, read the Lean text on 29 November 2026 at the commit 506a1650003 of
the main branch of the project's repository on GitHub, `leanprover-community/riemann-hypothesis`.
On 1 December 2026 it checked the reading against the commit 8babfc73ee3 of the same branch,
where five of the files read had changed, and the passages below describe the edition at that
commit. The changes are these:

- The lemma on the Dirichlet series of λ is now `LSeriesHasSum_lambdaKResidueClass` and says
  that the series converges absolutely.
- The formula for the transform, `integral_primeRemainder`, holds for real part of s above 1 in
  place of above 2.
- Three proofs take another route, those of `quadTwist_ne_one`, `integral_primeRemainder` and
  `ofReal_re_logDerivMean_one`.
- The main theorem of `PrimeNumberTheorem.lean` is now `eventually_abs_primeRemainder_exp_le_inv_pow`.

Lean was not run, so this reading does not confirm that Lean accepts the text at 8babfc73ee3.
No mathematician has checked this reading.

## What was read

| File of `src` | Lines | Read |
|---|---:|---|
| `Main.lean` | 26 | in full |
| `Statements.lean` | the four definitions | in full |
| `New/Main.lean` | 48 | in full |
| `New/Reduction/Zeros/Criterion.lean` | 119 | in full |
| `Lib/Analytic/Landau.lean` | 75 | in full |
| `New/Reduction/Zeros/PrimeError.lean` | 445 | in full |
| `Lib/Analytic/EntireLFunction.lean` | 253 | in full |
| `New/Reduction/OneSidedBound.lean` | 277 | the theorems `grh` and `eventually_primeRemainder_le_mul_rpow` in full, the rest by statement |
| `Lib/Analytic/QuadraticTwist.lean` | 765 | the opening comment and the statement of `exists_entireL_quadTwist_ne_zero` |
| `New/Reduction/Zeros/PrimeNumberTheorem.lean` | 207 | the opening comment |

## Words used here

- A character is a Dirichlet character ψ modulo a positive natural number q, and L(s, ψ) is its
  L-function. The number φ(q) is the number of characters modulo q.
- E_ψ is L(·, ψ) when ψ is not principal. When ψ is principal, E_ψ is the entire function that
  equals (s − 1)·L(s, ψ) away from s = 1 and takes the limit value at s = 1, where the factor
  removes the pole. The code calls it `entireL ψ`.
- The order of E_ψ at a point s is the multiplicity of s as a zero of E_ψ, and it is 0 where
  E_ψ does not vanish.
- No E_ψ vanishes at a point with real part at least 1, so E_ψ′/E_ψ is analytic there. The Lean text has the nonvanishing as `entireL_ne_zero` and the analyticity of E_ψ as
  `analyticAt_entireL`.
- d is a prime that does not divide q, with d ≡ 7 modulo 8. The computation of the poles uses
  the congruence only to know that d is odd. The lemma of the second station that chooses d
  takes as hypotheses an invertible residue class all of whose primes are ≡ 7 modulo 8 and
  prime to the modulus, and the condition β > 1/2 of the criterion.
- (n/d) is the Legendre symbol, which is 1 when n is a
  nonzero square modulo d, −1 when it is not a square, and 0 when d divides n.
- The twist of ψ is the character ψ·(·/d) modulo qd, which the code calls `quadTwist ψ d`.
- Λ(n) is the von Mangoldt function, which is log p when n is a power of a prime p and 0
  otherwise.

## The chain

`Main.lean` states five theorems. One is the theorem `grh` of `New/Reduction/OneSidedBound.lean`
under another name, and four are consequences of it. The steps are these, from the top down.

1. That the zeros in the strip 0 < re s < 1 lie on the line follows from no zeros to the right
   of the line.
2. No zeros to the right of the line follow, for the characters of one modulus q₀, from two
   inputs. The first is an upper bound for a remainder R(x) for all large x and for every prime
   d of one residue class modulo q₀. The second is a lemma of the second station, which
   supplies a prime d of that class whose twists have no zeros in a given box.
3. The step from the bound to the zeros is Landau's lemma, applied to the Laplace transform of
   the remainder.
4. The transform has a pole exactly where the L-functions of the modulus and their twists have
   different total orders of zeros, and the residue is that difference with a factor.

The sections below take the steps in the order 4, 3, 2, 1.

## The remainder and its Dirichlet series

Fix a modulus q and an odd prime d that does not divide q. The weight is

    λ(n) = Λ(n)·(1 − (n/d))   for n ≡ 1 modulo q,   and λ(n) = 0 otherwise.

The Legendre symbol is at most 1, so λ(n) ≥ 0 (`lambdaKResidueClass_nonneg`). The factor
1 − (n/d) is 0 when (n/d) = 1, 2 when (n/d) = −1 and 1 when d divides n. So λ(n) is 2Λ(n) on
the prime powers n ≡ 1 modulo q that are not squares modulo d, Λ(n) on the powers of d that
are ≡ 1 modulo q, and 0 elsewhere. The remainder is

    R_q(x) = Σ_{n ≤ x} λ(n)·(1/n − 1/x) − log x / φ(q) − c_q.

The constant c_q is defined below. The code calls R_q(x) `primeRemainder d q x`. The remainder,
the constant c_q and the function G_q below depend on d as well as on q, and the notation
leaves d out.

The Dirichlet series of λ is computed by two standard facts. The sum of ψ(n) over all
characters ψ modulo q is φ(q) when n ≡ 1 modulo q and 0 otherwise. The series of Λ(n)ψ(n)n^(−s)
is −L′/L(s, ψ) for real part above 1. For a principal ψ the definition of E_ψ gives
−L′/L = 1/(s − 1) − E_ψ′/E_ψ, and for every other character −L′/L = −E_ψ′/E_ψ. No twist is
principal, because d is odd and does not divide q (`quadTwist_ne_one`). For d = 2 the symbol
(·/2) would be the principal character modulo 2, so the oddness is needed. The proof of
`quadTwist_ne_one` uses that for an odd prime d the symbol (·/d) is a nontrivial character
modulo d and therefore has conductor d. Since d does not divide q, the twist has conductor d
times the conductor of ψ (`conductor_quadTwist`), which is at least 3, and a character with
conductor above 1 is not principal. Hence −L′/L = −E′/E for every twist. The first fact gives
λ(n) = (1/φ(q))·Σ_ψ Λ(n)ψ(n)(1 − (n/d)), and ψ(n)(n/d) is the value of the twist of ψ at n.
The second fact turns the series of each term into −L′/L(s, ψ) + L′/L(s, twist of ψ). Exactly
one ψ is principal, and it contributes the term 1/(s − 1). Summing over ψ therefore gives, for
real part above 1,

    Σ λ(n)·n^(−s) = (1/φ(q))·[ 1/(s − 1) + Σ_ψ ( E′/E of the twist of ψ − E′/E of ψ ) ].

The code writes this with the function

    G_q(s) = ( Σ_ψ ( E′/E of the twist of ψ − E′/E of ψ ) − 1 ) / φ(q),

which it calls `logDerivMean d q`, as

    Σ λ(n)·n^(−s) = s / (φ(q)·(s − 1)) + G_q(s).

The two forms agree because s/(s − 1) − 1 = 1/(s − 1). The lemma
`LSeriesHasSum_lambdaKResidueClass` states that the series converges absolutely to this value
for real part of s above 1. The constant of the remainder is c_q = re G_q(1), and G_q is
analytic at 1 because no E_ψ and no E of a twist vanishes there. The first item of the section
on poles shows that G_q(1) is real, so c_q = G_q(1).

## The Laplace transform of the remainder

In this document the transform of a function f(v) is the integral of f(v)·e^((1 − s)v) over v
from 0 to infinity, which is the Laplace transform at s − 1. The transform of the remainder is

    T(s) = ∫₀^∞ R_q(e^v)·e^((1 − s)v) dv,

and with x = e^v it is the integral of R_q(x)·x^(−s) over x from 1 to infinity.

The lemma `integral_primeRemainder` gives its value for real part of s above 1. Its proof
applies an identity of Tau Ceti, an outside Lean library on which the formal text depends. The
identity, `TauCeti.hasLaplace_normalized_riesz_remainder`, gives the transform of a first-order
Riesz mean Σ_{n ≤ x} a_n·(1 − n/x) less its main terms, and here a_n = λ(n)/n, since
λ(n)·(1/n − 1/x) = (λ(n)/n)·(1 − n/x). This reading did not open the file of that identity. The
derivation below reaches the same value by partial summation for real part of s above 1.

For k = 0 and k = 1 put

    S_k(y) = y^(−k) · Σ_{n ≤ y} λ(n)·n^(k − 1).

Then R_q(x) = S_0(x) − S_1(x) − log x/φ(q) − c_q. Since λ(n) ≤ 2Λ(n), Chebyshev's bound gives
S_0(e^v) = O(1 + v) and S_1(e^v) = O(1), so R_q(e^v) = O(1 + v), and every integral below
converges absolutely for real part of s above 1. The Lean text records only the weaker bound
that |R_q(e^v)| is at most a constant times e^v (`abs_primeRemainder_exp_le`). Write D(s) for
the Dirichlet series Σ λ(n)·n^(−s). Partial summation gives for each k and real part of s above 1

    D(s) = (s + k − 1) · ∫₀^∞ S_k(e^v)·e^((1 − s)v) dv.

So the transforms of v ↦ S_0(e^v) and v ↦ S_1(e^v) are D(s)/(s − 1) and D(s)/s. The term
log x/φ(q) is v/φ(q), the transform of v ↦ v is 1/(s − 1)², and the transform of v ↦ 1 is
1/(s − 1). So

    T(s) = D(s)·( 1/(s − 1) − 1/s ) − 1/(φ(q)(s − 1)²) − c_q/(s − 1).

The bracket is 1/(s(s − 1)). With D(s) = s/(φ(q)(s − 1)) + G_q(s) the first term is
1/(φ(q)(s − 1)²) + G_q(s)/(s(s − 1)), and the double pole cancels. What remains is

    T(s) = ( G_q(s)/s − c_q ) / (s − 1),

the formula of `integral_primeRemainder`. The subtraction of log x/φ(q) in the remainder is what
cancels the double pole.

## Where the transform has poles

The right side of the last formula is meromorphic in the whole plane, so it continues T(s). In
the half-plane of positive real part its poles can come from two places, the point s = 1 and
the poles of G_q. The third item below computes the residue.

- At s = 1 the numerator G_q(s)/s − c_q vanishes, so there is no pole. The reason is that
  G_q(1) is a real number, and since c_q is its real part, c_q = G_q(1). The lemma
  `ofReal_re_logDerivMean_one` states that G_q(1) is real, and its proof argues as follows. For
  real s above 1 the formula of `integral_primeRemainder` makes G_q(s)/s − c_q equal to
  (s − 1) times the transform of the real function R_q(e^v), so it is real there. The function
  is continuous at s = 1, so its value at 1 is the limit of real values from the right and is
  real. The same follows without the transform, since D(s) is real for real s above 1 and
  G_q(s) = D(s) − s/(φ(q)(s − 1)).
- At a point ρ other than 1 each function E_ψ′/E_ψ is analytic or has a simple pole, and its
  residue is the order of E_ψ at ρ. So G_q has at most a simple pole at ρ with residue (n′(ρ) − n(ρ))/φ(q), where n(ρ)
  is the sum of the orders of the E_ψ at ρ over all ψ modulo q and n′(ρ) is the same sum for the
  twists (`tendsto_sub_mul_logDerivMean`).
- The division by s(s − 1) turns that residue into

      r(ρ) = ( n(ρ) − n′(ρ) ) / ( φ(q)·ρ·(1 − ρ) )

  (`tendsto_logDerivMean_residue`, for ρ other than 0 and 1).

The lemma `isPolar_primeRemainder` collects this. The transform of R_q(e^v) continues to the
half-plane of positive real part with at most simple poles, no pole at 1, and the residue r(ρ)
at every other point ρ. A zero of an L-function modulo q raises the numerator n(ρ) − n′(ρ) and
a zero of a twist lowers it. For a real ρ between 0 and 1 the denominator is positive, so the
residue moves the same way.

## Landau's lemma

The lemma `IsPolar.landau` takes a function f(v) whose transform has such poles with residues
r, a number β > 0 and two hypotheses.

- f(v) ≤ A·e^((β − 1)v) for all large v, for some number A.
- At every real point σ > β the residue r(σ) has real part at least 0.

It concludes that r(ρ) = 0 at every ρ with real part above β, so the transform has no pole
there. Its own proof turns the first hypothesis into a bound almost everywhere on a half-line
and the second into a sign of the leading coefficient at real poles, and then calls the lemma
of Tau Ceti that the paragraphs below describe. The hypothesis on f is one-sided. It bounds f from above and says nothing about how far
below zero f may fall.

That lemma is
`TauCeti.hasLaplace_toMeromorphicNFOn_of_ae_le_exp`, in the file
`TauCeti/Analysis/LaplaceTransform/Meromorphic.lean` of that library. This reading saw that
file as a copy fetched from the library's repository at the pinned commit, with its statements
and an outline of its proofs, and did not compare the copy character by character. The file
names its sources as Landau 1905 for the theorem and Section 15.1 of Montgomery and Vaughan
for the one-sided form. Its argument has three layers.

1. The lemma itself is four lines. A second lemma of the file gives a choice of two cases.
   Either the transform has no pole to the right of β, or it has a rightmost real pole there
   whose residue has negative real part. The second hypothesis excludes the second case.
2. The second lemma compares f with its bound. The function A·e^((β − 1)v) − f(v) is
   nonnegative for large v, and its transform is A/(s − β) minus the transform of f. The
   function A/(s − β) is analytic to the right of β, so the two transforms have their poles to
   the right of β at the same points, with residues of opposite sign.
3. A third lemma is Landau's theorem for a function that is nonnegative for large v. Let σ₀ be
   the infimum of the real numbers t for which the transform converges for all s with real
   part above t. The transform is analytic to the right of σ₀. If the continued transform were
   analytic at σ₀ as well, a local form of the theorem, which the file cites as Theorem 5b of
   Chapter II of Widder's book and takes from another file of the library, would extend the
   convergence to the left of σ₀, against the choice of σ₀. So the continued transform has a
   pole at σ₀ unless σ₀ is the left edge of the half-plane. A further lemma says that the
   residue at that pole has positive real part.

Together the layers give the lemma. A pole of the transform of f to the right of β would give
a rightmost real pole with a negative residue, and the second hypothesis says that the
residues at real points are at least 0.

## The criterion

The theorem `sum_entireL_orders_eq_twisted_of_primeRemainder_le` applies the lemma to
f(v) = R_q(e^v), for a number β > 0. Suppose R_q(x) ≤ A·x^(β − 1) for all large x, which is the first hypothesis
with x = e^v. For a real σ between β and 1 the product σ(1 − σ) is positive, so the residue
r(σ) is at least 0 exactly when n′(σ) ≤ n(σ). For a real σ ≥ 1 both counts are 0, because no
E_ψ and no E of a twist vanishes for real part at least 1. So if n′(σ) ≤ n(σ) on the real
interval from β to 1, the lemma gives r(ρ) = 0 at every ρ with real part above β, and for ρ ≠ 1 that says
n(ρ) = n′(ρ). At ρ = 1 both counts are 0. A zero that an L-function and a twist share cancels
in the residue, so the theorem gives equality of the two counts and no more. The choice of d
below turns the equality into nonvanishing.

The criterion `LFunction_ne_zero_of_primeRemainder_le` removes the condition on the real
interval by a choice of d. Its hypotheses are a positive multiple q₀ of 8, a class d₀ modulo q₀ with
d₀ ≡ 7 modulo 8 and d₀ prime to q₀, a number β > 1/2, and for every prime d ≡ d₀ modulo q₀ a
number A with R_{q₀}(x) ≤ A·x^(β − 1) for all large x. Its conclusion is L(ρ, ψ) ≠ 0 for every
ψ modulo q₀ and every ρ ≠ 1 with real part above β. The proof has three moves.

1. It chooses a prime d of the class such that, for every ψ modulo q₀, the function E of the
   twist ψ·(·/d) has no zero in the box β ≤ re s, |im s| ≤ |im ρ|. The lemma `exists_entireL_quadTwist_ne_zero` says that such a d
   exists. This reading took it by statement, and it belongs to the second station.
2. In that box n′ = 0. The box contains the real interval from β to 1, so n′(σ) ≤ n(σ) holds
   there, and it contains ρ.
3. The theorem above gives n(ρ) = n′(ρ) = 0. A sum of orders is 0 only if every order is 0, so
   no E_ψ vanishes at ρ, and for ρ ≠ 1 that says L(ρ, ψ) ≠ 0.

The hypothesis has to hold for every prime d of the class, because the proof does not say in
advance which d it chooses. The number A may depend on d.

## The theorem `grh`

`grh` is the statement `DirichletLNonvanishingRightOfHalf` of `Statements.lean`. For every
positive modulus q, every character χ modulo q and every s with real part above 1/2, L(s, χ) ≠ 0,
except that nothing is said at s = 1 for the principal character. Its proof takes a point ρ
with real part above 1/2 and does the following.

- If ρ = 1, the claim is Dirichlet's theorem that L(1, χ) ≠ 0 for a nonprincipal χ.
- It picks β between 1/2 and re ρ.
- It puts q₀ = 18480·q and d₀ = 9240·q − 1. Then q₀ is a multiple of 8, d₀ ≡ 7 modulo 8 because
  9240·q is a multiple of 8, and d₀ is prime to q₀ because d₀ is odd and q₀ = 2(d₀ + 1).
- The theorem `eventually_primeRemainder_le_mul_rpow` supplies the bound of the criterion. For a
  positive multiple q₀ of 18480, every prime d ≡ q₀/2 − 1 modulo q₀ and every ε > 0 it says that
  R_{q₀}(y) ≤ (128·φ(q₀) + 32)·y^(−1/2 + ε) for all large y. With ε = β − 1/2 the exponent is
  β − 1.
- The criterion gives L(ρ, χ′) ≠ 0 for the character χ′ modulo q₀ that χ induces.
- L(s, χ′) is L(s, χ) times finitely many factors 1 − χ(p)p^(−s), so L(ρ, χ) ≠ 0.

The bound of `eventually_primeRemainder_le_mul_rpow` is where stations three to six enter. Its
proof calls `eventually_primeRemainder_natCast_le`, which those stations prove and which this
reading did not follow.

## From the half-plane to the line

`New/Main.lean` passes from `grh` to the zeros on the line. For a primitive χ the functional
equation sends a zero at s of L(·, χ) in the strip 0 < re s < 1 to a zero at 1 − s of the
L-function of the inverse character, and complex conjugation sends that to a zero at 1 minus the conjugate of s
for χ itself, whose real part is 1 − re s. A zero with real part below 1/2 would therefore give
a zero with real part above 1/2. A character χ that is not primitive is induced by a primitive character χ*, and its L-function
is L(s, χ*) times finitely many factors 1 − χ*(p)p^(−s), which do not vanish for real part
above 0. So χ has the same zeros in the strip as χ*. `zeros_on_line` states that every zero of L(·, χ) in the strip 0 < re s < 1 has
real part 1/2, for every character χ. Its proof calls lemmas of Tau Ceti on the reflection of
zeros, which this reading did not open, so the account of the functional equation, the conjugation and the factors is the standard
reasoning and no reading of those lemmas. `zeta_zeros_on_line` takes the character modulo 1,
whose L-function is the zeta function.

The five theorems of `Main.lean` are these. `LFunction_ne_zero_of_half_lt_re` is `grh`.
`LFunction_eq_zero_re` is `zeros_on_line` applied to `grh`, and
`LFunction_eq_zero_re_of_isPrimitive` is its case of primitive characters. `riemannHypothesis`
is `zeta_zeros_on_line` applied to `grh`, and `riemannZeta_eq_zero_re` restates it.

## What the Lean text says about the literature

Seven of the files read have a section Relation to the literature in their opening comment.
They say the following.

| File | What the section says |
|---|---|
| `New/Main.lean` | The passage from the half-plane to the line by the functional equation is a known result. |
| `Lib/Analytic/Landau.lean` | Landau's lemma is a known result, Lemma 15.1 of Montgomery and Vaughan 2007, after Widder 1941. |
| `New/Reduction/Zeros/PrimeError.lean` | The transform of a weighted prime sum in a residue class is computed by orthogonality of characters and partial summation, with Davenport's book as the source. |
| `New/Reduction/Zeros/Criterion.lean` | In the literature a one-sided bound for a weighted sum over primes ≡ 1 modulo q gives a zero-free half-plane if there are no real zeros. Here the hypotheses concern only the remainders, for all primes d of the class, and not the real zeros. Related work is Suzuki 2024, Montgomery and Vaughan 2007 and Landau 1905. |
| `Lib/Analytic/EntireLFunction.lean` | Known, with the sources of `Lib/Analytic/Landau.lean`. |
| `New/Reduction/Zeros/PrimeNumberTheorem.lean` | The prime number theorem in arithmetic progressions with an error term that saves every power of the logarithm is a known result, a case of the Siegel–Walfisz theorem, Corollary 11.19 of Montgomery and Vaughan 2007. The form here has a fixed modulus and the smoothed sum of this station. |
| `Lib/Analytic/QuadraticTwist.lean` | Zero density for quadratic twists by mean values over real characters is a known result, with Jutila 1975 and Heath-Brown 1995 as sources. The form here is a weak density bound for the twists of the characters of a fixed modulus, by a smoothed mean square of Jacobi symbol sums. The overview of the file adds that the proof needs only the Pólya–Vinogradov inequality where the literature uses the large sieve for real characters. |

None of these sections calls a result new, and the section of `Criterion.lean` does not call
its criterion known either. What is particular to
it is the form of the criterion. The twist enters the weight, the zeros of the twists enter the
residue with a minus sign, and the choice of d with a zero-free box for the twists takes the
place of a hypothesis on real zeros. The search of the literature in
[`../../novelty/SEARCH.md`](../../novelty/SEARCH.md) took the steps of the formal text as it
stood before 25 November and classed each as a known result, a known technique in a new place,
bookkeeping or without precedent found. This criterion first appears in the condensed edition
of 25 November, so the rows 2.1 to 2.3 of that search do not describe it, and the steps of this
station in the condensed edition are still to be classed.

## What stays unread

- The local form of Landau's theorem in Tau Ceti, the lemma on the sign of the residue, and
  the Tau Ceti lemmas on the reflection of zeros behind `zeros_on_line`. Tau Ceti is an
  outside library, pinned in `lakefile.toml` at its commit 2a9233e5. The file with the
  one-sided lemma was read as a fetched copy, as the section on Landau's lemma says.
- What the facts about E_ψ in `Lib/Analytic/EntireLFunction.lean` rest on. That file was read
  in full. Its proofs take from Mathlib that L(s, ψ) does not vanish for real part at least 1,
  that the L-functions are differentiable and that the series of Λ(n)ψ(n)n^(−s) is −L′/L, and
  they take from Tau Ceti that the logarithmic derivative of a meromorphic function has a
  simple pole with residue equal to the order. This reading opened neither library.
- The proof of `exists_entireL_quadTwist_ne_zero`, which is the second station.
- The proofs in `New/Reduction/Zeros/PrimeNumberTheorem.lean`. That file shows for an odd prime
  d prime to q that |R_q(y)| is at most (log y)^(−B) for all large y and every natural number B,
  which confirms that c_q is the constant term of the weighted count. Its main theorem, renamed
  on 1 December from `eventually_abs_primeRemainder_le`, is
  `eventually_abs_primeRemainder_exp_le_inv_pow`.
- The identity `TauCeti.hasLaplace_normalized_riesz_remainder`, on which the Lean proof of the
  formula for the transform rests. The derivation above checks the formula independently for
  real part of s above 1.
- Everything that `eventually_primeRemainder_natCast_le` rests on, which makes up stations 3 to 6.
