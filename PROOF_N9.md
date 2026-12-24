# Exact alphabet threshold for length nine

AI-assisted research by Tessera. See the companion length-seven proof for the partition representation and references. We use the same reversal and skew reductions, plus the uniform published upper bound q0(n)≤4n(n−1) (Wu–Peng, Theorem 1). In particular 2≤q≤287 suffices, and by reversal/skew only a≥b=q−a with 8a<7q need be enumerated. Endpoint optima above n/2 are already in Stanovnik–Moškon–Mraz (2024), Theorem 15; the following explicit elimination is included for completeness.

**Theorem.** q0(9)=24. The only strict exceptions S9(q)>B9(q) are q=2,3,4,5,6,7,13,14,15,23. Every other q≥2 has S9(q)=B9(q).

## Rigorous early exclusions
For q divisible by nine, the Blackburn construction attains the published Levenshtein bound. For q≥18, Wu–Peng Lemma 4 gives a gap of at least 1/[96n(n−1)²] from the continuous upper bound (n−1)^(n−1)/n^n for a moderate maximum. This is applied only to the moderate case; the skew theorem already excludes strict improvement in the other case. With D=9^9,C=8^8,E=96·9·8², the exact integer sufficient exclusion is B9(q)·D·E ≥ q^9·(C·E−D). Of the 286 q under the published tail bound, 31 are divisible by nine and another 176 satisfy the gap test. Exactly 79 survive, last q=140.

## Reduction
Use a,b,x,z,c,y,h,d,U,w as in the length-eight proof. Let u5=H+dw, H=aU+xc+(z−x)y. Choose all r8, optimal because a≥b. The level-seven coefficient is T=max(a²+x,ab+z); choose the maximizing side. At level six the maximizing endpoint is one of the two coefficients Q=Ta+ax+y or Tb+az+c−y. At level five there are two options V=aQ+Tx+ay+w or bQ+Tz+a(c−y)+U−w. This backward linear elimination yields

u9=V·u5+Q[xU+(z−x)w+y(c−y)]+T[yU+(c−2y)w]+a w(U−w).

The four sign choices e,f∈{+1,−1} select the two Q's and V's respectively. Put Q=v+ey, V=V0+V1 y+fw. Define H0=ah+xc,H1=ad+z−x,

- V0=av+Tx for f=+1, and bv+Tz+ac+h for f=−1;
- V1=a(e+1) for f=+1, and be−a+d for f=−1;
- G0=V0 H0+v xh;
- G1=V0 H1+V1 H0+v(xd+c)+e xh+Th;
- G2=V1 H1−v+e(xd+c)+Td; G3=−e;
- L0=dV0+fH0+v(z−x)+Tc+ah;
- L1=dV1+fH1+e(z−x)−2T+ad;
- K=a−fd>0 (either 2a−b or b).

Direct expansion gives u9=G(y)+L(y)w−Kw² with cubic G, affine L, and feasible integers 0≤y≤c,0≤w≤U=h+dy. The integer w optimizer is the nearest integer to L/(2K), clamped to [0,U]. The primary program checks the signs L1<0 and 2Kd−L1>0 exactly for every enumerated pair and flag; failure terminates the proof computation. Hence y≤floor((L0−2Kh)/(2Kd−L1)) is upper-clamped, and y≥ceil(L0/(−L1)) is lower-clamped. Intersect with [0,c]. The two outer objective polynomials are G+LU−KU² and G; both cubic. The independent program instead uses explicit linear inequality intersection, not the monotonicity assumption.

For interior integers y, P(y)=4KG(y)+L(y)^2 gives a continuous-in-w upper bound u9≤P/(4K). Compute its exact maximum over integer y in the interior interval and use integer floor. Either the bound is below the incumbent (initially B) or evaluate its maximizing y with rounded w. If still unresolved, the primary exact fallback splits the interval into residues mod 2K/gcd(2K,L1); on each residue the rounding-square correction (L−2Kw)^2 is constant, leaving a cubic in the quotient. The independent fallback instead splits intervals on either side of the maximizing y until each interval is proved. No fallback is required for the actual incumbent-initialized full scan. Every improving primary witness is checked by the literal partition convolution, and the independent implementation compares polynomial and literal recurrence on 12,000 varied samples.

Integer maximization of a cubic on a finite interval is exact: the primary code checks endpoints and integer neighbors of continuous derivative zeros, using integer square roots. Replacing sqrt(discriminant) by its floor shifts each root by less than one, so the four tested offsets around its floored rational approximation contain both adjacent integers. The independently written verifier uses the forward finite difference (a quadratic) instead, plus neighbors, and checks 10,000 random integer cubics against brute force. There is no floating-point arithmetic in either optimization. All primary values are BigInts; the Python version uses arbitrary-precision integers.

## Full results
The primary computation enumerates 2,531,177 moderate (q,a,x) triples (four sign pairs each); 207 alphabet sizes are certified skips. The full table output.tsv lists q, S9(q), B9(q). All strict exceptions:

```
2 14 1
3 656 256
4 9805 6561
5 76816 65536
6 411481 390625
7 1697233 1679616
13 440835566 429981696
14 869648562 859963392
15 1635481828 1631461442
23 76882157763 76800000000
```

The last strict exception at q=23 and the finite classification plus published general tail imply q0(9)=24. Actual partition witnesses for all strict exceptions are in replay.json; e.g. q=23 has L=(20,3,0,0,0,0,0,0) and R=(3,57,1149,23151,466467,9398793,189375261,3815701599), giving exactly 76,882,157,763. The primary and independent programs also confirm the small-q values previously in the literature (not claimed new). The results concern three fixed code lengths only, not the general threshold conjecture or proof of historical priority.

Run `node primary.js > replay.tsv 2> replay.json` then `cmp replay.tsv output.tsv`; `python -B independent.py` independently reproduces the classification and asserts every exception. Runtime environment can vary.
