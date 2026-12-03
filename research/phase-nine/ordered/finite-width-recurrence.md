# A width-j recurrence for the Gamma rows

Fix a cutoff \(j\ge2\), let \(\beta=1/\kappa\), and let \(F=(1-\beta B)^{-1/\beta}\) be the EGF of the Gamma rows. Put
\[
S=\sum_{h=1}^{j-1}z^h/h!,\quad L=e^z-1-S,\quad B=S+tL,
\quad C=1+(t-1)z^{j-1}/(j-1)!.
\]
Then \(B_z=B+C\) and \((1-\beta B)F_t=LF\). Eliminating the complete exponential tail gives the exact polynomial-coefficient PDE
\[
(1-\beta S)F_z=(S+C)F+t(1+\beta C)F_t .
\]
To verify the elimination, multiply by \((1-\beta B)/F\). The two sides reduce to \((1-\beta S)(B+C)\). This also proves the identity formally at \(\beta=0\) by the exponential limit.

Let \(D=t\partial_t\) and omit negative row indices. For all \(m\ge0\),
\[
\begin{aligned}
R_{m+1}={}&(1+\beta m)R_m+(1+\beta)D R_m\\
 &+\sum_{h=1}^{\min(m,j-2)}\left[\binom mh+\beta\binom m{h+1}\right]R_{m-h}\\
 &+\binom m{j-1}\big[t R_{m-j+1}+\beta(t-1)D R_{m-j+1}\big].
\end{aligned}
\]
The initial row is 1. This follows by coefficient extraction in the EGF variable. It only requires the last \(j\) rows and adjacent mark counts for each new coefficient. For \(\beta=0\) it becomes the original unordered finite-width recurrence. The factor \(t-1\) is necessary: omitting its negative constant part changes the Gamma row. Integer \(\kappa\) allows all numerators in a single step to be formed using integer factors before the common division.

The implementation constructs entire rows by real ball polynomial arithmetic. A separate test compares coefficients to the positive first-block recurrence at small sizes. Input to sign isolation comes from the finite-width recurrence, independently of the Fourier treatment of the three folds.
