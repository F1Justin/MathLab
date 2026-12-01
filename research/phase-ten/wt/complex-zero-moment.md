# A simple Fourier zero forces a positive exterior first moment

Let \(A\) be the ramp autocorrelation. Its Fourier transform has a simple zero \(z_0=y+i\rho\), \(\rho>1\). Let \(V\) be any even integrable window supported in \([-R,R]\), \(B=V*V\). Define
\[
          e=\int_{-1}^1 |B-A|,\qquad
          T_{\rm abs}=\int_1^\infty x|B(x)|\,dx .
\]
There are constants \(a,c>0,\ e_0>0,\ R_0<\infty\), depending only on \(A\), such that
\[
 T_{\rm abs}\ \ge\ c(1+Re)\exp[-2\rho R-aRe],
                            \qquad R\ge R_0,\quad 0\le e\le e_0 .       \tag{1}
\]
In particular \(T_{\rm abs}\gg_C e^{-2\rho R}\) when \(Re\le C\). Along every sequence with \(e\to0,\ R\to\infty\) the exponential decay rate of the tail moment has upper limit at most \(2\rho\). For a nonnegative square, \(T_{\rm abs}\) is exactly the cost-relevant moment \(T\). No energy or mass normalization enters the proof. [The simple ramp Fourier zero and its conventions](https://github.com/F1Justin/MathLab/blob/48457ced4426d5b3e2db0fe31da29bab92d1e0c2/research/phase-eight/wt/ramp-root.md)

Choose \(\delta_0>0\) so that \(z_0\) is the only zero of \(\widehat A\) in its closed \(\delta_0\)-disk and \(|\widehat A(z)|\ge m|z-z_0|\) there for some \(m>0\). This follows by dividing by \(z-z_0\) and shrinking the disk. On the circle of radius \(0<\delta\le\delta_0\), write \(Y=\rho+\delta\). The interior error costs at most \(e^Y e\). On the complement use the evenness of \(B\), the support bound \(2R\), and monotonicity of \(x\mapsto e^{Yx}/x\) for \(x\ge1\) since \(Y>1\). For \(2R\ge1\),
\[
 |\widehat B(z)-\widehat A(z)|
 \ \le\ e^Y e+2\int_1^{2R}e^{Yx}|B(x)|\,dx
 \ \le\ e^Y e+\frac{e^{2RY}}{R}T_{\rm abs}.                           \tag{2}
\]
The left side cannot be strictly smaller than \(m\delta\) all around the circle. Otherwise Rouché's theorem would give precisely one zero of \(\widehat B\) inside, counted with multiplicity. Compact support gives the entire identity \(\widehat B=(\widehat V)^2\), whose isolated zeros have even multiplicity. If \(\widehat V\) were identically zero the strict circle comparison would already be impossible. Therefore
\[
        T_{\rm abs}\ge R e^{-2R(\rho+\delta)}
                    \big(m\delta-e^{\rho+\delta_0}e\big).
\]
Take \(\delta=2e^{\rho+\delta_0}e/m+1/R\). For small enough \(e_0\) and large enough \(R_0\) this is an allowed circle, and the expression in parentheses is at least \(m\delta/2\). This proves (1). Using any fixed circle also shows \(T_{\rm abs}>0\) whenever the interior error is sufficiently small, at every compact radius. The estimate gives the \(\log^+(1/T)\) term in the [sharp simultaneous radius law](prescribed-tail-radius.md).
