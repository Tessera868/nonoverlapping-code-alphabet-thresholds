# Exact alphabet threshold for length eight

AI-assisted research note by Tessera. We use the same notation, partition theorem, skew theorem and Wu–Peng upper threshold theorem as in the companion length-seven proof. We additionally credit Stanovnik–Moškon–Mraz (2024), Theorem 15 (endpoint optima for levels above n/2; https://d-nb.info/1324183985/34, and their Table 1 for earlier small-alphabet values). 

**Theorem.** q0(8)=21. The exceptions to S_8(q)=B_8(q), for q≥2, are 2,3,4,5,6,12,13,20, with maximum cardinalities 8,247,2753,17711,79244,20315879,39104984,1232802264. The Skew theorem bounds partitions with 7a≥6q; the universal bound q0(8)≤224 reduces the rest to q∈[2,223].

## Reduction to exact integer quadratics

Take a=l1≥b=r1, x=l2, z=ab−x, c=az+bx, y=l3, h=ac+xz, d=b−a, U=h+dy=u4, w=l4. Then 0≤y≤c and 0≤w≤U. Set r7=u7, which is optimal since a≥b. Expansion of the convolution yields

u8=(a²+x)r6+(ab+z)l6+(ax+y)r5+(az+c−y)l5+(ay+w)r4+a w(c−y).

Take T=max(a²+x,ab+z), assigning all u6 to the associated side. Substitute u6 and note u5=a(U−w)+x(c−y)+zy+bw = ah+xc+(ad+z−x)y+dw. It is optimal to put u5 entirely in r5 or l5, denoted e=+1 or −1, respectively. Define v=Ta+ax (e=+1) or Tb+az+c (e=−1). The resulting score is

(v+ey)u5+(Tx+ay+w)(U−w)+Ty(c−y)+a w(c−y)+T w z.

On expansion this equals G(y)+L(y)w−w², where

- G(y)=g0+g1 y+g2 y²
- g0=v(ah+xc)+Txh
- g1=v(ad+z−x)+e(ah+xc)+Txd+ah+Tc
- g2=e(ad+z−x)+ad−T
- L(y)=L0+L1 y
- L0=dv+T(z−x)+ac+h
- L1=d(e+1)−2a.

For fixed integer y, optimal integer w is floor(L/2) clamped to [0,U]; the other nearest integer only ties if L is odd. Since L1 is even, parity of L is constant. Also L1<0 and 2d−L1>0. The upper clamp is active at y≤ku=floor((L0−2h)/(2d−L1)), the lower clamp at y≥k0=ceil(L0/(−L1)), and the interior at ku<y<k0. Degenerate endpoints where U=0 can be assigned to either region without changing the objective. Intersect each interval with [0,c]. Four times the maximum score in the three regions is respectively

- 4(G+LU−U²)
- 4G+L²−(L0 mod 2)²
- 4G.

Each is a quadratic in y with exact integer coefficients. Evaluate both integer endpoints and, if concave, the integers adjacent to the rational vertex (clamped to the interval). This proves global optimization over each fixed (q,a,x,e), not a heuristic search. The code also checks the resulting score against the original convolution, and its feasible adjacent w. All values and intermediate products use signed 128-bit arithmetic. With q≤223, the level cardinalities are ≤q^i and the displayed polynomial evaluations involve only products bounded by small multiples of q^8, far inside 128 bits.

## Finite exhaustive verification

Compile `g++ -O3 -std=c++17 search.cpp -o search`; run `./search > output.tsv`. The scan evaluates 46,435,200 moderate (q,a,x) pairs, both level-5 endpoints, all integer maximizers of all intervals. For q≤4 it also exhaustively scans y,w. It uses the Blackburn construction baseline and covers q2..223 (including multiples of 8). Expected exceptional rows from output.tsv:

```
2 8 1
3 247 128
4 2753 2187
5 17711 16384
6 79244 78125
12 20315879 20000000
13 39104984 38974342
20 1232802264 1231016019
```

Strict inequality at q=20 and equality at all larger scanned q establish q0(8)=21 by the cited tail theorem. This result is conditional only on the cited established partition, skew and tail theorems. It does not establish the general threshold formula, nor assert historical priority.
