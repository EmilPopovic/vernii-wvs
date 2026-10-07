# Standard-cell area by function, from the hierarchy-preserving synthesis of v75
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = sys.argv[1]

TOTAL = 168.555
groups = [  # label, kGE, fill, text color
    ("MMU and atomic unit", 10.891 + 1.579, "#2a78d6", "white"),
    ("External\nmemory", 23.828 + 8.885, "#eb6834", "white"),
    ("Base core", 18.735 + 14.492 + 10.823 + 3.812, "#bfbdb5", "#1f1f1d"),
    ("Peripherals, debug\nand buses", 47.512 + 15.329 + 12.668, "#7f7d76", "white"),
]
assert abs(sum(g[1] for g in groups) - TOTAL) < 0.01

plt.rcParams.update({
    "pdf.fonttype": 42,
    "font.family": "serif",
    "font.serif": ["Liberation Serif", "DejaVu Serif"],
    "font.size": 7,
})

fig, ax = plt.subplots(figsize=(3.5, 0.95))
fig.subplots_adjust(left=0.02, right=0.98, top=0.66, bottom=0.04)
left = 0.0
for i, (label, kge, fill, ink) in enumerate(groups):
    share = 100 * kge / TOTAL
    ax.barh(0, share, left=left, height=1.0, color=fill, edgecolor="white", linewidth=1.2)
    text = f"{label}\n{share:.1f} %"
    if i == 0:
        mid = left + share / 2
        ax.plot([mid, mid], [0.5, 0.78], color="#1f1f1d", linewidth=0.5, clip_on=False)
        ax.text(left, 0.84, text.replace("\n", ", "), ha="left", va="bottom", fontsize=7,
                color="#1f1f1d", clip_on=False)
    else:
        ax.text(left + share / 2, 0, text, ha="center", va="center", fontsize=7,
                color=ink, linespacing=1.1)
    left += share

ax.set_xlim(0, 100)
ax.set_ylim(-0.5, 0.5)
ax.axis("off")
fig.savefig(out)
