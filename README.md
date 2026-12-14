# An absolute cube-root bound for distinct multiples

[Preprint](output/pdf/Absolute709.pdf) · [LaTeX](Absolute709.tex) · [Lean coverage](LEAN.md) · [Exact checks](exact_checks.py)

Maxwell Flanagan · 14 December 2026 · AI-assisted preprint · Human review pending

**Partial progress on [Erdős problem #709](https://erdosproblemaday.com/problem/709).** The proposed upper bound is

$$f(n)\le 28\,000\,n^{1/3} \qquad (n\ge 1).$$

Given any $n$ distinct integers at least two, let $M$ be their maximum. The multiplier $f(n)$ is the least positive integer $k$ such that every block of $kM$ consecutive integers contains a different multiple for each input. The result applies to every starting point. Section 6 gives a separate bound of $400\,000\lceil n^{1/3}\rceil$ for arbitrary prescribed remainders, even when those remainders have no common solution.

## What changes

[Lasu Shin](https://github.com/La5u/erdos-709) obtained $n^{1/3+o(1)}$ via a GCD estimate. This manuscript proposes replacing the growing factor by an absolute constant while retaining the exponent $1/3$. The true order of growth remains open. [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/709.lean) asks for that order of growth.

The proof builds on the midpoint method of [Chen and Korsky](https://arxiv.org/abs/2607.26450) and Shin's residue counts. The key step counts three short multiples related by subtraction. A Fourier estimate bounds how often these triples can occur, uniformly over all input sizes and moduli. The proof sums contributions from different scales before bounding the last integral, avoiding a logarithmic loss.

| Pages | Argument |
|---|---|
| 1–4 | Uniform triple-count estimate, including the two uses of powers of two |
| 5–6 | Primitive midpoint count, residue collisions and Hall's theorem |
| 7–8 | Extension to prescribed remainders and sharpness of the auxiliary estimate |

## Review and verification

Maxwell Flanagan directed the investigation with OpenAI Codex and Gemini 4 Neon. Gemini 4 Neon and Claude separately reviewed draft 8, each finding no mathematical gap in the four principal claims. This revision clarifies the proof and adds an incomplete-period test. Four supporting lemmas have Lean proofs. The main theorem is a paper proof.

Run the finite tests with Python 3.9+ and shasum.

    sh replay.sh

For the Lean replay, see [Lean coverage and dependencies](LEAN.md). To build the paper with XeLaTeX, run the following commands. The output goes to a separate directory because timestamps can change the PDF checksum.

    mkdir -p tmp/pdfs
    xelatex -halt-on-error -output-directory=tmp/pdfs Absolute709.tex
    xelatex -halt-on-error -output-directory=tmp/pdfs Absolute709.tex
