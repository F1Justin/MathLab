# A single even signed window for WT witnesses

The companion manuscript proves the sharp support-radius law for compact even convolution squares. Over compact nonnegative positive definite densities of fixed width and bounded energy with strict energy slack, the worst-case error has order \(R^{-2}\). Each fixed input admits error \(o(R^{-2})\), including on a sequence that also matches the WT cover and the actual energies. These quantitative results are proved analytically. [Radius manuscript](radius-law.pdf) · [LaTeX source](radius-law.tex)

The prescribed-profile width manuscript gives the two-term pole law on a common grid, a strict exponential penalty from pointwise autocorrelation positivity, and a Pell obstruction for two incommensurate boxes. It also gives a near-optimal lower bound in the single-even subclass, following Akwei's suggestion to apply the stability theorem to the limiting ramp zero. [Width manuscript](../editions/wt-width/wt-width.pdf) · [Scope and exact replay](../editions/wt-width/)

The input is any finite joint WT law, with its actual two correlation profiles and energy budgets. The output uses one signed window and one table, both smooth, compactly supported and even about their prescribed centres. The covering length and the declared width may change. On the same sequence both actual costs converge to those of the individual input. The two classes therefore have the same closure of attainable cost pairs. Section 4 also gives lower bounds on the window radius needed for uniform profile approximation. [Paper](single-even-window.pdf) · [LaTeX source](single-even-window.tex) · [Lean statements and replay](../../formal-wt/README.md)

Akwei and Williams had already identified the unrestricted, deterministic and atomwise symmetric infima. Their deterministic approximants use an asymmetric window and their symmetric approximants use a mixture. Their lower bound for a single nonnegative symmetric window explains the signed-window hypothesis. [Akwei–Williams v05](https://doi.org/10.5281/zenodo.24326518)

The two examples in Section 4 are independent integer arrays. Their convolutions interpolate linearly between grid nodes. The Python verifier checks all necessary node inequalities, supports, symmetries, masses and costs in exact arithmetic. The first array is also linked to a WT witness on the real line in Lean. From the reproduction directory run

```sh
python3 verify.py symmetric_witness.json
python3 verify.py regenerated.json
```

To regenerate the second array, give the script the directory containing the four original files `G.txt`, `H.txt`, `p.txt` and `upsilon.txt`. It checks the input matrices against their pinned hashes and rederives the rational input costs. The resulting JSON has SHA-256 `bab7515bdc143e90d7e70a8da2d4cfbc7ae7a77d0a70f621a68d7f58887592f7`. [Carter–O'Bryant–Tao source data](https://github.com/dcartermath/sidon-error/tree/ff5b032fc3745140549777a96a9ec3ba7f8dd954/asymptotic)

```sh
python3 regenerate.py /path/to/sidon-error/asymptotic --output /tmp/wt-regenerated.json
python3 verify.py /tmp/wt-regenerated.json
```

## Finite diameter comparison

John Akwei independently implemented and released an MIT-licensed FLINT checker for the signed even-window certificate in §4 of the published preprint. MathLab ran his public program on the original certificate on 30 November. Both SHA-256 hashes matched, both costs fell relative to the width-seven input, the cover minimum was 1 over 40,049 knots, and the sufficient threshold was 12,595. Akwei also reports that he used Claude and read the result of the checks. [Akwei's public checker](https://github.com/FromAriel/mathis-sidon-frontier/issues/1#issuecomment-7280772840) · [Archived program and replay](reproduction/akwei/) · [Preprint and frozen certificate](https://doi.org/10.5281/zenodo.24644408)

At $k=117^2=13{,}689$, two earlier symmetric mixtures already give a larger diameter lower bound. The thresholds below are the least integers satisfying the sufficient condition of Carter, O’Bryant and Tao for the displayed witnesses. [Theorem 2.3, equation (1)](https://arxiv.org/html/2610.36207v1#S2.E1)

| Witness | Declared width | Sufficient from | Rounded diameter lower bound |
|---|---:|---:|---:|
| Akwei–Williams, two windows | 7 | 473 | 184,380,863 |
| Single signed even window from those two windows | 2503/64 | 12,595 | 184,380,864 |
| Akwei, $m=1024$, $L=6$ | 11 | 1,097 | 184,380,868 |
| Varlamov, $m=1024$, $L=12$ | 23 | 4,497 | 184,380,868 |

The last two rows use the two-sided embedding at width $2L-1$, with window energy $\beta=a$ and table surplus $\alpha=b$. For Akwei’s certificate the energy calculation sums the squared entries of the deposited `P` and `W_end1` arrays with their `lam` weights, using the energy formulas in his README. Varlamov gives both rational energies in §2 of his proof. [Embedding proposition](https://doi.org/10.5281/zenodo.24326518) · [Akwei’s certificate](https://doi.org/10.5281/zenodo.24138215) · [Varlamov’s proof](https://github.com/ArseniyVarlamov/sidon-c5a-certificate/blob/091844ea70a50bd042d6687ca0004ec7c9f1849f/PROOF.md)

For $c=2\sqrt{\alpha\beta}$ and $u=c/(2\sqrt{k})$, equation (1) gives $D(k,c)=k^2[(1+(1-1/k)u)^{-1}-u]-1$. At $k=13{,}689$ the width-seven input gives $184{,}380{,}862.97037\ldots$, and its single-window approximation gives $184{,}380{,}863.04907\ldots$. The increase of about $0.07870$ crosses one integer. Throughout $12{,}595\le k<28{,}520$, the unrounded increase over that input is less than $0.24$. Indeed $|\partial D/\partial c|<k^{3/2}$, and the decrease in $c$ is less than $4.955\times10^{-8}$.

The standard-library replay applies (1) using rational enclosures. AI carried out the arithmetic for this comparison. Chengyi Fang has not independently checked the proofs. The original certificate and Akwei’s separate replay address feasibility. Proposition 4 concerns approximation of a particular two-cell input’s autocorrelation subject to its product budget. [Comparison code](reproduction/finite_diameter.py) · [Section 4 of the preprint](https://doi.org/10.5281/zenodo.24644408)

```sh
python3 reproduction/finite_diameter.py
```
