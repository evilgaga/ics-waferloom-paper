"""Fig. 9: measured cycles against model cycles for every Table 4 kernel setting the model prices.
Model = the cost_dag.predict value of the reported design (topk.json of batch13/19, SpMM from batch19; Cholesky n=128 from
experiments/fit_unified.json; apps: cycles per time step on 100x100 PEs, model = steady-state body of cost_dag.predict
(predict(unroll 2) - predict(unroll 1)) / 2, which is the same on every grid from 8x8 to 40x40; measured = batch22/batch24 CS-3,
(2T - T)/T at the slowest PE, heat with the fold placement; 2026-12-06).  Measured = Table 4 "ours" (kernels and apps: CS-3).

Self-contained: needs only Python 3 with matplotlib and numpy (pip install matplotlib numpy); the data are the
lists below, so editing a number and re-running is enough.  Run from the directory where the figure should land:
    python3 plot_fig9_model.py            -> fig9_model.pdf (used by the paper), fig9_model.svg, fig9_model.png
"""
import matplotlib
import numpy as np
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import rcParams

rcParams.update({"font.family": "sans-serif", "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7,
                 "ytick.labelsize": 7, "axes.spines.top": False, "axes.spines.right": False,
                 "xtick.direction": "out", "ytick.direction": "out", "svg.fonttype": "none",
                 "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.dpi": 400})

# (group, setting, model cycles, measured cycles)
K = [
 ("Cholesky", "n=64", 57608, 60533), ("Cholesky", "n=128", 169887, 173691),
 ("LU", "n=64", 50575, 51852), ("LU", "n=128", 166802, 177134),
 ("GEMV", "8x8, 64", 299.48, 220), ("GEMV", "8x8, 256", 631.68, 604), ("GEMV", "16x16, 256", 458.92, 351),
 ("SpMV", "plaw12", 6622, 6978), ("SpMV", "d05", 10476, 10411), ("SpMV", "R-MAT", 5902, 6243),
 ("SpMV", "west0497", 2341, 2114), ("SpMV", "dwt_512", 3829, 3700), ("SpMV", "4x4, plaw12", 10329, 10439),
 ("SpMM", "d05, N=8", 16520, 14967), ("SpMM", "d05, N=32", 26516, 18376),
 ("SpMM", "plaw12, N=8", 9205, 8900), ("SpMM", "plaw12, N=32", 15021, 12782),
]
# 2026-12-06: previous app points (batch21 small grids, simulator, totals over T steps), kept for reference:
# A = [
#  ("Heat", "4x6, 2x2", 18066, 14894), ("Heat", "8x8, 4x4", 27750, 18043), ("Heat", "8x8, 8x8", 57648, 36002),
#  ("Gray-Scott", "2x2, 4x4", 40183, 19410), ("Gray-Scott", "4x4, 4x4", 40183, 20290), ("Gray-Scott", "4x4, 8x8", 102642, 50970),
#  ("SWE", "8x8, 1x1", 64760, 30061), ("SWE", "2x2, 4x4", 110306, 73285), ("SWE", "8x8, 4x4", 128306, 87210),
# ]
A = [
 ("Heat", "t=2", 640.4, 528.7), ("Heat", "t=4", 894.7, 546.4), ("Heat", "t=8", 1811.7, 1025.8),
 ("Gray-Scott", "t=4", 3489.8, 1581.9), ("Gray-Scott", "t=8", 7098.6, 3310.3),
 ("SWE", "t=1", 1653.1, 628.0), ("SWE", "t=4", 2566.1, 1774.0),
]

