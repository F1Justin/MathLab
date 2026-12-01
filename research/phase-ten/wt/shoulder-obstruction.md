# A necessary envelope inequality at macroscopic lags

Fix \(0<a<1\), \(a<s<2a\), \(0\le v<s\). Put \(B_R=W\mathbf1_{[-aR,aR]}\), or take this hard core divided by its mass. For every all-lag repair \(V=B_R+E\) with \(V*V\ge0\) and real even \(E\), one has, for all large \(R\),
\[
 \|E\|_2^2+C_{a,s,v}e^{-\rho(s-v)R}
       \|e^{\rho(|\cdot|-vR)_+}E\|_\infty
                 \ \ge\ c_{a,s} R^{-2}e^{-\rho sR}.                    \tag{1}
\]
Infinite norms make the assertion automatic. Compact support of the repair may additionally be imposed. The constants can be chosen uniformly for \(a,s\) in a compact subset of \(0<a<1,\ a<s<2a\), and \(v\) in a compact subrange of \(0\le v<s\).

Indeed, at \(x=sR+O(1)\) the overlap of the hard core consists of \([x-aR,aR]\). Use the [phase-nine macroscopic tail calculation](../../phase-nine/wt/strict-loss.md), now with cutoff \(aR\). In units of \(R\) its resonant coefficient is
\[
 C(a,s)=\int_{s-a}^{a}[t(s-t)]^{-3/2}dt>0 .
\]
The two same-frequency tail terms give \(2C(a,s)e^{-\rho x}R^{-2}\Re(c_W^2e^{iyx})\), where \(y\) is the first singularity frequency and \(c_W\ne0\) is the inherited ramp tail coefficient. The opposite-frequency terms have a nonzero frequency in the integration variable and save a power of \(R\) by integration by parts. The pointwise remainder of the tail expansion also saves this power because both legs are uniformly of order \(R\). There is an \(x=sR+O(1)\) in each sufficiently large radius's construction at which \(B_R*B_R(x)\le-c_{a,s}R^{-2}e^{-\rho sR}\). Mass normalization tends to one.

The map \(x\mapsto(|x|-vR)_+\) is 1-Lipschitz. Consequently at that lag
\[
 |B_R*E(x)|\le e^{-\rho(|x|-vR)_+}
          \|e^{\rho|\cdot|}B_R\|_1\,
          \|e^{\rho(|\cdot|-vR)_+}E\|_\infty .
\]
The weighted core norm is bounded uniformly by the critical integrability of the ramp tail. Also \(|E*E(x)|\le\|E\|_2^2\). Positivity of the repaired square proves (1). The convolutions of \(L^2\) functions are continuous, so almost-everywhere positivity suffices.

For any fixed \(1/2<a<1\), choosing \(s=1,v=1/2\) shows in particular that at least one of
\[
 \|E\|_2\gg R^{-1}e^{-\rho R/2},\qquad
 \|e^{\rho(|\cdot|-R/2)_+}E\|_\infty\gg R^{-2}e^{-\rho R/2}
\]
must hold. Thus the half-height rate is an actual ceiling for corrections satisfying both a global \(L^2\) bound \(e^{-\gamma R+o(R)}\) and the envelope \(|E(x)|\le e^{-\gamma R-\rho(|x|-R/2)_++o(R)}\) uniformly, even with unrestricted signs. This excludes moving the hard core past halfway and retaining that favorable envelope at a rate \(\gamma>\rho/2\). A different tail geometry could evade this particular bound. The theorem does not replace the universal \(\rho-d\) upper bound for arbitrary windows.
