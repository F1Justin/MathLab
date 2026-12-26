# Independent interval recomputation

On 26 December 2026 UTC I reran all seven bands of the interval lemma with the [independent verifier](verify_forward.py). OpenAI Codex ran Python 3.13.5 on x86-64 Linux. The source came from the [proof revision](https://github.com/F1Justin/MathLab/commit/f56f579dc2c7c77b9603d3d0b60ac1a7c0454e57). The minimum marked average in the last band is at least 0.101921568877, above the required 0.08. The preceding two bands have minimum at least 0.170290014126, above 0.16.

This supersedes the pending status in the original proof note for this particular computation. The inherited finite certificates, including the low ranks and outer nodes, are separate. This is a second algorithm checked within the project. External review is still welcome.

```sh
sha256sum verify_forward.py
python3 -B verify_forward.py --full
```

```text
cd70e078252b5e3086a8f00251d7321870977bd99ffca09d2da76b16071528a9  verify_forward.py
intermediate 154 463992264091/500000000000
intermediate 260 659132403627/1000000000000
mode 0 integer minima, scale 1000000000000 {('prefix', 80): 264739061565, ('prefix', 150): 754768840830, ('prefix', 300): 1256302701614, ('prefix', 600): 1412143117542, ('prefix', 1200): 1520282246824, ('step', 0): 7638310640884}
mode 1 integer minima, scale 1000000000000 {('prefix', 80): 301627700698, ('prefix', 150): 809491390412, ('prefix', 300): 1272902872927, ('prefix', 600): 1459355144439, ('prefix', 1200): 1594460299348, ('step', 0): 2732668043875}
mode 2 integer minima, scale 1000000000000 {('prefix', 80): 324357420066, ('prefix', 150): 807101667931, ('prefix', 300): 1171395483208, ('prefix', 600): 1372342073909, ('prefix', 1200): 1523208974771, ('step', 0): 1671981982291}
mode 3 integer minima, scale 1000000000000 {('prefix', 80): 352534648814, ('prefix', 150): 792568916136, ('prefix', 300): 1049184193387, ('prefix', 600): 1259718637201, ('prefix', 1200): 1421809185354, ('step', 0): 1307134545572}
mode 4 integer minima, scale 1000000000000 {('prefix', 80): 375227928856, ('prefix', 150): 767060257090, ('prefix', 300): 886182058320, ('prefix', 600): 1099333423148, ('prefix', 1200): 1260396493760, ('marked', 0): 636351872797, ('marked', 2): 229174419039, ('marked', 1): 565775445373}
mode 5 integer minima, scale 1000000000000 {('prefix', 80): 398299056732, ('prefix', 150): 679570521176, ('prefix', 300): 721006520334, ('prefix', 600): 914481224150, ('prefix', 1200): 1072259503521, ('marked', 0): 510870042378, ('marked', 2): 170290014126, ('marked', 1): 425604925933}
mode 6 integer minima, scale 1000000000000 {('prefix', 80): 398020258588, ('prefix', 150): 506919088742, ('prefix', 300): 504512909419, ('prefix', 600): 658976912537, ('prefix', 1200): 788666992533, ('marked', 0): 305764706631, ('marked', 2): 101921568877, ('marked', 1): 310337769298}
exit_code 0
```
