# John Akwei's independent FLINT checker

John Akwei implemented this checker from the description of the finite signed single-window witness, derived the covering index \(k+2r-1\), and used width-seven reference energies from the Akwei–Williams v05 supplement. He published the program with an MIT notice on 30 November 2026. The Python file here reproduces the bytes of his published program. The replay below is MathLab running his independently written checker against the unchanged certificate. [Upstream program and hash](https://github.com/FromAriel/mathis-sidon-frontier/issues/1#issuecomment-7280772840) · [External verification report and AI disclosure](https://github.com/FromAriel/mathis-sidon-frontier/issues/1#issuecomment-7256586925) · [MIT license](LICENSE)

| Artifact | SHA-256 |
| --- | --- |
| [check_single_window_flint.py](check_single_window_flint.py) | `252f325adb74519e5268ba6e6ce0a1f6fcc7a72e5a5085a58b236417e926c614` |
| `certificate.json` in the [Zenodo reproduction package](https://doi.org/10.5281/zenodo.24644408) | `5c51c80f27cc62436f43e9aa3e34320acdddef70707b2389baead639005db413` |

From this directory, using an isolated Python environment with `python-flint==0.9.0` installed, extract the original JSON and check both hashes before running the program.

```sh
unzip -p ../../../editions/even-windows/even-windows-reproduction.zip \
  wt-review/reproduce/single-window/certificate.json > /tmp/wt-single-window-certificate.json
shasum -a 256 check_single_window_flint.py /tmp/wt-single-window-certificate.json
python -I -B check_single_window_flint.py /tmp/wt-single-window-certificate.json
```

The 30 November replay used CPython 3.14.0, python-flint 0.9.0 and FLINT 3.6.0 on macOS arm64. It confirmed an integer autocorrelation minimum of 1, a normalized cover minimum of 1 on 40,049 knots, and the sufficient threshold 12,595. [Program output](replay.txt)