# # 2026-12-07: previous scatter against model cycles, kept for reference:
# fig, ax = plt.subplots(figsize=(3.5, 2.6))
# lo, hi = 150, 3e6
# ax.axhspan(1 / 1.1, 1.1, color="#e9e9e9", lw=0, zorder=0)
# ax.axhline(1, color="#555555", lw=0.7, zorder=1)
# style = {"Cholesky": ("o", "#0072B2"), "LU": ("s", "#009E73"), "GEMV": ("^", "#E69F00"),
#          "SpMV": ("D", "#CC79A7"), "SpMM": ("v", "#56B4E9")}
# for g, (mk, c) in style.items():
#     pts = [(m, x / m) for gg, s_, m, x in K if gg == g]
#     ax.scatter([p[0] for p in pts], [p[1] for p in pts], marker=mk, s=20, color=c, edgecolor="white",
#                linewidth=0.4, zorder=3, label=g)
# # 2026-12-07: the paper reports kernels only; the application points A are kept above but not plotted.
# # amk = {"Heat": "o", "Gray-Scott": "s", "SWE": "^"}
# # for g, mk in amk.items():
# #     pts = [(m, x / m) for gg, s_, m, x in A if gg == g]
# #     ax.scatter([p[0] for p in pts], [p[1] for p in pts], marker=mk, s=20, facecolor="white",
# #                edgecolor="#B03A2E", linewidth=0.9, zorder=3, label=g)
# ax.set_xscale("log"); ax.set_yscale("log")
# ax.set_xlim(lo, hi); ax.set_ylim(0.6, 1.4)
# yt = [0.6, 0.7, 0.8, 0.9, 1, 1.1, 1.25, 1.4]
# ax.set_yticks(yt); ax.set_yticklabels([f"{v:g}" for v in yt])
# ax.minorticks_off()
# ax.set_xlabel("Model cycles"); ax.set_ylabel("Measured / model")
# ax.text(1.5e6, 1.11, "\u00b110%", fontsize=6.5, color="#777777", va="bottom", ha="center")
# h, l = ax.get_legend_handles_labels()
# from matplotlib.lines import Line2D
# blank = Line2D([], [], linestyle="none", marker="none")
# leg = ax.legend([blank] + h[:5], ["Kernels (CS-3)"] + l[:5],
#                 loc="lower right", bbox_to_anchor=(1.0, 0.04), fontsize=6.5, frameon=False, handletextpad=0.1,
#                 labelspacing=0.12, borderaxespad=0.05, handlelength=1.2)
# # Group titles flush with the marker column: shift left by handlelength + handletextpad (in font sizes).
# # set_position takes renderer pixels, so the shift is converted at the dpi of each output file.
# def flush_titles(dpi):
#     for t in (leg.get_texts()[0],):
#         t.set_position((-(1.2 + 0.1) * 6.5 * dpi / 72, 0))
# flush_titles(72); fig.savefig("fig9_model.svg"); fig.savefig("fig9_model.pdf")
# flush_titles(rcParams["savefig.dpi"]); fig.savefig("fig9_model.png")
# 2026-12-07: strip plot grouped by kernel class (the x axis is the kernel class, not model cycles).
fig, ax = plt.subplots(figsize=(3.5, 1.9))
ax.axhspan(1 / 1.1, 1.1, color="#e9e9e9", lw=0, zorder=0)
ax.axhline(1, color="#555555", lw=0.7, zorder=1)
style = {"Cholesky": ("o", "#0072B2"), "LU": ("s", "#009E73"), "GEMV": ("^", "#E69F00"),
         "SpMV": ("D", "#CC79A7"), "SpMM": ("v", "#56B4E9")}
for i, (g, (mk, c)) in enumerate(style.items()):
    v = [x / m for gg, s_, m, x in K if gg == g]
    j = np.linspace(-0.15, 0.15, len(v)) if len(v) > 1 else np.zeros(1)
    ax.scatter(i + j, v, marker=mk, s=22, color=c, edgecolor="white", linewidth=0.4, zorder=3)
ax.set_xticks(range(len(style))); ax.set_xticklabels(list(style)); ax.tick_params(axis="x", length=0)
ax.set_xlim(-0.5, len(style) - 0.5)
ax.set_ylim(0.62, 1.12); ax.set_ylabel("Measured / model")
ax.text(len(style) - 0.55, 1.1, "\u00b110%", fontsize=6.5, color="#777777", va="bottom", ha="right")
fig.savefig("fig9_model.svg"); fig.savefig("fig9_model.pdf"); fig.savefig("fig9_model.png")
