# Independent audit of the four directed cosine certificates

The [recorded run](low-cutoff-binary64.log) and [source](../ordered/check_low_cutoff_binary64.py) certify the complete strip and middle-radius inequalities for \(j=3,4,5,6\). This audit inspected the source and receipt without a repeated machine run.

The midpoint expression is the integral of \(T_{14}(Abu)(1-v^2u^2)^m\) over \(0<u<1\), where \(v=b/(2-b)\), \(m=j-1\), and \(T_{14}\) is the degree-fourteen cosine lower Taylor polynomial. Relative to the polynomial in either cutoff reduction it has the positive division factor \((2-b)^{-2m}\). On \(1/2\le b\le1\) multiplication by \((2-b)^{2m}\ge1\) preserves the absolute lower margin.

The derivative bound nineteen applies to this actual *polynomial expression*, as well as to the cosine integral. For \(0\le z\le11/2\), \(|T_{14}(z)|<2\) and \(|T'_{14}(z)|<2\), using the degree-fourteen and degree-thirteen Taylor remainder bounds \((11/2)^{15}/15!<1,\ (11/2)^{14}/14!<1\), respectively. Since \(v'\le2\),
\[
 \left|\partial_b\int_0^1 T_{14}(Abu)(1-v^2u^2)^m\,du\right|
 \le 2A\int_0^1u\,du+8m\int_0^1u^2\,du
 \le \frac{11}{2}+\frac{40}{3}<19 .
\]
Hence each successful midpoint comparison covers its full closed dyadic interval. Recursive bisection covers the original interval exactly.

Endpoints, midpoints, widths, products producing \(y=Ab\), the subtraction \(2-b\), and the products with the dyadic radius used in the stopping tests are exactly representable at these depths. Positive powers and the quotient for \(v\) are enclosed using the next representable binary64 outwards; exact integers used as factors and denominators are smaller than \(2^{53}\). Every positive signed summand uses a lower enclosure, every subtracted summand an upper enclosure, and each accumulation steps downward. Quantities are far inside the finite normal range. The runtime checks binary radix, mantissa precision and nearest rounding.

The real-mean check includes indices zero through twelve in its positive upper sum; its thirteenth term divided by \(1-x/(j+14)\) encloses the entire omitted tail, with the direction of both roundings correct. This gives a lower tilt mean. The left cell endpoint bounds that increasing mean from below and the right cell endpoint bounds \(X\) from above. The comparison of \(A^2-10\) to \(2Xq/\alpha+(q/\alpha)^2\) rounds in the conservative direction, including the last cell overlapping the squared-radius endpoint. All four dyadic parameter curves fit the finite index budget.

The stored strip lower bounds are all strictly above \(2^{-9}\), with maximum depths eight, eight, seven and seven in increasing cutoff order. The smallest recorded squared middle-radius margin exceeds \(1/4\), at cutoff three. These are analytic-plus-binary64 certificates for the angular reductions. The [cutoff-two sign count](../ordered/quadratic-typical-angle.md) supplies the separate physical-row limit omitted from the four finite inputs.
