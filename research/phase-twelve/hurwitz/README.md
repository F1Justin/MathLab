# Uniform bounds for deformed monotone Hurwitz roots

For a profile of total size $d$ with $n$ parts, put $m=d-1$ and $r=d+n-2+2g$. Logarithms are natural. The statements use the transitive fixed-target convention of [Coulter, Do and Moskovsky, Section 3](https://doi.org/10.4153/S0008414X25101168).

* [Theorem H](LINEAR-WINDOW.md) gives a uniform linear sufficient length $r\ge C(d-1)$ for all sufficiently large $d$. The constant is existential. This gives simplicity, strict negative-root interlacing along every profile edge and strict motion of every noncentral root. The two relative estimates (B2) are uniform when $r/d\to\infty$.
* [Theorem G](POWER-WINDOW.md) gives the intermediate bound of order $d\sqrt{\log d}$ and develops the diagonal coefficient estimates used in Theorem H.
* [Theorems A and B](HIGH-GENUS.md) give an explicit sufficient length for all $d\ge4$, together with the asymptotics of each displacement and each step as the genus grows. Corollary C identifies the sharp asymptotic threshold for a prescribed error in grid spacings.
* [Theorem D](WINDOW.md) proves the same relative estimates for all profiles and all sufficiently large $d$ once $r\ge m(\log d-\log\log d+C)$, for an absolute constant $C$. The proof refines the connected-block estimates of Theorem B.
* [The planar argument](PROOF.md) specifies the normalization and gives strict interlacing of the negative roots in genus zero under an increase of any one part. The unrestricted positive-genus conjectures remain open here.

[OpenAI Codex and Cinna Davis](https://github.com/1337isnot1337/solved-conjectures/issues/193) and [the Evidence Press manuscript](https://github.com/ipitchford/deformed-monotone-hurwitz-root-motion/blob/fdbe9348013bd2e5a39bd92eae231a0519650d6c/manuscript.tex) give prior results for the eventual motion. The issue records an initial reversal for $(2,2)$. These bounds concern the eventual direction and allow the degree and genus to grow together.

The arguments were generated and internally reviewed by OpenAI Codex. They have not been human-refereed or formally verified.
