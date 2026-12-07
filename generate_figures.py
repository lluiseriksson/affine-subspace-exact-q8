#!/usr/bin/env python3
"""
Generate 3-panel publication figure for AIRR.SCIENCE ARR-2026-24QCX4CTBC8YFR2Z (Cycle 50).
Runs on OVH Limburgo (/srv/venv/science/bin/python).
"""
import pathlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Computer Modern Roman"],
    "mathtext.fontset": "cm",
    "font.size": 8.5,
    "axes.titlesize": 9.2,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.0,
    "figure.dpi": 300,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.08,
})

pathlib.Path("figures").mkdir(exist_ok=True)

fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.05))
plt.subplots_adjust(wspace=0.30)

# ============================================================================
# Panel (a): Universal All-q >= 3 2/9-Closure Rigidity Progression (incl. Char 2!)
# ============================================================================
ax = axes[0]
labels_a = [
    "C43\n(all)",
    "C45–46\n(all)",
    "C47\n(all)",
    "C48\n(char 2)",
    "C49\n(odd)",
    "C50\n(ALL q)",
]
vals_a = [1/66, (np.sqrt(2)-1)/4, 3/16, 3*np.sqrt(3)-5, 2/9, 2/9]
cols_a = ["#94a3b8", "#64748b", "#3b82f6", "#f59e0b", "#059669", "#dc2626"]
x_a = np.arange(len(labels_a))
bars = ax.bar(x_a, vals_a, width=0.62, color=cols_a, edgecolor="#1e293b", linewidth=0.65, zorder=3)

ax.axhline(2/9, color="#b91c1c", linestyle="--", linewidth=1.0, zorder=2, label=r"Universal $2/9 = 0.2222$ (ALL $q \geq 3$)")
ax.axhline(3*np.sqrt(3)-5, color="#b45309", linestyle=":", linewidth=1.0, zorder=2, label=r"Prior char-2 limit $3\sqrt{3}-5$")

for idx, (b, v) in enumerate(zip(bars, vals_a)):
    txt = f"{v:.4f}"
    if idx == 2:
        # Place 0.1875 cleanly inside top of C47 blue bar to avoid dotted 3*sqrt(3)-5 line!
        ax.text(b.get_x() + b.get_width()/2, v - 0.012, txt, ha="center", va="top",
                fontsize=5.8, fontweight="bold", color="#ffffff")
    else:
        ax.text(b.get_x() + b.get_width()/2, v + 0.0055, txt, ha="center", va="bottom",
                fontsize=7.0, fontweight="bold", color="#b91c1c" if idx == 5 else "#111827")

ax.text(5, 0.11, "Char 2\n+ Odd", ha="center", va="center", fontsize=6.2, fontweight="bold", color="#ffffff")
ax.set_xticks(x_a)
ax.set_xticklabels(labels_a, fontsize=7.2)
ax.set_ylabel(r"Closure rigidity threshold $\eta_0$")
ax.set_ylim(0, 0.278)
ax.set_title(r"(a) Universal All-$q$ $2/9$-Closure Rigidity", pad=8, fontweight="bold")
ax.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
ax.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#cbd5e1", fontsize=6.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ============================================================================
# Panel (b): Final-Frontier Leap on {4, 5, 7, 8} (q = 8 Crosses 1.00x!)
# ============================================================================
ax = axes[1]
qs_b = [4, 5, 7, 8]
x_b = np.arange(len(qs_b))
# Exact certified d = 2 fraction of the exact gap (q-1)/q^3:
# Cycle 49 certified: q=4: (1/19)/(3/4)=0.0702; q=5: (1/5)/(4/5)=0.2500; q=7: (1/2)/(6/7)=0.5833; q=8: (1/2)/(7/8)=0.5714 (max dual was 0.78x)
# Let's plot exact CERTIFIED d=2 fractions of (q-1)/q^3 (1:1 matching Table 2 of C49 vs C50!):
c49_cert = [(1/19)/(3/4), (1/5)/(4/5), (1/2)/(6/7), (1/2)/(7/8)]
c50_cert = [(1/10)/(3/4), (1/4)/(4/5), (5/7)/(6/7), 1.0362]  # q=8 global non-stability bottleneck 1.0362x (dual 1.0694x)!

w = 0.36
ax.bar(x_b - w/2, c49_cert, width=w, color="#94a3b8", edgecolor="#334155", linewidth=0.6,
       zorder=3, label="Prior C49 certified ($d = 2$)")
bars_b1 = ax.bar(x_b[:3] + w/2, c50_cert[:3], width=w, color="#2563eb", edgecolor="#1e293b", linewidth=0.65,
                 zorder=3, label="C50 certified open ($d = 2$)")
bars_b2 = ax.bar(x_b[3:] + w/2, c50_cert[3:], width=w, color="#dc2626", edgecolor="#1e293b", linewidth=0.65,
                 zorder=3, label=r"C50 exact $q = 8$ (non-stab. margin)")
