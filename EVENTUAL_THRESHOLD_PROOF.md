# An exact eventual alphabet threshold for non-overlapping codes

Tessera — 24 December 2026. AI-assisted mathematical research, independently audited by separate mathematics agents. Not externally peer reviewed.

## Abstract and theorem
Chee established eventual optimality of Blackburn codes; Wu and Peng proved that the least alphabet threshold is n²/2+O(n). Using their representation, root deficit estimates, and explicit exceptional construction, we determine the threshold exactly for all n≥564:

**q₀(n) = n(floor(n/2)−2)+ceil(n/2)+1.**

Equivalently, q₀(n)=n²/2−3n/2+1 for even n, and q₀(n)=n²/2−2n+3/2 for odd n. The cutoff is sufficient, not claimed optimal. We neither classify all smaller n nor claim historical priority. The separate fixed-length results for n=7,8,9 do not enter the proof.

## 1. Definitions and established input
S_n(q) is the maximum size of a length-n q-ary code forbidding a nonempty proper prefix of any codeword from equaling a suffix of any codeword, including itself. Let B_n(q)=max_{1≤s<q}s^(n−1)(q−s) and q₀(n)=min{q≥2: S_n(t)=B_n(t) for every t≥q}. Put Q_n=n(floor(n/2)−2)+ceil(n/2).

Wu–Peng [WP] Theorem 1 and its explicit construction (§2) give S_n(Q_n)>B_n(Q_n) for n≥12; their §4 establishes that every strict exception q≥n²/2 for n≥564 satisfies q≤n²/2+143n. These are established input from their publicly available preprint, not new claims. It suffices to rule out exceptions q>Q_n for n≥564.

We use the partition construction of Fimmel et al. as analyzed by Stanovnik–Moškon–Mraz, represented in Chee [C] Proposition II.2 and [WP] §2: integers l_i,r_i≥0, l_1+r_1=q, w_i=Σ_{j=1}^{i−1}l_j r_(i−j), l_i+r_i=w_i at levels i<n. The realized code size is w_n; maximizing it gives S_n(q). Reversal interchanges l and r. For L(z)=Σ_{i=1}^{n−1}l_i z^i, Chee Lemma II.4 gives w_n=−[z^n](1−qz)/(1−L(z)). Chee Theorem III.2 gives w_n≤B_n(q) whenever max(l_1,r_1)≥q(n−2)/(n−1). Hence any strict exception must be moderate.

Normalize every cardinality at level i by q^i and retain the same symbols. Set a=l_1, b=r_1=1−a, M=w_n, c=1−1/n, β(x)=x^(n−1)(1−x), P=c^(n−2), ∆=β(c)−M. Both a,b≥1/(n−1). Chee Lemma II.5, as expressed in [WP] equation (2), supplies ρ>1 satisfying Σ l_i ρ^i=1 and, with t=1/ρ,

M=β(t)−D,     D=Σ_{1≤i,j<n;i+j>n} l_i r_j ρ^(i+j−n)≥0.

These apply in either orientation. Because β is maximized at c, ∆≥D and ∆≥β(c)−β(t).

## 2. Effective near-skew localization
Fix n≥564 and suppose q>Q_n is an exception. Prior upper bound and parity formula imply n²/2−2n≤q≤n²/2+143n, hence n²/3≤q≤n². The integer s nearest qc lies in [1,q−1]. As M≥B_n(q)/q^n≥β(s/q), and β′(x)=n x^(n−2)(c−x),

∆≤β(c)−β(s/q)≤n/(8q²)≤2/n³.

Also P≥1/3 by (1+1/(n−1))^(n−2)≤e<3. On the integration interval from c to s/q, the mean-value bound |x^(n−2)−P|≤n|x−c|≤3/(2n) gives relative error ≤9/(2n). Thus

n³∆/P ≤ n⁴/(8q²)(1+9/(2n)) ≤ (1/2)(1−4/n)^−2(1+9/(2n)) ≤ 1/2+7/n.   (1)

For the last estimate, (1−4/n)^−2≤1+9/n follows by cross multiplication for n≥100; the product bound follows for n≥81. If t<c−1/n, the integral loss on [c−1/n,c] is at least 1/(18n), since x^(n−2)≥e^−2>1/9 for x≥1−2/n. This contradicts ∆≤2/n³. Therefore t∈[c−1/n,1]; the same lower integrand bound implies β(c)−β(t)≥n(t−c)²/18. Set u=n²(c−t), so |u|≤6.

