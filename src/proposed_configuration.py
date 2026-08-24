"""Visualise the preliminary two-reactor configuration with interstage cooling.

This Stage A screening configuration was proposed after the adiabatic operating
analysis showed that one stage could theoretically reach the required
propylene conversion, but with only a small temperature margin below the
upper kinetic limit.

The preliminary design splits the temperature rise across two adiabatic
reactors with cooling back to the minimum kinetic temperature between stages.

Detailed COCO modelling later refined the design to a three-bed configuration.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


# ---------------------------------------------------------------------------
# Equilibrium conversion data from COCO
# ---------------------------------------------------------------------------

equilibrium_temperature_k = np.array([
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


# ---------------------------------------------------------------------------
# Preliminary Stage A operating conditions
# ---------------------------------------------------------------------------

KINETIC_T_MIN_K = 453.15
KINETIC_T_MAX_K = 493.15
REQUIRED_CONVERSION = 0.999

# Reactor 1
reactor_1_inlet_conversion = 0.0
reactor_1_inlet_temperature_k = KINETIC_T_MIN_K

reactor_1_outlet_conversion = 0.80
reactor_1_outlet_temperature_k = 482.37

# Interstage cooling occurs at constant conversion
cooled_conversion = reactor_1_outlet_conversion
cooled_temperature_k = KINETIC_T_MIN_K

# Reactor 2
reactor_2_outlet_conversion = REQUIRED_CONVERSION
reactor_2_outlet_temperature_k = 460.42


# ---------------------------------------------------------------------------
# Generate operating-line coordinates
# ---------------------------------------------------------------------------

reactor_1_conversion = np.linspace(
    reactor_1_inlet_conversion,
    reactor_1_outlet_conversion,
    200,
)

reactor_1_temperature_k = np.linspace(
    reactor_1_inlet_temperature_k,
    reactor_1_outlet_temperature_k,
    200,
)

reactor_2_conversion = np.linspace(
    cooled_conversion,
    reactor_2_outlet_conversion,
    200,
)

reactor_2_temperature_k = np.linspace(
    cooled_temperature_k,
    reactor_2_outlet_temperature_k,
    200,
)


FIGURE_PATH = (
    Path(__file__).resolve().parents[1]
    / "figures"
    / "preliminary_two_reactor_configuration.png"
)


# ---------------------------------------------------------------------------
# Plot
# ---------------------------------------------------------------------------

fig, ax = plt.subplots(
    figsize=(9, 6)
)


# Equilibrium curve
ax.plot(
    equilibrium_temperature_k,
    equilibrium_conversion,
    color="black",
    marker="o",
    markersize=4,
    linewidth=2,
    label="Equilibrium curve",
)


# Reactor 1 operating line
ax.plot(
    reactor_1_temperature_k,
    reactor_1_conversion,
    linewidth=2.5,
    label="Reactor 1",
)


# Interstage cooling at constant conversion
ax.plot(
    [
        reactor_1_outlet_temperature_k,
        cooled_temperature_k,
    ],
    [
        reactor_1_outlet_conversion,
        cooled_conversion,
    ],
    linestyle="--",
    linewidth=2.5,
    label="Interstage cooling",
)


# Reactor 2 operating line
ax.plot(
    reactor_2_temperature_k,
    reactor_2_conversion,
    linewidth=2.5,
    label="Reactor 2",
)


# Required operating point
ax.scatter(
    reactor_2_outlet_temperature_k,
    reactor_2_outlet_conversion,
    s=70,
    zorder=5,
    label="Required operating point",
)


# Valid kinetic-temperature range
ax.axvspan(
    KINETIC_T_MIN_K,
    KINETIC_T_MAX_K,
    alpha=0.08,
    label="Valid kinetic region",
)


# Required conversion
ax.axhline(
    REQUIRED_CONVERSION,
    linestyle=":",
    linewidth=1.5,
    label=r"Required conversion, $X=0.999$",
)


# Temperature limits
ax.axvline(
    KINETIC_T_MIN_K,
    color="grey",
    linestyle="--",
    linewidth=1,
)

ax.axvline(
    KINETIC_T_MAX_K,
    color="grey",
    linestyle=":",
    linewidth=1,
)


# ---------------------------------------------------------------------------
# Formatting
# ---------------------------------------------------------------------------

ax.set_title(
    "Preliminary Two-Reactor Configuration with Interstage Cooling"
)

ax.set_xlabel(
    "Temperature (K)"
)

ax.set_ylabel(
    "Propylene conversion, X"
)

ax.set_xlim(
    423,
    523,
)

ax.set_ylim(
    0,
    1.000005,
)

ax.grid(
    alpha=0.25
)

ax.legend(
    loc="lower right",
    fontsize=8,
)

fig.tight_layout()

fig.savefig(
    FIGURE_PATH,
    dpi=300,
    bbox_inches="tight",
)

plt.show()