# R5 note: a `dk^5` bound in Kelley–Meka's asymmetric structure-vs-pseudorandomness theorem

> **STATUS: UNVERIFIED RESEARCH NOTE — NOT HAND-VERIFIED OR KERNEL-VERIFIED BY THE AUTHOR.**
>
> This note was derived by AI agents during research sessions directed by `allaunthefox` and reviewed by AI agent reviewers. **The author has not independently checked the proof by hand or by a Lean/other proof kernel. It is unrefereed. Do not cite it as established mathematics without independent verification.** The PDF and LaTeX repeat this notice on page 1.

## What this is (and what it is not)

A small parameter observation — a knob turned on an existing theorem, not a new method and not a breakthrough.

For `A, B, C ⊆ F_q^n` with `mu(A) ≥ 2^{-d}` (`d ≥ 1`), `mu(B), mu(C) ≥ 2^{-k}` (`k ≥ 1`), and `<mu_A * mu_B, mu_C> ≥ 1 + eps` with `eps ∈ (0, 1]`:

- **Kelley–Meka (arXiv:2302.05537v6, Thm 4.10)** gives a density increment of `1 + eps/8` on an affine subspace of codimension `O(dk^7/eps^6 + dk^3 log(2/eps)^4 / eps^6)`.
- **Theorem 1 here** gives increment `1 + 3*eps/20` on a subspace of codimension

  `O(eps^{-4} dk (k + log(2/eps))^2 (d + k + log(2/eps))^2)`,

  which is `O(dk^5 + d^3k^3)` for fixed `eps`. This improves Kelley–Meka's bound when `d ≤ k^2` (at `k = d`, `d^6` vs `d^8`). The mechanism is applying Bloom–Sisask's replacement device ([arXiv:2309.02353](https://arxiv.org/abs/2309.02353), Lemma 6) to the asymmetric witness `mu_A * mu_B`; **Bloom–Sisask deserve credit for the device**.

**Downstream parameter consequences stated in the note** (for Liu–Lovett–Mittal, [arXiv:2602.09290](https://arxiv.org/abs/2602.09290v1), GHZ parallel repetition):
- Their Thm 4.2(ii) improves from `r = d^8 eps^{-O(1)}` to `r = O(eps^{-5} d^6)`. Their part (i) also reaches `d^6` using Bloom–Sisask's 2023 bound — that part is **not** new here.
- Their spreadness parameters `O_eps(d^16)` in Lemmas 5.5, 6.2 and Prop. 5.6 drop to `O_eps(d^11)`.
- The exponent `c` in `val(G^{⊗n}) ≤ exp(-n^c)` improves from `1/(40C)` to `1/(30C)` with their own constant `C` — a constant-factor gain only; the qualitative shape `exp(-n^{eps^{O(1)}})` does not change. For 3-APs themselves this route gives an `L^11`-type exponent, worse than the best existing `L^4` bounds.

## What was and was not checked

| Item | Status |
|---|---|
| Algebra and logic of Theorem 1's 7 proof steps | Read line by line by an AI assistant in a separate session; multiple AI reviewer passes. **Not human- or kernel-verified.** |
| Downstream LLM parameter chain | Checked against quoted passages by AI reviewers. Not independently re-derived in full by a human or a kernel. |
| Literature / novelty | Stated bound not found in Kelley–Meka v6, Bloom–Sisask (2309.02353), Kelley–Lyu (2505.01587), LLM arXiv v1 (2602.09290), or Jaber et al. (2504.07006). **No external human expert has confirmed novelty.** The idea is a direct few-line asymmetric adaptation of BS Lemma 6 (folklore-adjacent). LLM's CCC 2026 camera-ready version has not been checked (arXiv has only v1). |
| Numerical checks (`spot_check.py`) | Exact `Fraction` arithmetic over all linear subspaces and cosets on `F_2^n` (`n = 4, 5, 6`), including adversarial subspace-concentration stress cases and negative controls. Run locally (`python3 -B spot_check.py`); recorded output committed in `spot_check_output.txt`. **Limits:** small-group tests only check the qualitative density-increment conclusion. In all 858 qualifying local test instances, codimension **1** already sufficed for the strict `1 + 3*eps/20` increment, so the script does **not** stress the asymptotic codimension formula (which has unspecified absolute constants `C_Ch, C_CS, c_0`). |

## Files

- `R5_dk5_note.tex` — self-contained LaTeX note (proof of Theorem 1 and LLM parameter chain).
- `R5_dk5_note.pdf` — compiled PDF (built from `R5_dk5_note.tex` with `pdflatex` / `tectonic`).
- `spot_check.py` — Python 3 stdlib-only exact rational spot check and negative controls.
- `spot_check_output.txt` — recorded output of `spot_check.py`.
- `build.sh` — runs `spot_check.py` and compiles `R5_dk5_note.pdf` with `pdflatex` (requires `pdflatex` installed locally).

To run or build locally:

```bash
python3 -B spot_check.py
pdflatex -interaction=nonstopmode -halt-on-error R5_dk5_note.tex  # or: tectonic R5_dk5_note.tex
```

## References and provenance

- **Kelley, Meka**, *Strong bounds for 3-progressions*, [arXiv:2302.05537v6](https://arxiv.org/abs/2302.05537).
- **Bloom, Sisask**, *An improvement to the Kelley–Meka bounds on three-term arithmetic progressions*, [arXiv:2309.02353](https://arxiv.org/abs/2309.02353).
- **Raghavan**, *Improved bounds for 3-progressions*, [arXiv:2603.27045](https://arxiv.org/abs/2603.27045).
- **Schoen, Sisask**, *Roth's theorem for four variables...*, [arXiv:1408.2568](https://arxiv.org/abs/1408.2568).
- **Filmus, Hatami, Hosseini, Kelman**, *Sparse graph counting and Kelley–Meka bounds for binary systems*, [arXiv:2311.12248](https://arxiv.org/abs/2311.12248).
- **Liu, Lovett, Mittal**, *Improved parallel repetition for GHZ-supported games via spreadness*, [arXiv:2602.09290](https://arxiv.org/abs/2602.09290).
- **Kelley, Lyu**, *More efficient sifting for grid norms...*, [arXiv:2505.01587](https://arxiv.org/abs/2505.01587).

Scope note: This repository makes **no claim** on the open asymptotic formula for Erdős problem #142. The logarithmic bound `r_k(N) = o_k(N/log N)` is already settled by OpenAI's Family 159 manuscript (September 2026). License: MIT (see `LICENSE`).