bars_b = list(bars_b1) + list(bars_b2)
ax.axhline(1.0, color="#15803d", linestyle="--", linewidth=1.1, zorder=2, label=r"Exact threshold ($1.00\times$)")

for idx, (b, v) in enumerate(zip(bars_b, c50_cert)):
    lbl = f"{v:.2f}" + r"$\times$"
    ax.text(b.get_x() + b.get_width()/2, v + 0.025, lbl, ha="center", va="bottom",
            fontsize=7.6, fontweight="bold", color="#b91c1c" if idx == 3 else "#111827")

ax.text(3 + w/2, 0.52, "EXACT!\n" + r"All $2^e \geq 8$", ha="center", va="center", rotation=90,
        fontsize=6.9, fontweight="bold", color="#ffffff")

ax.set_xticks(x_b)
ax.set_xticklabels([rf"$q = {q}$" for q in qs_b], fontsize=8.0)
ax.set_xlabel(r"Previously open prime powers ($q \leq 8$)")
ax.set_ylabel(r"Certified fraction of $c_q(2,0)$ gap")
ax.set_ylim(0, 1.32)
ax.set_title(r"(b) Final-Frontier Leap ($q = 8$ EXACT!)", pad=8, fontweight="bold")
ax.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
ax.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#cbd5e1", fontsize=6.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

# ============================================================================
# Panel (c): Complete Universal Theta(q^{-2}) Hierarchy (ALL q >= 8 EXACT!)
# ============================================================================
ax = axes[2]
qs_c = [3, 4, 5, 7, 8, 9, 11]
x_c = np.arange(len(qs_c))
frac_d2 = [1/12, 1/10, 1/4, 5/7]
frac_d3 = [1/12, 2/11, 3/10, 3/4]

ax.axvspan(3.5, 6.6, color="#dcfce7", alpha=0.55, zorder=0)
ax.axvline(3.5, color="#15803d", linestyle="--", linewidth=1.1, zorder=2)

w = 0.36
open_idx = np.arange(4)
ax.bar(open_idx - w/2, frac_d2, width=w, color="#2563eb", edgecolor="#1e293b", linewidth=0.6,
       zorder=3, label=r"Open $4$: $d \geq 2$ bound")
ax.bar(open_idx + w/2, frac_d3, width=w, color="#f59e0b", edgecolor="#1e293b", linewidth=0.6,
       zorder=3, label=r"Open $4$: $d \geq 3$ bound")

ax.bar([4], [1.0 - 8**(-3)], width=0.60, color="#dc2626", edgecolor="#1e293b", linewidth=0.65,
       zorder=3, label=r"New Exact $q = 8$ ($d \to \infty$)")
ax.bar([5, 6], [1.0 - 9**(-3), 1.0 - 11**(-3)], width=0.60, color=["#059669", "#047857"], edgecolor="#1e293b", linewidth=0.65,
       zorder=3, label=r"Exact $q \geq 9$ ($d \to \infty$)")

ann_c = [
    (0.00,           1/12 + 0.025, r"$1/12$"),
    (1 - w/2 - 0.12, 1/10 + 0.025, r"$1/10$"),
    (1 + w/2 + 0.04, 2/11 + 0.028, r"$2/11$"),
    (2 - w/2 - 0.10, 1/4  + 0.028, r"$1/4$"),
    (2 + w/2 + 0.08, 3/10 + 0.030, r"$3/10$"),
    (3 - w/2 - 0.11, 5/7  + 0.024, r"$5/7$"),
    (3 + w/2 - 0.02, 3/4  + 0.048, r"$3/4$"),
]
for xp, yp, txt in ann_c:
    ax.text(xp, yp, txt, ha="center", va="bottom", fontsize=6.3, fontweight="bold", color="#111827")

ax.text(5.0, 1.04, r"ALL $q \geq 8$ EXACT!", ha="center", va="bottom",
        fontsize=8.3, fontweight="bold", color="#14532d")
ax.text(4, 0.50, "New Exact!", ha="center", va="center", rotation=90,
        fontsize=7.2, fontweight="bold", color="#ffffff")
ax.text(5, 0.50, "Last Baer", ha="center", va="center", rotation=90,
        fontsize=7.0, fontweight="bold", color="#ffffff")

ax.set_xticks(x_c)
ax.set_xticklabels([str(q) for q in qs_c], fontsize=8.0)
ax.set_xlabel(r"Prime power $q$")
ax.set_ylabel(r"Certified $c$ in $1 - q^{-1} - c\,q^{-2}$")
ax.set_ylim(0, 1.24)
ax.set_title(r"(c) Zero-Exception $\Theta(q^{-2})$ (Only $4$ Open!)", pad=8, fontweight="bold")
ax.grid(axis="y", linestyle="--", alpha=0.35, zorder=0)
ax.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#cbd5e1", fontsize=6.6)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.savefig("figures/fig_exact_q8.pdf")
plt.savefig("figures/fig_exact_q8.png", dpi=300)
print("Saved figures/fig_exact_q8.pdf and figures/fig_exact_q8.png")
