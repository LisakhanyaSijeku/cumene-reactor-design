"""Plot equilibrium propylene conversion over temperature.

The equilibrium-conversion data were obtained from a COCO parametric study.
Two views are shown:
1. the full conversion scale, and
2. a high-conversion zoom to make the temperature dependence visible.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


temperatures_k = np.array([
    423.0,
    433.0,
    443.0,
    453.0,
    463.0,
    473.0,
    483.0,
    493.0,
    503.0,
    513.0,
    523.0,
])

equilibrium_conversion = np.array([
    0.99999988,
    0.99999977,
    0.99999958,
    0.99999924,
    0.99999868,
    0.99999769,
    0.99999619,
    0.99999349,
    0.99998912,
    0.99998205,
    0.99997053,
])

KINETIC_T_MIN_K = 453.15
KINETIC_T_MAX_K = 493.15

FIGURE_PATH = (
    Path(__file__).resolve().parents[1]
    / "figures"
    / "equilibrium_conversion.png"
)


fig, axes = plt.subplots(
    1,
    2,
    figsize=(13, 5),
    constrained_layout=True,
)

# Full conversion scale
axes[0].plot(
    temperatures_k,
    equilibrium_conversion,
    color="black",
    marker="o",
    linewidth=2.2,
    markersize=5,
    label="Equilibrium curve",
)

axes[0].axvspan(
    KINETIC_T_MIN_K,
    KINETIC_T_MAX_K,
    alpha=0.10,
    label="Kinetic-analysis region",
)

axes[0].set_xlim(
    temperatures_k.min(),
    temperatures_k.max(),
)
axes[0].set_ylim(0.0, 1.000005)
axes[0].set_title("Complete equilibrium-conversion plot")
axes[0].set_xlabel("Temperature (K)")
axes[0].set_ylabel(r"Equilibrium propylene conversion, $X_{eq}$")
axes[0].grid(alpha=0.25)
axes[0].legend(fontsize=8)

# High-conversion detail
axes[1].plot(
    temperatures_k,
    equilibrium_conversion,
    color="black",
    marker="o",
    linewidth=2.2,
    markersize=5,
    label="Equilibrium curve",
)

axes[1].axvspan(
    KINETIC_T_MIN_K,
    KINETIC_T_MAX_K,
    alpha=0.10,
    label="Kinetic-analysis region",
)

axes[1].set_xlim(
    temperatures_k.min(),
    temperatures_k.max(),
)
axes[1].set_ylim(0.999965, 1.000002)
axes[1].ticklabel_format(
    axis="y",
    style="plain",
    useOffset=False,
)
axes[1].set_title("High-conversion detail")
axes[1].set_xlabel("Temperature (K)")
axes[1].set_ylabel(r"Equilibrium propylene conversion, $X_{eq}$")
axes[1].grid(alpha=0.25)
axes[1].legend(fontsize=8)

fig.suptitle("Equilibrium Propylene Conversion", fontsize=14)

fig.savefig(
    FIGURE_PATH,
    dpi=300,
    bbox_inches="tight",
)

plt.show()