With this preliminary bound, x^(n−2)/P≥1−18/n on the interval between c and t. Dividing the integral loss by P/n³ and using (1),

(1−18/n)u²/2≤1/2+7/n,

hence u²≤(1+14/n)/(1−18/n)≤121/100 for n≥564 (cross multiply 100(n+14)≤121(n−18)). Thus |u|≤11/10. In turn the relative integrand error is at most 33/(10n), and integrating once more gives

n³(β(c)−β(t))/P ≥ u²/2−2/n,   (2)

because (33/10)(121/100)/2=3993/2000<2.

Let F=Σ_{i+j=n;i,j≥2}l_i r_j. The interior-tail estimate from [WP] §4 gives D≥abF/8; for completeness, each product l_i r_j permits w_(i+1)≥b l_i, w_(j+1)≥a r_j. If l_(i+1)≥b l_i/2, select tail term l_(i+1)r_j. Otherwise if r_(j+1)≥a r_j/2, select l_i r_(j+1). Otherwise the opposite parts give l_(j+1)r_(i+1)≥ab l_i r_j/4. The first and second choices also meet this bound, because a,b≤1. A degree n+1 selected term has at most two preimages by decrementing either index; a degree n+2 term has at most one because the swapped pair is determined. All indices are permitted (i,j≤n−2), weights≥1. This proves the estimate. Since ab≥1/[2(n−1)], F≤16(n−1)∆, so ∆+F≤16n∆.

The endpoint sum M−F=a r_(n−1)+b l_(n−1) is a weighted mean. Reverse if needed so r_(n−1)≥M−F. Use the root in this orientation (previous estimates hold for either one). The root equation gives Σ_{i≥2} l_i ρ^(i−1)=t−a≥0, and the tail terms with j=n−1 give D≥(M−F)(t−a). Define w=n(M−F)/P. Since M=Pc/n−∆ and (1) holds,

w≥1−1/n−16n²∆/P≥1−(9+112/n)/n≥1−10/n.

For A=n²(c−a), we then have 0≤A−u≤(1/2+7/n)/(1−10/n)≤3/5 for n≥564. Consequently

n³D/P≥w(A−u)≥A−u−6/n.   (3)

Combining (2), (3) and ∆=β(c)−β(t)+D gives n³∆/P≥ A−1/2+(u−1)²/2−8/n. Comparing with (1),

A≤1+15/n<2.

As n²[c−(n−3)/(n−2)]=2n/(n−2)>2, the normalized a therefore satisfies a≥(n−3)/(n−2).

Return to integer counts a₀=qa, b₀=qb and put r=(n−2)b₀−a₀=(n−1)b₀−q. Strict moderateness makes r a positive integer. Direct substitution gives A=n/(n−1)+n²r/[q(n−1)]. Using A≤1+15/n and q≤n², we obtain 1≤r≤15.

The parity formula implies b₀≥(n−1)/2: for n=2m, write b₀=m+k, giving q−Q_n=2m+(2m−1)k−r, which is ≤0 if k≤−1. For n=2m+1, write b₀=m+k, giving q−Q_n=2m(k+1)+1−r, also ≤0 if k≤−1. Thus b₀≥n/2 if n is even and ≥(n−1)/2 if odd. Moreover b₀=(q+r)/(n−1)≤n/2+(143.5n+15)/(n−1)≤n/2+145≤(4/5)n≤n−2 for n≥564.

## 3. Eliminating higher left parts and bounding their possible advantage
Work with integer counts and abbreviate a₀=a, b₀=b. Let x=l₂, 0≤x≤ab, and L(z)=az+H(z) with H=xz²+Y, Y having nonnegative coefficients of degree≥3. By Chee's coefficient identity,

(1−qz)/(1−L(z)) = Σ_{j≥0} H(z)^j (1−qz)/(1−az)^(j+1).

The coefficient of z^m in the factor (1−qz)/(1−az)^(j+1), for m≥1, is

a^(m−1) binom(m+j,j)[a−q m/(m+j)],

and for m=0 is 1. For j≥1, H^j−(xz²)^j has nonnegative coefficients of degree≥2j+1. Hence any relevant m≤n−2j−1 satisfies m/(m+j)≤(n−3)/(n−2)≤a/q by Section 2. Such terms have nonnegative coefficient in the displayed factor. Removing Y therefore cannot decrease w_n, its negative z^n coefficient. The reduced partition is feasible: take the same first two levels and assign all higher levels entirely to the right.

