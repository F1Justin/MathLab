# Independent review of the gamma-parameter certificate

Date: 1 December 2026. Reviewer: a separate research agent, with the proof note and verifier read directly. This is an independent mathematical/code review within the same AI research session, not external peer review or a Lean verification.

Reviewed inputs:

- `ordered/check_gamma_bridge.py`, SHA-256 `9f885ccc7d9b046a3e3678d55406c24d6bed3d463b3d4cd5f0270c54867dfaaf`.
- `ordered/gamma-bridge.md`, SHA-256 `17419031f7be559482d5b433415befe89e2047d03c16a9e1c8fe9c2ce59d5431`.

## Conclusion

No material gap found in the half-line theorem or its acceptance arithmetic. The proof does cover **every real alpha >= 20,000,000**. Its interval subdivisions are enclosures of a continuous parameter, not a finite list of parameter tests. The conclusion remains the specified gamma family at row 18420, cutoff 9; the ordered endpoint alpha=1 is outside this certificate.

## Checks performed

1. **Combinatorial meaning and recurrence.** Expanding `(1-B/alpha)^(-alpha)` gives a factor `(alpha)_b/(b! alpha^b)` multiplying `B^b`, hence weight `(alpha)_b/alpha^b` for each unordered partition with b blocks. At alpha=1 this is b!, ordering all blocks. Differentiation gives `(1-B/alpha)F_z=B_z F`; extracting the labeled coefficient gives exactly the two binomial coefficients in equation (3), including the zero convention at r=n. An independent recursive enumeration of labeled set partitions agreed with this recurrence in 225 exact rational cases: n=0,...,8, j=1,...,5, and alpha=infinity,1,2,3/2,20,000,000. As an interpretation check, n=3,j=2 gives `6+7t` in the ordered case and `1+4t` in the unordered limit.

2. **Continuous parameter and derivatives.** The substitution s=A/alpha maps the required half-line into (0,1], and the removable endpoint s=0 is the unordered limit. On the stated polydisk `|sB/A|<1`, the logarithm series and all differentiated series are analytic. The derivative factors `L/(1-sB/A)` and `(1+s/A)L^2/(1-sB/A)^2` are correct. In particular the second derivative's extra factor is present in both proof and code.

3. **Taylor coefficients and omitted parameter tail.** The recurrence for c_m follows from `(exp H)'=H' exp H`. The two successive recurrences d_m=c_m+(B/A)d_(m-1) and e_m=d_m+(B/A)e_(m-1) divide by the two geometric factors correctly. On |s|=4, the exponent bound `2 M9^2/(A-4M9)` and the common amplitude bound 43 are valid. The omitted sum is exactly `sum_(m>=17)4^(-m)=1/(3*4^16)`. The checker encloses the discrete average of `|exp(B-2285)|` before applying this bound.

4. **Fourier alias control.** Since ROW<N and the generating function is analytic in |z|<=10, the Fourier sum on radius 9 has only aliases with indices ROW+qN, q>=1. Cauchy's bound on the larger circle applies uniformly to the whole function and to every retained s coefficient. The radius-ten exponent allowance covers `L^2`, the geometric factors, and the full/Taylor bounds with ample slack. The integer comparison used for the exponential estimate is much stronger than needed. For clarity, the elementary remaining geometric estimate is `(9/10)^N<1/2`; even the weaker exponent `exp(-96)` then beats `2^-96` after a factor 2, since `e>5/2`. No floating logarithm is required.

5. **Discarded angular blocks.** The extra angular radius uses `18 pi<63`, so a block disk encloses every grid point in that block. A block is discarded only after its entire exponent disk has real part at most -48. Cauchy on |s|=1 bounds each coefficient amplitude by `3*8192^k`; the charged quantity `2^(-64+14k)` exceeds its product with `2^-69` for each k=0,1,2. Thus omitting the unvisited nodes loses no unaccounted contribution.

6. **Integer-disk arithmetic.** Multiplication radii include both center/radius cross terms, the radius product, and outward rounding of the two center coordinates. Positive-integer division has analogous outward padding. Exponentiation first reduces the disk to modulus at most 1/2 and uses the Taylor remainder `2/(2^25 25!)` before repeated squaring. The half-angle construction encloses the exact rotation; the subsequent accumulated error `2N*step/S` follows from the geometric perturbation estimate and the checked inequality `2N*step<S`. Replacing a coefficient disk by its real-center disk is valid because the exact Taylor coefficient is real; the original radius is a conservative bound on the real coordinate.

7. **Remainder/alias interaction.** The stored coefficients already include their individual alias radii. The additional `(ORDER+2)=18` alias charges in the final remainder also cover the full function and all 17 terms of its Taylor polynomial. This is conservative, and avoids treating a discrete Taylor-tail estimate as though it were already the exact coefficient tail.

8. **Final sign and ratio.** The 256 real intervals cover [0,1], and interval Horner arithmetic encloses the polynomial for every parameter in each interval. If p,h are both negative, then `p*h >= p_upper*h_upper>0`, so the product used in the denominator has the correct direction. The derivative numerator `(abs(d_center)+d_radius)^2` is an upper bound. Thus the strict inequality checked is precisely `(R')^2<R R''`. A real-rooted real polynomial satisfies the opposite Laguerre inequality, so the conclusion follows. The positive common Fourier normalization cancels from the ratio.

## Replay result

The reviewed verifier was rerun from scratch with the standard library. It accepted every parameter box and returned the uniform ratio bound `707170/1000000`, with 131072 Fourier nodes, 4152 individually evaluated nodes, Taylor order 16 and 144-bit dyadic units. It recomputed all coefficient sums; the exported coefficient JSON was not an input. The script's explicit `__debug__` guard excludes Python `-O` runs.

The finite enumeration is an independent check of the small combinatorial definition. The half-line conclusion rests on the analytic bounds and integer-disk certificate above, not an extrapolation from the enumeration.
