#!/usr/bin/env python3
"""Figures for the "what can be proved" section of the page (dark theme, English and French).
Run:  uv run --no-project --with numpy --with matplotlib python quantum_figs.py
Formulas are those proved in Lean at github.com/Jrbecart-uo/bgv-lean (Exits, Curvature, Quantum).
Numerical inputs (measured amplitude A_s, slow-roll relations, instant reheating) are modelling assumptions."""
import math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.dirname(os.path.abspath(__file__))
PLATE, INK, INK2, GRID, FILL = "#151831", "#e9e7f3", "#a3a1bd", "#2d3154", "#1d2142"
BLUE, ORANGE = "#338ced", "#e76624"          # validated pair on the plate surface
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": INK2,
    "axes.edgecolor": GRID, "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.axisbelow": True, "figure.facecolor": PLATE, "axes.facecolor": PLATE, "savefig.dpi": 140,
    "savefig.facecolor": PLATE,
})

T = {
 "en": dict(
  b_forbid="forbidden region\n(no classical universe this small)", b_class="classical universe:\nthe closed bounce",
  b_turn="turning point\n= smallest size of the bounce", b_hh="no-boundary (Hartle–Hawking):\ngrows through the barrier",
  b_t="tunnelling (Vilenkin):\ndecays through the barrier", b_beyond="beyond the barrier both\nbecome waves describing\nan expanding universe",
  b_y1="barrier", b_y2="size of the wave function\n(each scaled to peak at 1)", b_x="radius of the universe (1 = smallest size of the bounce)",
  b_foot="Schematic: the true exponent is about 10¹¹, so the real curves are far steeper.",
  w_hh="no-boundary\n(Hartle–Hawking)", w_t="tunnelling\n(Vilenkin)", w_flat="as flat as we observe", w_short="shortest inflation\nthat covers our horizon",
  w_ann="10^(−1.1 billion)", w_x="how long inflation lasted (e-folds)", w_y="relative weight, in powers of ten (billions)",
  c_lim="today's limit", c_next="next-generation surveys", c_floor="floor set by primordial fluctuations", c_ex="already excluded\nby observation",
  c_ef="{:.1f} e-folds", c_x="extra e-folds of inflation beyond the minimum (about 61)", c_y="curvature of space today",
  e_top=("The universe is expanding today", "Borde–Guth–Vilenkin: its past cannot be\nextended forever. It had a beginning, unless…"),
  e1=("Exit 1: flat or open space", "needs exotic energy\n(ρ + P < 0)\ndriving a bounce\nat some past time"),
  e2=("Exit 2: closed space", "needs curved space\nand vacuum-like energy\nat the bounce"),
  e3=("Exit 3: other physics", "not the same everywhere,\nor general relativity fails,\nor the edge is not\na real end"),
  e4=("What it costs", "if quantum fields limit\nnegative energy, the bounce\nlasts tens of Planck times:\nquantum gravity decides"),
  e5=("Can we see it?", "only if inflation lasted\nat most ~3 to 5 e-folds\nbeyond the minimum;\ndata lean the other way"),
  e6=("The quantum door", "tunnelling from nothing\ninto the closed bounce:\ntwo proposals with\nopposite predictions")),
 "fr": dict(
  b_forbid="région interdite\n(pas d'univers classique aussi petit)", b_class="univers classique :\nle rebond fermé",
  b_turn="point de retour\n= plus petite taille du rebond", b_hh="sans bord (Hartle–Hawking) :\ncroît à travers la barrière",
  b_t="effet tunnel (Vilenkin) :\ndécroît à travers la barrière", b_beyond="au-delà de la barrière,\nles deux deviennent\ndes ondes : un univers\nen expansion",
  b_y1="barrière", b_y2="taille de la fonction d'onde\n(maximum ramené à 1)", b_x="rayon de l'univers (1 = plus petite taille du rebond)",
  b_foot="Schéma : l'exposant réel vaut environ 10¹¹, les vraies courbes sont donc bien plus raides.",
  w_hh="sans bord\n(Hartle–Hawking)", w_t="effet tunnel\n(Vilenkin)", w_flat="aussi plat qu'observé", w_short="inflation la plus courte\ncouvrant notre horizon",
  w_ann="10^(−1,1 milliard)", w_x="durée de l'inflation (e-folds)", w_y="poids relatif, en puissances de dix (milliards)",
  c_lim="limite actuelle", c_next="relevés de prochaine génération", c_floor="plancher fixé par les fluctuations primordiales", c_ex="déjà exclu\npar l'observation",
  c_ef="{:.1f} e-folds", c_x="e-folds d'inflation au-delà du minimum (environ 61)", c_y="courbure de l'espace aujourd'hui",
  e_top=("L'univers est en expansion aujourd'hui", "Borde–Guth–Vilenkin : son passé ne peut pas être\nprolongé indéfiniment. Il a eu un début, sauf si…"),
  e1=("Issue 1 : espace plat ou ouvert", "il faut une énergie exotique\n(ρ + P < 0)\nprovoquant un rebond\ndans le passé"),
  e2=("Issue 2 : espace fermé", "il faut un espace courbe\net une énergie de type vide\nau moment du rebond"),
  e3=("Issue 3 : autre physique", "pas le même partout,\nou la relativité générale échoue,\nou le bord n'est pas\nune vraie fin"),
  e4=("Ce que cela coûte", "si les champs quantiques limitent\nl'énergie négative, le rebond dure\nquelques dizaines de temps de Planck :\nla gravité quantique décide"),
  e5=("Peut-on le voir ?", "seulement si l'inflation a duré\nau plus ~3 à 5 e-folds\nau-delà du minimum ;\nles données penchent de l'autre côté"),
  e6=("La porte quantique", "effet tunnel depuis rien\nvers le rebond fermé :\ndeux propositions aux\nprédictions opposées")),
}

