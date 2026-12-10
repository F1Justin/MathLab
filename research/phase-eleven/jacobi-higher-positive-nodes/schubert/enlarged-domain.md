# Enlarging the normalized Jacobi certificate domain

The [mean first-cut debit](../../jacobi-first-cut-mean/schubert/first-cut-mean.md) holds whenever $c\ge13$ and $0<h\le1/10$. Its derivation compares the first two derivatives of the exact and surrogate triangle before taking divided differences. The earlier uniform bound $20h^4$ was restricted to $c\le26$. The implementation adds the old integer debit of $20h^4$ back exactly before it inserts the rounded position-dependent debit. This identity uses the old debit as a polynomial.

The same position-dependent checker is valid for $13\le c<39$. It uses a degree-224 Taylor polynomial for the Bessel factor and the same interpolation degrees $9,12,9$ in first cut, angle and terminal cut. The three interpolation errors and the Bessel approximation fit within the original additive allowance $1.1\cdot10^{-6}$.

## Error at polynomial samples

The terminal band extends at most one below the last physical $Y=c-z$ boundary and the first-cut tile extends at most $1/4$ past its admitted endpoint. At real angular samples $0\le h\le1/10$, the first-cut divided differences use convex combinations of $-h,0,X$ or $ah,X$, with $a\le2$. The other arguments are $s+3h/2$ and its shifts by at most $2h$, $t-s+3h/2$, and $\xi^*-t$. Here $s$ lies between the first-cut knots, $t$ lies between $s$ and $Y$, and $|\xi^*-c|<.001$. These arguments and the one used to evaluate the drift all have absolute value below 41. When $s>Y$, the integration segment is traversed in the reverse direction.

Differentiation through order fourteen of the semicircle integral for $g(x)=2J_1(x)/x$ gives derivative bound one. Taylor's theorem for each such derivative on this domain therefore gives the uniform remainder
$$
 \eta=\frac{41^{211}}{211!}<10^{-58}.
$$
The ordinary forward factors before lattice differentiation are the action of $1+h^2(7+\partial_x^2)/24$. Its coefficient sum has absolute bound two. The nonzero marked angular samples have $1/\sin h<121$. The three marked combinations, their shifts and the reflected factors hence have bound $600$ per derivative, with change bounded by $600\eta$, throughout all derivative orders they use. At $h=0$ the marked kernel is evaluated by the corresponding Bessel derivative. Expanding a product of at most three factors with at most fourteen differentiations uses at most $3^{14}$ Leibniz terms. The sampled row uses fewer than $100$ such product expressions after expanding the lattice factors and the diagonal and boundary operations. Integrating over segments of length at most 41 and taking the simplex averages gives total error bounded by $10^{22}\eta$ in the needed jets. Multiplying by the terminal weight and two interpolation norms from the [earlier checker](../../jacobi-first-cut-normalization/schubert/normalized-node-transfer.md) leaves an error below $10^{-28}$.

## Interpolation allowances

The bound for the tenth terminal derivative remains $4.5(1.002)^2 2^9$. It uses only the mass of the Fourier measure and the local upper endpoint of the row integral, so it is independent of the length of the row. Its unit-width Hermite error is less than $6.3\cdot10^{-7}$.

On the complex angle unit circle, $|\operatorname{Im}s|\le2$ and $|Y-s|<42$ for the row integral. The same measure and multiplier arguments as before bound the zeroth normalized terminal jet by
$$
 900\{(7/3)^2(42.5)e^8+(7/3)(5/6)e^4\}<6.3\cdot10^8.
$$
The positive-order jets through order four stay below $2.2\cdot10^6$. The Hermite coefficients consequently remain below $5\cdot10^9$ on the unit circle. The earlier angle contour error is still less than $2.5\cdot10^{-9}$.

For the real first-cut derivative of order ten, use the earlier row derivative inequality $2^k|Y-s|+k2^{k-1}$ for $k=10,11$. The domains give $|Y-s|<41$. The zeroth normalized terminal jet thus costs less than $220000$ after the first-cut derivative, allowing for the lattice and diagonal terms and the mass $1/2$ of the empty-mask simplex. The differentiated positive-order jet bound is unchanged, below $37100$, with absolute sum of its Hermite weights below two. Take the enlarged bound $400000$ for the first-cut derivative of each terminal coefficient, then multiply by $2^{12}$ for the angle interpolant. Interpolation on a first-cut tile of width $1/4$ costs less than
$$
 \frac{400000\cdot2^{12}}{10!}\frac{9!}{4\cdot36^{10}}<1.2\cdot10^{-8}.
