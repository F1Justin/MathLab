# A 9,408-cell rational witness for the Erdős minimum-overlap constant

29 November 2026

There is an admissible step function giving the exact upper bound
$$
 C_{1b}\le
 \frac{179154668321010935597642661074399}{470400000000000000000000000000000}
 =0.38085601258718311138954647337244685\ldots .
$$
The starting function was **Leon's 9,408-cell EinsteinArena construction**, displayed at $0.3808560125897832$. The reduction here is about $2.6001\cdot 10^{-12}$. This comparison is to that identified public input. Leon supplied the shape and essentially all of its numerical performance. Haugland proved the correspondence with the discrete minimum-overlap problem. Price's lower certificate and the Fourier convex relaxations of White and of Kim and Pilanci concern the other side of the problem. [Leon's construction and the leaderboard](https://einsteinarena.com/problems/erdos-min-overlap) · [Haugland](https://arxiv.org/abs/1609.08000) · [White](https://arxiv.org/abs/2201.05704) · [Kim and Pilanci](https://arxiv.org/abs/2606.31182) · [Price's certificate](https://github.com/Leeham06972452/erdos-36-lower-bound)

Divide $[0,2]$ into $n=9408$ equal half-open cells. Set $f=a_i/D$ and $g=1-f$ on cell $i$ and extend both by zero outside $[0,2]$, with $D=10^{15}$. The certificate contains the integers $a_i$. They obey $0\le a_i\le D$ and $2\sum a_i=nD$, so $\int f=\int g=1$. At a displacement $2k/n$ the overlap in one orientation is
$$
 \frac{2}{nD^2}\sum_{i:\,0\le i,i+k<n}a_{i+k}(D-a_i).
$$
Between two grid displacements the overlap interpolates linearly, since every pair of cells has a triangular intersection-length function with grid breakpoints. Thus the largest of the $2n-1$ grid values bounds the overlap at every real translation. The unique maximizing integer lag for the displayed orientation is $-3304$.

The public source array of decimal heights had SHA-256 <code>d2688571229ec077e88acf34d85fbb2ec7150071b13439c5e86bc2ee2020a4c7</code> as served on 29 November. Its sum was $4704-62705199/10^{23}$. Adding that deficit to its first interior entry (zero-based index 1010) gives an exactly balanced reference with maximum $0.3808560125897832061037961132\ldots$ at lag $-2284$. The cited ledger documents earlier exact upper bounds, including Atris's $0.3808585503164\ldots$. [Source constructions and earlier independent replays](https://github.com/teorth/optimizationproblems/blob/main/constants/1b.md)

For discovery we linearized the almost-maximal grid overlaps in 48 randomly selected unsaturated heights at a time, imposed a zero-sum change and clipped the change in each coordinate to $10^{-7}$. The true quadratic overlaps determined acceptance. After 50 batches we rounded to denominator $10^{15}$ and restored the integer mass across interior entries. The final proof requires only the frozen heights. Run <code>python3 overlap.py</code> to check by packing the two coefficient lists as integers with limbs wider than $nD^2$. Their product gives every lag without carry. Running <code>python3 overlap.py --flint</code> also computes all coefficients separately in $\mathbb Z[x]$ using FLINT. Both verifiers were run and agree coefficient by coefficient. [Rational witness](overlap.json.gz) · [Verifier](overlap.py)