def fig_barrier(L, t):
    x = np.linspace(0, 1.45, 600); U = x**2 * (1 - x**2)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8, 5.8), sharex=True, gridspec_kw={"hspace": 0.16})
    fig.subplots_adjust(top=0.97, left=0.11, right=0.97, bottom=0.14)
    a1.axvspan(0, 1, color=FILL, lw=0); a1.plot(x, U, color=INK, lw=2); a1.axhline(0, color=INK2, lw=0.8)
    a1.set_ylim(-0.75, 0.42); a1.set_ylabel(t["b_y1"])
    a1.text(0.36, -0.22, t["b_forbid"], ha="center", va="center", fontsize=10, color=INK2)
    a1.text(1.25, 0.36, t["b_class"], ha="center", va="top", fontsize=10, color=INK2)
    a1.annotate(t["b_turn"], xy=(1, 0), xytext=(0.62, -0.50), fontsize=10, color=INK, arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    S0 = 3.0; xb = np.linspace(0, 1, 300); S = S0 * (1 - (1 - xb**2) ** 1.5)
    a2.axvspan(0, 1, color=FILL, lw=0)
    a2.plot(xb, np.exp(S - S0), color=BLUE, lw=2); a2.plot(xb, np.exp(-S), color=ORANGE, lw=2)
    a2.text(0.04, 0.245, t["b_hh"], fontsize=10, color=INK, ha="left", va="center"); a2.plot([0.30, 0.42], [0.17, 0.125], color=BLUE, lw=0.8)
    a2.text(0.42, 0.90, t["b_t"], fontsize=10, color=INK, ha="left", va="center"); a2.plot([0.41, 0.31], [0.90, 0.80], color=ORANGE, lw=0.8)
    a2.text(1.23, 0.5, t["b_beyond"], ha="center", va="center", fontsize=9.5, color=INK2)
    a2.set_ylim(0, 1.08); a2.set_ylabel(t["b_y2"]); a2.set_xlabel(t["b_x"]); a2.set_xlim(0, 1.45)
    fig.text(0.11, 0.015, t["b_foot"], fontsize=8.5, color=INK2)
    fig.savefig(os.path.join(OUT, f"quantum_barrier.{L}.png")); plt.close(fig)

AS, NC = 2.1e-9, 60.0
def S_quad(N): return 2 * NC**2 / (AS * N)

def fig_weights(L, t):
    N = np.linspace(61, 69, 200); d = (S_quad(N) - S_quad(61.0)) / math.log(10) / 1e9
    fig, ax = plt.subplots(figsize=(8, 4.6)); fig.subplots_adjust(top=0.96, left=0.11, right=0.80, bottom=0.14)
    ax.plot(N, d, color=BLUE, lw=2); ax.plot(N, -d, color=ORANGE, lw=2); ax.axhline(0, color=INK2, lw=0.8)
    ax.text(69.1, d[-1], t["w_hh"], va="center", fontsize=10, color=INK); ax.text(69.1, -d[-1], t["w_t"], va="center", fontsize=10, color=INK)
    ax.axvline(63.76, color=INK2, lw=0.9, ls=(0, (4, 3)))
    ax.text(63.86, 2.75, t["w_flat"], fontsize=9.5, color=INK2, va="top"); ax.text(61.05, 2.75, t["w_short"], fontsize=9.5, color=INK2, va="top")
    ax.annotate(t["w_ann"], xy=(63.76, (S_quad(63.76) - S_quad(61)) / math.log(10) / 1e9), xytext=(65.2, -0.55), fontsize=10, color=INK,
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    ax.set_xlim(61, 69); ax.set_ylim(-3, 3); ax.set_xlabel(t["w_x"]); ax.set_ylabel(t["w_y"])
    fig.savefig(os.path.join(OUT, f"quantum_weights.{L}.png")); plt.close(fig)

def fig_curvature(L, t):
    x = np.linspace(0.05, 8, 400); om = 1 / (np.exp(2 * x) - 1)
    fig, ax = plt.subplots(figsize=(8, 4.6)); fig.subplots_adjust(top=0.96, left=0.11, right=0.96, bottom=0.14)
    ax.axvspan(0, 2.76, color=FILL, lw=0); ax.plot(x, om, color=BLUE, lw=2)
    for y, lab in ((4e-3, t["c_lim"]), (1e-3, t["c_next"]), (1e-4, t["c_floor"])):
        ax.axhline(y, color=INK2, lw=0.9, ls=(0, (4, 3))); ax.text(7.95, y * 1.25, lab, ha="right", va="bottom", fontsize=9.5, color=INK2)
        xe = 0.5 * math.log(1 + 1 / y); ax.plot([xe], [y], "o", ms=7, color=BLUE, mec=PLATE, mew=2)
        ax.text(xe - 0.12, y / 1.35, t["c_ef"].format(xe).replace(".", "," if L == "fr" else "."), fontsize=9.5, color=INK, va="top", ha="right")
    ax.text(1.38, 6e-1, t["c_ex"], ha="center", fontsize=9.5, color=INK2)
    ax.set_yscale("log"); ax.set_ylim(1e-6, 3); ax.set_xlim(0, 8); ax.set_xlabel(t["c_x"]); ax.set_ylabel(t["c_y"])
    fig.savefig(os.path.join(OUT, f"quantum_curvature.{L}.png")); plt.close(fig)

def fig_exits(L, t):
    fig, ax = plt.subplots(figsize=(8.6, 5.9)); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 100)
    fig.subplots_adjust(top=0.99, left=0.01, right=0.99, bottom=0.01)
    def box(x, y, w, h, hb, strong=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6,rounding_size=1.6", fc=FILL if strong else PLATE, ec=INK if strong else INK2, lw=1.4 if strong else 1.0))
        ax.text(x + w / 2, y + h - 3.4, hb[0], ha="center", va="top", fontsize=10, fontweight="bold", color=INK)
        ax.text(x + w / 2, y + h - 10.5, hb[1], ha="center", va="top", fontsize=8.8, color=INK2, linespacing=1.35)
    def arrow(x1, y1, x2, y2): ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=12, lw=1.0, color=INK2))
    box(23, 77, 54, 20, t["e_top"], strong=True)
    box(1, 39, 31, 29, t["e1"]); box(34.5, 39, 31, 29, t["e2"]); box(68, 39, 31, 29, t["e3"])
    for x in (16.5, 50, 83.5): arrow(50, 76.2, x, 68.8)
    box(1, 2, 31, 28, t["e4"]); box(34.5, 2, 31, 28, t["e5"]); box(68, 2, 31, 28, t["e6"])
    for x in (16.5, 50, 83.5): arrow(x, 39, x, 30.8)
    fig.savefig(os.path.join(OUT, f"quantum_exits.{L}.png")); plt.close(fig)

if __name__ == "__main__":
    for L, t in T.items():
        fig_exits(L, t); fig_barrier(L, t); fig_weights(L, t); fig_curvature(L, t)
    print("wrote 8 figures")
