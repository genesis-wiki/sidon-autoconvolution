# A step-function bound for the Sidon autoconvolution constant and a two-window obstruction to refinement

Xue Kang · Independent Researcher · ORIGIN / 0x00 · [ORCID](https://orcid.org/0009-0000-0388-4444)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25338511.svg)](https://doi.org/10.5281/zenodo.25338511)

[Interactive research story](https://genesis-wiki.github.io/sidon-autoconvolution/) · [Manuscript PDF](two-windows.pdf) · [Data archive](research-data.zip) · [Manuscript source](01-arxiv-source.zip)

**Status:** Public research manuscript and exact verification data; not externally human peer-reviewed. A local non-author Lean review covers only the upper bound, not a formalization of the whole manuscript. This is not an announced arXiv preprint.

## Result and scope

The non-negative, 524,288-cell integer step function `c` gives

```
C_1a <= Q(c) = 791385942597119181760313660834429403136 /
                  526655074202501425277981056443328960681
             < 1.502664611739461674.
```

The displayed decimal is rounded strictly upward. The paper also studies two restricted families of changes to a base array `b`. Two-window arguments rule out 220 and 395 eligible cuts in the respective specified settings; a further argument covers 396 cuts for the specified unit-window setting. These counts are not a global lower bound for C_1a and do not improve the construction's score.

## Exact, zero-dependency verification

Install Python 3 and run from this repository directory:

```sh
python verify_v1.py research-data.zip
```

The verifier reads both arrays directly from the archive, checks pinned hashes and non-negativity, and reconstructs every coefficient of each linear autoconvolution with integer number-theoretic transforms modulo a certified prime large enough to avoid wraparound. It checks the unique maxima, mass, exact rational values and upward decimal rounding. It uses the Python standard library and no floating point. The verifier covers the numerical upper-bound certificates; the two-window arguments require separate checking.

One Windows run of `python -B verify_v1.py research-data.zip` completed in 33.369 seconds of wall time (one Python process, no CPU-affinity binding). Timing depends on the machine; this measurement does not cover the two-window proofs.

`SHA256SUMS.txt` records hashes for the released PDF, archives and unpacked data. Where a compatible utility is available, run `sha256sum -c SHA256SUMS.txt`.

## Files

* `two-windows.pdf`: manuscript.
* `research-data.zip` and `data/`: arrays `b`, `c`, `checks.txt`, and retained upstream license, notice and change records.
* `01-arxiv-source.zip`: manuscript source and ancillary files.
* `verify_v1.py`: standalone exact-integer array verifier.
* `CITATION.cff`: machine-readable citation metadata for this release.

## Attribution, AI use and licenses

The arrays derive from the public construction of BalAlperen and earlier work; the included notices preserve that lineage. OpenAI GPT-family tools including Codex assisted exploration, verification and drafting; Claude Fable 5.2 suggested a small example, and other AI tools assisted review and editing. None of these checks constitutes external human peer review.

The repository contains material under multiple licenses. Original manuscript and story: CC BY 4.0; derivative arrays: Apache 2.0 with upstream notices; standalone verifier: MIT. See [LICENSE.md](LICENSE.md) and the notices included with the data. No ORIGIN product source is included.

## Citation

```bibtex
@misc{Kang2026TwoWindows,
  author = {Kang, Xue},
  title = {A step-function bound for the Sidon autoconvolution constant and a two-window obstruction to refinement},
  year = {2026},
  doi = {10.5281/zenodo.25338511},
  note = {Public research manuscript; not externally human peer-reviewed},
  url = {https://genesis-wiki.github.io/sidon-autoconvolution/}
}
```

Version DOI: [https://doi.org/10.5281/zenodo.25338511](https://doi.org/10.5281/zenodo.25338511)

Concept DOI: [https://doi.org/10.5281/zenodo.25338510](https://doi.org/10.5281/zenodo.25338510)

OSF retrospective registration DOI: [https://doi.org/10.17605/OSF.IO/VW9JX](https://doi.org/10.17605/OSF.IO/VW9JX) (a retrospective research plan, not a preregistration).

Software Heritage snapshot: [swh:1:snp:1e8670a26ae95905570720f1b35b1a8a47928436](https://archive.softwareheritage.org/swh:1:snp:1e8670a26ae95905570720f1b35b1a8a47928436/) (includes `main` at `b209c22d7be69dc342f8fceeb57e1931a6d229a3` and the `v1.0.0` tag).
