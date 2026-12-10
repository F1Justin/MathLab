# Two deletions and an arbitrary addition from the affine runners

**Result.** For each \(n=58,59,60,61\), start with the [affine configuration of \(n+1\) runners](../../row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md). Delete any two tracks, retain all other speeds and phases, and add one track of any admissible positive integer speed and arbitrary real phase. The resulting \(n\)-runner configuration cannot cover the circle at any radius strictly below \(1/(n+1)\).

At the target radius use the complement of the retained open bands. An exact sweep records both the positive-length intervals and the isolated contacts that the new track must cover. A component \([a,b]\) of positive length bounds its speed by \(2/[(n+1)(b-a)]\). For a fixed speed \(v\) the necessary phase interval is \((-va-1/(n+1),-vb+1/(n+1))\) modulo one. The [existing exact verifier](../../quartic-colouring/runner/one_after_two.py) intersects these constraints for every deletion pair and every admissible speed. The four runs gave empty intersections throughout.

| Target size | Deletion pairs | Largest speed cap |
| --- | ---: | ---: |
| 58 | 1,711 | 340 |
| 59 | 1,770 | 330 |
| 60 | 1,830 | 353 |
| 61 | 1,891 | 742 |

The exclusion concerns an \(n+1\)-runner source and keeps retained phases fixed. The earlier [two-slot theorem](../../row-cones-and-runner-thresholds/runner/truncated-affine-threshold.md#completion-for-all-pairs-of-replacements) starts at the target size and permits all retained phases to move within their respective boxes. [Guarded exact run](../verification/affine-delete-two-add-one.log)
