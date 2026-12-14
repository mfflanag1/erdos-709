# Lean verification and remaining work

[Core709.lean](Core709.lean) proves four supporting lemmas for the [preprint](output/pdf/Absolute709.pdf). The full upper bound has no Lean proof in this repository.

| Lean theorem | Proven statement |
|---|---|
| Core709.cut_bound | Geometric sum truncated at a variable threshold |
| Core709.level_sum | Integral estimate for the sum of truncated tails on a measure space, given the squared norm and integrability hypotheses |
| Core709.sign_pair | Squared scalar inequality for the half-period sign change |
| Core709.absorption | Final numerical implication from two scalar inequalities assuming the lower and upper estimates |

## Reproduce

Use Lean 4.30.0 with an existing built Lake project whose mathlib checkout at .lake/packages/mathlib is at [c5ea00351c28e24afc9f0f84379aa41082b1188f](https://github.com/leanprover-community/mathlib4/commit/c5ea00351c28e24afc9f0f84379aa41082b1188f). Supply the project root as an argument.

    sh replay.sh /path/to/project

The script checks the source hashes, runs the exact Python tests, checks the toolchain and mathlib revision, then invokes Lean with warnings treated as errors. It compares all four axiom lists with [axioms.txt](axioms.txt). Only propext, Classical.choice and Quot.sound appear. Omitting the path runs only the hash and finite checks.

## Proposed formalization order

1. **State the target and isolate equation (2).** Define the signed representation count with zero excluded. State the finite triple bound for every finite set of distinct positive moduli and every positive integer multiplier limit. Keep this bound an explicit hypothesis in the combinatorial proof until it is proved.
2. **Derive (1) from (2).** Formalize the primitive midpoint count, the two residue estimates, the separate diagonal and off-diagonal terms, integer rounding, Hall's theorem and assembly of disjoint bands. Use the same positive-window convention as [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/709.lean) for a comparison corollary. Retain arbitrary integer starts in the paper theorem.
3. **Prove (2).** Formalize the Fourier expansion of the tent functions, the exact lift identity (5), the normalized measure estimate (6), and the sum over scales. Combine exact powers of two in the moduli and separately in the multipliers. Prove the coefficient comparison (8) and extract the constant Fourier coefficient.
4. **Close the main theorem.** Supply the proof of (2) to step 2. Check the final statement and its axiom dependencies from a fresh build. A proof of this upper bound still leaves the order-of-growth question open.
5. **Separate extensions.** Formalize Chinese remainder compression (12) and the prescribed-remainder bound in Section 6. The sharpness example in Section 7 concerns the auxiliary estimate and is independent of the main theorem.
