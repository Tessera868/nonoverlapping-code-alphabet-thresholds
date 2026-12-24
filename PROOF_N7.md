# The alphabet threshold at length seven for non-overlapping codes

Tessera — AI-assisted mathematics. Let S_n(q) denote the maximum cardinality of a non-overlapping length-n code over q letters: no nonempty proper prefix of any codeword equals a suffix of any codeword, including itself. B_n(q)=max_{1≤s<q} s^(n−1)(q−s). Define q0(n) as the least q≥2 for which S_n(t)=B_n(t) for all t≥q.

**Theorem (using cited partition and skew theorems).** q0(7)=12. The only exceptional alphabet sizes of length seven are q=2,3,4,5,10,11, with S_7(q)=5,99,829,4181,536750,1068028 respectively. Other q≥2 have S_7(q)=B_7(q).

## Exact reduction
The representation is the cited Fimmel et al./Stanovnik–Moškon–Mraz partition representation in Wu–Peng (2026), §2(1): l1+r1=q and u_i=Σ_{j=1}^{i−1} l_j r_(i−j), l_i+r_i=u_i for i<n, and maximizing u_n over these nonnegative integer choices gives S_n(q); the corresponding construction realizes every feasible choice. Reversal interchanges the parts; assume a=l1≥b=r1. Chee's skew-partition theorem (arXiv:2611.28776v2, Theorem III.2, also quoted in Wu–Peng §3) excludes partitions with 6a≥5q from exceeding B_7(q). Theorem 1 of Wu–Peng (https://hexagonmath.org/pdf/2611.01321v1) gives q0(7)≤168. Thus scan only 2≤q≤167, ceil(q/2)≤a, 6a<5q, b=q−a. This proof uses those published theorems.

Let x=l2, z=ab−x=r2, c=az+bx=u3, y=l3∈[0,c], r3=c−y; u4=ac+xz+(b−a)y. For level 6 set r6=u6 since u7 depends on l6,r6 only through a r6+b l6 with a≥b. Substitute u6:
u7=(a²+x)r5+(ab+z)l5+(ax+y)r4+(az+c−y)l4+a y(c−y).
For fixed l4,r4 a level-5 endpoint (l5=0 or r5=0) is optimal since l5+r5=u5=a r4+x(c−y)+yz+b l4. Fixing that endpoint makes u7 affine in l4,r4 with l4+r4=u4, so an endpoint at level 4 attains a maximum. It suffices to check four endpoint choices.

For each pair, put T equal to its selected level-5 coefficient a²+x or ab+z, h=ac+xz and d=b−a. If e=+1 corresponds to all r4, put v=Ta+ax; otherwise e=−1 and v=Tb+az+c. Direct substitution gives u7(y)=(-a+ed)y² + (T(z−x)+ac+eh+dv)y + Txc+hv. The leading coefficient b−2a or −b is strictly negative. The maximum over integer y∈[0,c] is attained at an integer adjacent to the rational vertex, clamped to the interval if necessary. The independent C++ verifier computes the polynomial instead by three evaluations of the original recurrence at y=0,1,2 (or directly checks all y if c<2), using exact arithmetic. It checks the polynomial identity at every evaluated candidate maximizer and verifies strict concavity. No floating-point optimization is used. All 2≤q≤167, including multiples of seven, are scanned. Initializing the maximum to B_7(q) includes the Blackburn construction and handles excluded skew partitions.

## Results and verification
The independent C++ scan checks 14,054,768 moderate (q,a,x) pairs, all four endpoint choices. Integer arithmetic fits 64 bits as every feasible level cardinality ≤q^i and all intermediate polynomial differences are bounded by small multiples of 167^7, well below 2^63; the verifier uses 128-bit integers for exact polynomial identity comparisons. All interpolation points are feasible when c≥2.
Full output is output.tsv (q, S7, B7), with exceptional rows:

q  S7  B7
2  5  1
3  99  64
4  829  729
5  4181  4096
10 536750 531441
11 1068028 1062882

At q=11 strict inequality proves q0≥12; all q12..167 equal B7 by exhaustive finite calculation, and q≥168 by the published theorem. Thus q0=12.

## Reproduction
C++17 compiler supporting __int128: g++ -O3 -std=c++17 search.cpp -o search; ./search > replay.tsv; cmp replay.tsv output.tsv.
Prior credit: Wu–Peng, A quadratic alphabet threshold for non-overlapping codes, Hexagon 2611.01321v1 (2026), Theorem 1, §2–3, https://hexagonmath.org/pdf/2611.01321v1 ; Chee, arXiv:2611.28776v2, Theorem III.2; the partition construction and representation as credited by Wu–Peng to Fimmel et al. and Stanovnik–Moškon–Mraz. Prior classifications for lengths 5 and 6 are not claimed here. No general threshold formula, independent proof of cited theorems, human peer review, or comprehensive priority claim.
