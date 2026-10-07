# HyperBus tap maps, from the hyperbus_timing report
import re
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

report, out = sys.argv[1], sys.argv[2]
html = open(report).read()

plt.rcParams.update({
    "pdf.fonttype": 42,
    "font.family": "serif",
    "font.serif": ["Liberation Serif", "DejaVu Serif"],
    "font.size": 8,
    "axes.linewidth": 0.5,
    "xtick.major.width": 0.5,
    "ytick.major.width": 0.5,
    "xtick.major.size": 2,
    "ytick.major.size": 2,
})


def slack(tip):
    m = re.search(r"([+-][\d.]+) ns$", tip)
    return float(m.group(1)) if m and "FAIL" not in tip else np.nan


maps = {}
for tip in re.findall(r'<td class="m[^"]*" data-tip="([^"]*)"', html):
    m = re.match(r"TX (\d+) / RX (\d+) · (\w+) · (.*)", tip)
    maps.setdefault(m[3], np.full((16, 16), np.nan))[int(m[1]), int(m[2])] = slack(tip)

cmap = plt.get_cmap("viridis").copy()
cmap.set_bad("#d62728")
vmax = 2.0

W, H = 7.1, 1.7
fig = plt.figure(figsize=(W, H))
side = 1.17 / H
left, right = 0.065, 0.895
step = (right - left - side * H / W) / 2

for col, corner in enumerate(("fast", "typ", "slow")):
    ax = fig.add_axes([left + col * step, 0.2, side * H / W, side])
    image = ax.imshow(maps[corner], cmap=cmap, vmin=0, vmax=vmax, origin="lower",
                      interpolation="nearest")
    ax.add_patch(Rectangle((12 - 0.5, 9 - 0.5), 1, 1, fill=False, ec="white", lw=1.0))
    ax.set_title(corner, pad=2)
    ax.set_xticks([0, 5, 10, 15])
    ax.set_yticks([0, 5, 10, 15])
    ax.set_xlabel("RX tap", labelpad=1)
    ax.set_ylabel("TX tap", labelpad=1)

cax = fig.add_axes([0.925, 0.4, 0.013, 0.49])
bar = fig.colorbar(image, cax=cax, extend="max")
bar.set_label("worst slack (ns)", labelpad=2, fontsize=7)
bar.ax.tick_params(labelsize=7)
bar.outline.set_linewidth(0.5)
cax.add_patch(Rectangle((0, -0.3), 1, 0.16, transform=cax.transAxes, clip_on=False,
                        color="#d62728"))
cax.text(0.5, -0.36, "fail", transform=cax.transAxes, ha="center", va="top", fontsize=7)

fig.savefig(out)
