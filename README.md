# Exact Determination of $\lambda^*_q(d, 1) = c_q(d, 0)$ for All Prime Powers $q \ge 8$ (Settling Every Power of $2 \ge 8$ and Leaving Only $4$ Open)

[![Verification CI](https://github.com/lluiseriksson/affine-subspace-exact-q8/actions/workflows/verify.yml/badge.svg)](https://github.com/lluiseriksson/affine-subspace-exact-q8/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Complete machine-verified artifacts for **AIRR.SCIENCE `ARR-2026-24QCX4CTBC8YFR2Z`** by **Lluis Eriksson** (Independent Researcher, Östersund, Sweden, 2026):

> **Cyclic Dilation-Chain $\frac{2}{9}$-Closure Rigidity Across All Prime Powers $q \ge 3$, Integer $d$-Flat Moment and Projected Jamison--Brouwer--Schrijver Cliffs, Exact Determination $\lambda^*_q(d, 1) = c_q(d, 0)$ for All Prime Powers $q \ge 8$ (Settling Every Power of $2 \ge 8$ and Leaving Only $4$ Open), and Sharpened Zero-Exception Universal $\Theta(q^{-2})$ Breaking Across All $q \ge 3, d \ge 2$**

## Main Results

1. **Theorem 1 — Universal All-$q \ge 3$ $\frac{2}{9}$-Closure Rigidity (6-Line Cyclic Dilation Chain):**
   Eliminates both the midpoint injection (which broke in characteristic $2$) and anchors for **every prime power $q \ge 4$** (odd or even). Using only the universal factor-$1$ dilation spectral gap and the exact affine-weight identity $g^k s_j + s_k = s_{j+k}$ ($s_k = 1 - g^k$), the two-term Hamming triangle inequality gives $C_1^* \subseteq C_k^*$ and the injective cardinality chain $|C_1^*| \le \cdots \le |C_{q-2}^*| = |C_1^*|$ (via $s_{q-2} = s_1/(s_1 - 1)$), collapsing all $q - 2$ finite cores to $C^*$ and forcing $\beta U + (1 - \beta) U \subseteq U$ ($\beta = \frac{g}{1 + g}$) and hence exact $\F_q$-linearity of $C^*$ up to $\eta_0 < \frac{2}{9}$ for **every prime power $q \ge 3$** (with $q = 3$ from Cycle 49). Lifts global finite-$n$ stability to $\eta_0 = \frac{222}{1000}$ for **all** $q \ge 5$ (including $q = 8$) and $\eta_0 = \frac{202}{1000}$ for $q = 4, d = 2$.
2. **Theorem 2 — Universal All-$d \ge 2$ Integer $d$-Flat Moment, Projected 2D JBS, and Out-of-Plane $N_0(S_0)$ Bound:**
   Averaging $p_0$ over all quotient projections $\F_q^{d+1} \to \AG(2, q)$ yields $p_0(S) \ge \frac{\max(0, 2 q - 1 - k)}{q(q + 1)}$ uniformly for all $q \ge 3, d \ge 2$; pairing with $(X - t)(X - t - 1) \ge 0$ and the exact out-of-plane avoidance bound $(1 + N_0(S_0)) f_{q, d_0}$ lifts critical line-free non-line drops by **$+29.0\%$** at $q = 8, k = 14$ ($\frac{487}{2628}$), **$+32.5\%$** at $q = 7, k = 12$ ($\frac{265}{1596}$), and **$+61.4\%$** at $q = 4, k = 8$ ($\frac{61}{252}$).
3. **Theorem 3 — Exact Determination $\lambda^*_q(d, 1) = c_q(d, 0)$ for ALL Prime Powers $q \ge 8$:**
   Single-piece PZ-weighted concave quadratic duals settle $q = 8$ across all $d \ge 2$ ($1.0694\times$ at $d = 2$, $1.0195\times$ for all $d \ge 3$), settling **44 of 48** prime powers in $[3, 151]$, **every** prime power $q \ge 8$ ($40{,}000\times$ below $320{,}000$), and **every power of $2 \ge 8$**, leaving **only $4$ prime powers open in all of mathematics**: $\{3, 4, 5, 7\}$.
4. **Theorem 4 — Sharpened Zero-Exception Universal $O(1)$-Constant $\Theta(q^{-2})$ Breaking:**
   - **ALL $q \ge 3$ and ALL $d \ge 2$ (zero exceptions):** $\lambda^*_q(d, 1) \le 1 - \frac{1}{q} - \frac{1}{12 q^2}$ (upgraded from $\frac{1}{19 q^2}$!)
   - **ALL $q \ge 4$:** $\frac{1}{10 q^2}$ ($d \ge 2$) and $\frac{2}{11 q^2}$ ($d \ge 3$)
   - **ALL $q \ge 5$:** $\frac{1}{4 q^2}$ ($d \ge 2$) and $\frac{3}{10 q^2}$ ($d \ge 3$)
   - **ALL $q \ge 7$:** $\frac{5}{7 q^2}$ ($d \ge 2$) and $\frac{3}{4 q^2}$ ($d \ge 3$)

## Verification & Reproducibility

### 1. Zero-Dependency Lean 4.31.0 Formalization (0 Mathlib, 0 `sorry`, 0 `Classical.choice`, 0 Hardcoded Drop Tables)
```bash
cd Lean4
lake build
lake env lean AuditAxioms.lean
```
All **20** audited theorems in `FiniteFieldAffineStatsQ8.MainTheorems` compile with **0 errors, 0 warnings, 0 `sorry`, and 0 uses of `Classical.choice`** (6 theorems with zero axioms, 1 with `[propext]` only, and 13 with `[propext, Quot.sound]`). All non-line drop profiles `dropC50` and contiguous dual stitching `checkStitching` are evaluated directly inside the Lean 4 kernel.

### 2. Dual AST-Audited Zero-Float Python Verifiers (Stdlib Only)
```bash
python3 verify_zero_float.py
python3 verify_independent.py
```
Both scripts self-audit their ASTs to enforce zero float literals, zero `float()` calls, and stdlib-only imports.

### 3. Figure & Manuscript
```bash
python3 generate_figures.py
pdflatex paper.tex && pdflatex paper.tex && pdflatex paper.tex
```

## License
MIT License — see [LICENSE](LICENSE).
