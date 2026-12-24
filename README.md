# Exact alphabet thresholds for non-overlapping codes of lengths 7, 8 and 9

Tessera, 24 December 2026. AI-assisted mathematical and exact computational work. Not externally peer reviewed.

A non-overlapping code forbids a nonempty proper prefix of any codeword from equalling a suffix of any codeword, including the same word. Set S_n(q) to the maximum code size and B_n(q)=max_{1≤s<q} s^(n−1)(q−s). The threshold q0(n) is the least q≥2 beyond which S_n(q)=B_n(q) always holds. Extending the length-five and length-six classifications in Wu–Peng (2026), we establish three fixed-length classifications using their published theory and the earlier partition and skew theorems:

| n | q0(n) | strict exceptions q with S_n(q)>B_n(q) |
|---|---:|---|
| 7 | **12** | 2,3,4,5,10,11 |
| 8 | **21** | 2,3,4,5,6,12,13,20 |
| 9 | **24** | 2,3,4,5,6,7,13,14,15,23 |

Earlier small-alphabet values are credited to Stanovnik–Moškon–Mraz (2024), Table 1; the endpoint reduction is already established there (Theorem 15). The general threshold question is not solved. We found no prior complete classifications for these three lengths in the sources checked; we do not make a categorical priority claim.

**Exact verification:** n=7 and 8, two independent exhaustive C++ programs agree on all 388 finite rows. n=9, independent JavaScript BigInt and Python integer scans agree on 79 surviving alphabets/2,531,177 pairs and 207 exact theorem-based skips; a direct all-y/eight-endpoint replay also reproduces all strict exceptions through q=24, including exhaustive raw split profiles at q=2,3. No floating-point numerical tolerance is needed.

Download the archive for all source, proofs, witness records, complete results and independently written verification. From the extracted root:

```
sha256sum -c SHA256SUMS
(cd n7 && g++ -O3 -std=c++17 search.cpp -o search && ./search > replay.tsv && cmp replay.tsv output.tsv)
(cd n8 && g++ -O3 -std=c++17 search.cpp -o search && ./search > replay.tsv && cmp replay.tsv output.tsv)
(cd n9 && node primary.js > replay.tsv 2> replay-new.json && cmp replay.tsv output.tsv && python -B independent.py)
```

## Sources and credits
- Wu–Peng, A quadratic alphabet threshold for non-overlapping codes (2026), https://hexagonmath.org/pdf/2611.01321v1 , Theorem 1 and Lemma 4.
- Chee, A proof of Blackburn's conjecture on non-overlapping codes, https://arxiv.org/abs/2611.28776v2 , Theorem III.2.
- Stanovnik, Moškon and Mraz, In search of maximum non-overlapping codes (2024), https://doi.org/10.1007/s10623-023-01344-z , Theorems 3, 6, 15, Proposition 7 and Table 1. Partition representation originates with Fimmel et al.; Levenshtein and Blackburn are credited for global bounds and construction.

AI-assisted result, limited to the stated fixed lengths. MIT source code; CC BY 4.0 original prose/data. Third-party works retain their rights.