$$
The three allowances have sum less than the $1.1\cdot10^{-6}$ used in every adjusted Bernstein ordinate.

The [checker](check_higher_nodes.py) reuses the directed interval construction, with exact rational angle cap steps of $1/200$. If any cell at an initial angle cap fails, later caps are obtained by downward-rounded Bernstein restrictions. Certified larger-cap cells cover every subsequent cap. The largest rank floor among the four masks supplies the continuum threshold for a node. For the finite ranks below it the same integer prefixes check $K>86$ at the genuine Jacobi zeros. The bound $K\le86$ and the short terminal region $Y\le3\pi$ use the inherited certificates.

## The ninth positive node

**Theorem.** At the ninth positive Jacobi zero, counted from the largest, every present mixed group of $1^p,2^q,H,K$ has its strict outward sign. The conclusion holds at every rank admitting the node, for all $3\le H\le K<n$ and for arbitrary finite nonnegative weights.

The upper bound on the matched Bessel zero is $29046829/1000000$. The empty mask certifies at $h\le9/100$ and each marked mask at $h\le1/10$. Hence ranks from 323 are covered by the continuum check. Each of the four runs certifies 20 terminal bands and 1,580 spatial boxes, with a least rounded lower ordinate over all masks of $9956287442/2^{50}$. The finite checker covers ranks 88 through 322 and 4,575,450 height pairs with $K>86$, with strict integer margins in all four physical groups. The established bounded-height theorem covers every other rank and height for which this node exists. [Interval receipt](../verification/node-9-continuum.log) · [Finite-rank receipt](../verification/node-9-finite.log)

## The tenth positive node

The same mixed-group theorem holds at the tenth positive Jacobi zero for all its permitted ranks, heights and nonnegative weights. The matched Bessel zero is less than $402371/12500$. The empty mask passed at angle cap $2/25$ and the three marked masks passed at $1/10$. This covers every rank from 403. All four masks use 23 terminal bands and 1955 spatial boxes. Their smallest lower ordinate is $1940738606/2^{50}$. For ranks 88 through 402, the integer checker exhausts all 9,539,250 height pairs with $K>86$. The bounded-height theorem covers the remaining height pairs. [Interval receipt](../verification/node-10-continuum.log) · [Finite-rank receipt](../verification/node-10-finite.log)

## The eleventh positive node

The strict mixed-group signs hold at the eleventh positive Jacobi zero for all ranks admitting it, all $3\le H\le K<n$, and arbitrary finite nonnegative weights. The upper enclosure of the matched Bessel zero is $8833077/250000$. The empty mask certifies at angle cap $3/40$, while all marked masks certify at $1/10$. This covers every rank from 472. The four masks each use 26 terminal bands and 2,392 spatial boxes. The least rounded lower ordinate is $881876244/2^{50}$.

For ranks 88 through 471, integer evaluation at the genuine Jacobi nodes covers all 15,868,160 pairs with $1\le H\le K<n$ and $K>86$. Every reported mixed-group margin is positive. The bounded-height theorem covers the remaining cases. [Interval receipt](../verification/node-11-continuum.log) · [Finite-rank receipt](../verification/node-11-finite.log)

## The twelfth positive node

At the twelfth positive Jacobi zero, all present mixed groups have their strict outward signs for every admissible rank, pair $3\le H\le K<n$, and finite nonnegative weight choice. The matched Bessel zero is less than $38474767/1000000$. At the empty mask the angle cap is $7/100$, and at the three marked masks it is $1/10$. Together they cover every rank from 550. Each mask uses 30 terminal bands and 2,880 spatial boxes, with smallest lower ordinate $2829763445/2^{50}$ over all four masks.

The integer continuation evaluates the genuine Jacobi zeros at ranks 88 through 549 and all 25,740,022 pairs $1\le H\le K<n$ with $K>86$. The four physical groups each have positive integer margin. The bounded-height theorem covers all remaining permitted ranks and heights. [Interval receipt](../verification/node-12-continuum.log) · [Finite-rank receipt](../verification/node-12-finite.log) · [Guard receipt](../verification/node-12-guard.log)
