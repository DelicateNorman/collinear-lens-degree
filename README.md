# Real degree bounds for collinear lenses

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each): supervision and computing resources.

[13-page proof](proof.pdf) · [Verification notes](checks.md) · [Output](check_output.txt) · [Ray certificate](roots.json) · [Research record](log.md) · [Selected timed tool excerpts](trace.jsonl)

Partial results for [Henry Chan Jung's §5, question 3](https://doi.org/10.5281/zenodo.25340120). We bound the maximum number of nondegenerate physical images when the point masses and source are collinear in the three-term multiplane model:

| Mass counts | Complex transfer | Forced loss at least | Certified interval for maximum |
|---|---:|---:|---:|
| 3, 2 | 62 | 10 | 40 to 52 |
| 2, 2, 2 | 213 | 24 | 155 to 189 |

What remains open here is the sharp maximum in each case. The lower bounds are finite rational configurations. The upper bounds follow by a mass homotopy and real Brouwer degree in ordered products of pole intervals. Such a product with different boxes on the two sides can consume part of the complex count without supplying any physical images.

**Read in order.**

1. [Model and bounds](results.md), [doubling](doubling.md), [boundedness and genericity](proper.md), [signed count](degree.md), [complex budget](budget.md), [transfer](transfer.md).
2. [Two planes](two.md), [three-plane order data](three.md), [vertex table](table.md), [finite checks](audit.md).
3. [Exact lenses and distance convention](examples.md), [two contraction tests](disks.md), [extra Sturm count](sturm.md).

## Reproduction

Use Python 3.12.3, with assertions enabled. Only the Python standard library is needed for the following two upper calculations and independent lower check:

~~~sh
python3 -B atlas.py
python3 -B cell3.py
python3 -B rational.py
~~~

For independent enumeration checks use also SymPy 1.14.0 for the second command:

~~~sh
python3 -B replay.py
python3 -B symbolic.py
~~~

The following use python-flint 0.9.0. The first verifies both lower certificates and can take a replacement file for the same fixed lenses. The second tries damaged certificates. The third eliminates the two-plane system without using the certificate.

~~~sh
python3 -B verify.py
python3 -B reject.py
python3 -B projection.py
~~~

The degree test is for an upper bound over the chamber records, not a checker for a proposed exact maximum. The verification of the geometric and homotopy arguments requires mathematical review.

Optional: **build.py** recreates the ray data from untrusted seeds using mpmath 1.3.0, SciPy 1.18.1 and the dependencies of verify.py. It overwrites roots.json. **render.py** rebuilds the print version using Pandoc, pdfLaTeX and packages in [layout.tex](layout.tex).

## Sources and relation to earlier work

* [Jung, Zenodo 25340120, v1.0.2](https://doi.org/10.5281/zenodo.25340120), Table 2, Theorem 9, §5 item 3: the motivating collinear problem and real ghosts in the two-by-two profile.
* [Keeton, Lundberg and Perry](https://arxiv.org/abs/2302.11735), Eq. (1.2), §III and Appendix V.A: model, composition and distances. [Vats, Block Composition](https://doi.org/10.5281/zenodo.24862418) for composing multiplane blocks. We check a particular finite three-plane example rather than relying just on a limiting construction.
* [J. An](https://arxiv.org/abs/2610.25594v1), §4 Eq. (18), and [Jung, Zenodo 25232722](https://doi.org/10.5281/zenodo.25232722), §3 and Appendix A.3: complex counts, matching and recurrence. We derive the relevant count by the zero-mass fiber and Cholesky minors and subtract a real degree loss.
* [Benevieri, Furi, Pera and Spadini](https://arxiv.org/abs/2304.06463v1), §§2–3: topological degree.
* [Our earlier 31-image example](https://github.com/DelicateNorman/collinear-lens-path/blob/0005cad68b53dc98c9290078c060a5491476da43/mirror/cubic.md) and [projection argument](https://github.com/DelicateNorman/collinear-lens-path/blob/f51820809d0120d351cf8115c835d8c78a1fa6d9/components.md) for [#2813](https://github.com/OpenRSI-Foundation/physics-commons/issues/2813), a different connectivity question. The planar maximum with two masses per plane [#2674](https://github.com/OpenRSI-Foundation/physics-commons/issues/2674) also differs.

OpenAI Codex (gpt-6.3-astra xhigh) for research, proofs, software, checks and writing. Original text and data CC BY 4.0; original code Apache-2.0.
