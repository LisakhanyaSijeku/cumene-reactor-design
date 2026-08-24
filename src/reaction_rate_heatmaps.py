"""Generate preliminary reaction-rate heatmaps for the cumene system.

The heatmaps show:
1. the rate of the desired benzene-propylene reaction,
2. the rate of the secondary cumene-propylene reaction, and
3. the relative contribution of Reaction 2.

For this preliminary screening calculation, composition progress is based on
Reaction 1 only. The detailed reactor design was subsequently evaluated in COCO
using the complete reaction set.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


# Conversion and temperature ranges used for the screening analysis
conversion = np.array([
    0.0,
    0.1,
    0.2,
    0.3,
    0.4,
    0.5,
    0.6,
    0.7,
    0.8,
    0.9,
    0.95,
    0.98,
    0.99,
    0.995,
    0.999,
])

temperatures_k = np.linspace(423, 523, 15)

temperature_grid, conversion_grid = np.meshgrid(
    temperatures_k,
    conversion,
)


# Feed concentration basis
molar_density_mol_m3 = 9325.1341

# Convert mol/m^3 to kmol/m^3
propylene_initial = (
    molar_density_mol_m3
    * 0.15947443
    / 1000
)

benzene_initial = (
    molar_density_mol_m3
    * 0.81316249
    / 1000
)

cumene_initial = (
    molar_density_mol_m3
    * 0.0014021317
    / 1000
)

dipb_initial = (
    molar_density_mol_m3
    * 5.9054047e-12
    / 1000
)


# Preliminary composition progression:
# Reaction 1 is assumed to determine the composition change.
propylene_concentration = (
    propylene_initial
    * (1 - conversion_grid)
)

benzene_concentration = (
    benzene_initial
    - propylene_initial * conversion_grid
)

cumene_concentration = (
    cumene_initial
    + propylene_initial * conversion_grid
)

dipb_concentration = (
    dipb_initial
    + 0 * conversion_grid
)


# Kinetic expressions
GAS_CONSTANT = 8.314  # J mol^-1 K^-1
REFERENCE_TEMPERATURE_K = 493.15

k1 = 5.5e-6 * np.exp(
    -(80000 / GAS_CONSTANT)
    * (
        1 / temperature_grid
        - 1 / REFERENCE_TEMPERATURE_K
    )
)

k2 = 4.95e-6 * np.exp(
    -(85000 / GAS_CONSTANT)
    * (
        1 / temperature_grid
        - 1 / REFERENCE_TEMPERATURE_K
    )
)

reaction_1_rate = (
    k1
    * propylene_concentration
    * benzene_concentration
)

reaction_2_rate = (
    k2
    * propylene_concentration
    * cumene_concentration
)


# Relative significance of Reaction 2
total_rate = reaction_1_rate + reaction_2_rate

reaction_2_fraction = np.divide(
    reaction_2_rate,
    total_rate,
    out=np.full_like(reaction_2_rate, np.nan),
    where=total_rate != 0,
)


KINETIC_T_MIN_K = 453.15
KINETIC_T_MAX_K = 493.15

FIGURE_PATH = (
    Path(__file__).resolve().parents[1]
    / "figures"
    / "reaction_rate_heatmaps.png"
)


fig, axes = plt.subplots(
    1,
    3,
    figsize=(19, 6),
    sharey=True,
    constrained_layout=True,
)


# Reaction 1
contour_1 = axes[0].contourf(
    conversion_grid,
    temperature_grid,
    reaction_1_rate,
    levels=20,
    cmap="viridis",
)

colorbar_1 = fig.colorbar(
    contour_1,
    ax=axes[0],
    pad=0.03,
    fraction=0.045,
)

colorbar_1.set_label(
    r"$r_1$ (kmol s$^{-1}$ kg$_{cat}^{-1}$)",
    labelpad=10,
)

axes[0].set_title("Rate of Reaction 1")
axes[0].set_xlabel("Propylene conversion, $X$")
axes[0].set_ylabel("Temperature (K)")


# Reaction 2
contour_2 = axes[1].contourf(
    conversion_grid,
    temperature_grid,
    reaction_2_rate,
    levels=20,
    cmap="plasma",
)

colorbar_2 = fig.colorbar(
    contour_2,
    ax=axes[1],
    pad=0.03,
    fraction=0.045,
)

colorbar_2.set_label(
    r"$r_2$ (kmol s$^{-1}$ kg$_{cat}^{-1}$)",
    labelpad=10,
)

axes[1].set_title("Rate of Reaction 2")
axes[1].set_xlabel("Propylene conversion, $X$")


# Relative significance of Reaction 2
contour_3 = axes[2].contourf(
    conversion_grid,
    temperature_grid,
    reaction_2_fraction,
    levels=np.linspace(
        np.nanmin(reaction_2_fraction),
        np.nanmax(reaction_2_fraction),
        20,
    ),
    cmap="coolwarm",
)

colorbar_3 = fig.colorbar(
    contour_3,
    ax=axes[2],
    pad=0.03,
    fraction=0.045,
)

colorbar_3.set_label(
    r"$r_2/(r_1+r_2)$",
    labelpad=10,
)

axes[2].set_title(
    "Relative Significance of Reaction 2"
)
axes[2].set_xlabel("Propylene conversion, $X$")


# Common formatting
for ax in axes:
    ax.set_xlim(0, 0.999)

    ax.tick_params(
        axis="both",
        labelsize=10,
    )

    ax.axhline(
        KINETIC_T_MIN_K,
        color="white",
        linestyle="--",
        linewidth=1.2,
    )

    ax.axhline(
        KINETIC_T_MAX_K,
        color="white",
        linestyle="--",
        linewidth=1.2,
    )


fig.savefig(
    FIGURE_PATH,
    dpi=300,
    bbox_inches="tight",
)

plt.show()