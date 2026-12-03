# Scalar radii and marking convolutions for row 18420

Let \(Q=2^{3750}\), \(T=2^{7700}\), \(N=18420\), \(t=-60293/125000\), and put \(b_s=s w_s9^s/s!\) with \(w_s=1\) below nine and \(w_s=t\) afterwards. The true scaled row satisfies \(x_0=Q\) and \(i x_i=\sum_{s=1}^i b_s x_{i-s}\), with \(x_i=Q9^iP_{i,9}(t)/i!\).

Define \(K_s=\operatorname{trunc}(Tb_s)\) and \(U_s=\lfloor T9^s/s!\rfloor\mathbf1_{s\ge9}\) for \(1\le s\le1450\). Give both sequences value zero elsewhere. The error for either multiplier in \(T\)-units is at most one. At 1451 the unweighted derivative term is \(9T9^{1450}/1450!<1\) by integer multiplication, and each successive ratio is \(9/s<1\). This bounds the unweighted marking tail as well.

Use the phase-nine centers \(p_i\) and one proposed nonnegative integer radius \(r_i\) per coefficient. The following finite inequalities suffice for every \(1\le i\le N\).

\[
 |p_i|<2^{7050},\quad r_i<2^{6900},\quad
 |iTp_i-[Kp]_i|<2^{7735},\quad iTr_i-[|K|r]_i\ge2^{7736}.
\]

The first two bounds also hold at zero, and \(p_0=Q\). If \(|x_j-p_j|\le r_j\) at the preceding indices, subtract the center recurrence and bound each true input error by one. This gives
\[
 iT|x_i-p_i|\le [|K|r]_i+N(2^{7050}+2^{6900})+2^{7735}\le iTr_i.
\]
This proves the enclosure for any tape of centers and radii satisfying the displayed comparisons. In particular it dispenses with interpreting the 79 slopes used to propose the tape.

Write \(M=2^{12}T\), \(R=2^{6900}\), \(P=2^{7050}\), and \(l_s=T9^s/s!\,\mathbf1_{s\ge9}\). Since the largest input \(U_s<2^{11}T\), both \(|l_s|\) and \(|U_s|\) are at most \(M\). Replacing \(l\) by \(U\) and \(x\) by \(p\) at one order incurs at most \((N+1)(MR+P)\). Repeating the convolution incurs at most \((N+1)^2(M^2R+2MP)\). First propagate the preceding error against coefficients of modulus at most \(M\), then multiply the input error of at most one by intermediate approximants of modulus at most \((N+1)MP\).

The three centers in common \(QT^2\) units are \(p_NT^2,\ T[Up]_N,\ [U^2p]_N\). Their radii are \(T^2R,\ T(N+1)(MR+P),\ (N+1)^2(M^2R+2MP)\). The external integer verification finds 7715 bits for the maximum center defect and a slack of at least \(2^{7750}\). The three centers exceed their radii in absolute value by factors greater than \(2^{127},2^{114},2^{107}\), respectively. The worst derivative endpoint squared is below 38162 millionths of the product of the two negative upper endpoints. [Integer checker](row_witness.py)

The signed row check packs 64 coefficients at a time in radix \(2^{15104}\). A block receives its own diagonal of products of input blocks and the high coefficients of the preceding diagonal. Adding half the radix to all three block lengths turns signed coefficientwise lower bounds into one bit-mask comparison per inequality. The marking square has nonnegative coefficients and uses radix \(2^{15872}\). Its scalar products with the last center blocks give the two derivatives. Each proposed integer is an ordinary Lean numeral. [Row checks](ConvolutionPackets.lean) · [Endpoint checks](EndpointPackets.lean)

## The original polynomial in the Lean kernel

The [terminal module](Row18420PureKernel.lean) proves `row18420_laguerre` at the rational mark above and `row18420_not_splits` for `polynomial (coefficients 18420)`. The [labelled counting equivalence](../../phase-nine/lean/PartitionBridge.lean) identifies these coefficients with the number of set partitions having each possible number of blocks of size at least nine. The [derivative identity](OriginalDisproof.lean) uses the two convolutions of the actual marking series. The [row enclosures](ActualRowEnclosure.lean) cover every index through 18420, and the [actual endpoints](ActualEndpoints.lean) identify both finite convolution results. The [three interval bounds](JetBands.lean) and the terminal Boolean then give the strict inequality after cancellation of the common scale.

Both final theorems printed `[propext, Classical.choice, Quot.sound]` under Lean 4.35.0. The actual compiler output, dependency fingerprints and resource peaks are in the [recorded run](../verification/lean-original-row.json). The [individual block receipt archive](../verification/lean-all-blocks.json) records the earlier arithmetic jobs. Inputs proposed by Python enter the proof as integer constants checked by the kernel.

## A uniform tilt bound independent of the tape

Let \(F(z)=\exp(\sum_{s\ge1} c_s z^s)\). Suppose \(v_0=1\) and \(\left|i v_i-\sum_{s\le i}s c_s v_{i-s}\right|\le\eta\) through degree \(N\). For \(0<r<1\) put \(K(r)=\sum_{s=1}^N |c_s|r^s\). Then
\[
 \max_{i\le N}|F_i-v_i|
 \le \eta\,r^{-N}\exp(K(r))\log\!\frac1{1-r}.
\]
Define \(e_i\) by the same recurrence with \(s|c_s|\), a forcing term \(\eta\) at every positive index, and \(e_0=0\). Induction gives \(e_i\ge|F_i-v_i|\). The polynomial \(E(z)=\sum_{i=0}^N e_i z^i\) satisfies \(E'(z)\le K'(z)E(z)+\eta/(1-z)\) for \(0\le z\le r\), since the extra coefficients on the right are nonnegative. Multiply by \(\exp(-K(z))\) and integrate from zero to obtain \(E(r)\le\eta\exp(K(r))\log(1/(1-r))\). Each \(e_i\le r^{-N}E(r)\). The bound applies also to complex \(c_s\).

For the present row take \(r=8/9\). One has \(\sum_{s=1}^8 8^s/s!<1766\), \(e^8<3000\), and \(60293/125000<1/2\), giving \(K(r)<(1766+2999)/2\). The exponential bound follows by summing through degree 24 and bounding the omitted tail by \((8^{25}/25!)/(1-8/26)\). Also \((9/8)^{100}<2^{17}\) by integer comparison, \(\log 2>2(1/3+(1/3)^3/3)>0.69\), and \(\log9<4\). Thus \((9/8)^{18420}<2^{17\cdot185}\), \(\exp(K(r))<2^{3453}\), and the total amplification is less than \(2^{6600}\). This improves the preceding bound \(2^{6839}\) with one rational tilt. The concrete interval proof uses the actual measured slack.