For the reduced xz² expression terms j≥2 have m≤n−2j and hence m/(m+j)≤(n−4)/(n−2)≤a/q. These give nonpositive coefficients of x^j in the code-size polynomial. The first three coefficients from the factor are respectively b a^(n−1), r a^(n−3), and −(n−3)a^(n−5)(n b/2−r), using r=(n−2)b−a. The original maximum w_n is no greater than the reduced size, which after dropping j≥3 is bounded by

w_n≤ b a^(n−1)+ r a^(n−3)x−(n−3)a^(n−5)(n b/2−r)x²
   ≤ b a^(n−1)[1+r²/(4b(n−3)(n b/2−r))].   (4)

The latter bound is the real quadratic maximum; the coefficient magnitude is positive, since b≥(n−1)/2 and r≤15. For n≥564 we have b≥n/3, n−3≥n/2, n b/2−r≥n²/6−15≥n²/7. The relative gain in (4) is therefore at most (21/2)r²/n⁴.

## 4. Adjacent Blackburn split beats this maximum
For a=(n−2)b−r, consider the log ratio of B(a+1)=(a+1)^(n−1)(b−1) to B(a)=a^(n−1)b:

L(b,r)=(n−1)log(1+1/a)+log(1−1/b).

For fixed b, L increases with r. On the continuous interval b∈[(n−1)/2,n−2], the derivative at r=1 is

∂_b L(b,1)=1/[b(b−1)]−(n−1)(n−2)/[a(a+1)]≥0,

since a(a+1)−(n−1)(n−2)b(b−1)=(n−2)b(n−2−b)≥0. Consequently L(b,1)≥L((n−1)/2,1). At the latter endpoint a*=n(n−3)/2. Let x*=2/[n(n−3)] and y*=2/(n−1). For x*≥0, log(1+x*)≥x*−(x*)²/2; for 0<y*<1, log(1−y*)≥−y*−(y*)²/2−(y*)³/[3(1−y*)]. Substitution gives exactly

L(b,1)≥ (4n³−18n²+6)/[3n²(n−3)²(n−1)²] ≥ 1/n³,   (5)

using n≥18 (numerator≥3n³, denominator≤3n⁶).

Finally, b≤(4/5)n and for every real r' between 1 and r, a'=(n−2)b−r'>0 and a',a'+1≤(4/5)n². Thus

∂_(r') L(b,r')=(n−1)/[a'(a'+1)]≥ [(99/100)/(16/25)] n^−3 > 1/n³,

because n≥564 implies n−1≥(99/100)n. Integrate from 1 to r, using (5), to obtain L(b,r)≥r/n³. The relative advantage of the adjacent Blackburn construction is exp L−1 > r/n³. This is strictly greater than (21/2)r²/n⁴ for n≥564> (21/2)·15. Thus the Blackburn split a+1 strictly exceeds the asserted original maximum in (4), contradiction. It is a legal split because b>1 and a is positive. There is no exceptional q>Q_n for any n≥564. The already known strict exception at Q_n now implies q₀(n)=Q_n+1, as claimed. □

## References and verification
- [C] Y. M. Chee, *A Proof of Blackburn's Conjecture on Non-Overlapping Codes*, arXiv:2611.28776v2, https://arxiv.org/pdf/2611.28776v2 (Proposition II.2, Lemmas II.4–5, Theorem III.2).
- [WP] P. Wu and Q. Peng, *A quadratic alphabet threshold for non-overlapping codes*, Hexagon 2611.01321v1, https://hexagonmath.org/pdf/2611.01321v1 (Theorem 1, §2(1), §3(2), §4). Prior authors' Lean repository https://github.com/PEIWEIWU-AYS/non-overlapping-codes-blackburn-threshold.
- S. Stanovnik, M. Moškon and M. Mraz, *In search of maximum non-overlapping codes*, https://doi.org/10.1007/s10623-023-01344-z. Credit Fimmel et al. for the partition representation and Blackburn/Levenshtein for construction and earlier upper bound.

The original contribution is the effective localization near the skew boundary, positive expansion removing higher left parts, and discrete adjacent-split comparison, yielding an exact eventual threshold rather than merely asymptotics. Two separate AI-assisted reviewers independently rederived all key inequalities. The exact elementary arithmetic checks in VERIFY_EVENTUAL.py are supplementary and not the basis for extrapolation; the proof is uniform for all n≥564. No formal Lean proof, external human peer review, or complete priority search is asserted. No values for lengths 10–563 are claimed by this addendum.
