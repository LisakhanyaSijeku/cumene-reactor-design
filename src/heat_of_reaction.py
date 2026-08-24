"""Plot heat of reaction data for the three cumene reaction pathways.

The temperature-dependent reaction enthalpies were obtained from the
process-simulation data used in the reactor design study. The shaded region
shows the kinetic temperature range used for the reactor analysis.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


temperatures_k = np.array([
    423, 433, 443, 453, 463, 473,
    483, 493, 503, 513, 523
])

heat_reaction_1 = np.array([
    -106.002, -105.983, -105.966, -105.954,
    -105.953, -105.967, -106.005, -106.080,
    -106.208, -106.426, -106.808
])

heat_reaction_2 = np.array([
    -108.854, -108.776, -108.691, -108.602,
    -108.509, -108.415, -108.319, -108.225,
    -108.133, -108.045, -107.963
])

heat_reaction_3 = np.array([
    2.852017, 2.792847, 2.725518, 2.647823,
    2.556668, 2.447601, 2.313983, 2.145411,
    1.924398, 1.618336, 1.154831
])

KINETIC_T_MIN_K = 453.15
KINETIC_T_MAX_K = 493.15

FIGURE_PATH = Path(__file__).resolve().parents[1] / "figures" / "heat_of_reaction.png"


fig, ax = plt.subplots(figsize=(8, 5))

ax.plot(
    temperatures_k,
    heat_reaction_1,
    marker="o",
    linewidth=2,
    label="Reaction 1",
)

ax.plot(
    temperatures_k,
    heat_reaction_2,
    marker="s",
    linewidth=2,
    label="Reaction 2",
)

ax.plot(
    temperatures_k,
    heat_reaction_3,
    marker="^",
    linewidth=2,
    label="Reaction 3",
)

ax.axvspan(
    KINETIC_T_MIN_K,
    KINETIC_T_MAX_K,
    alpha=0.10,
    label="Valid kinetic region",
)

ax.set_title("Heat of Reaction vs Temperature")
ax.set_xlabel("Temperature (K)")
ax.set_ylabel(r"Heat of reaction, $\Delta H_r$ (kJ mol$^{-1}$)")
ax.grid(alpha=0.3)
ax.legend()

fig.tight_layout()
fig.savefig(FIGURE_PATH, dpi=300, bbox_inches="tight")

plt.show()