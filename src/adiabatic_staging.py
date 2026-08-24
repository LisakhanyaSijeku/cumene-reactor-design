"""Adiabatic reactor staging analysis for the cumene system.

This preliminary screening model evaluates successive adiabatic reactor stages
with interstage cooling back to the minimum kinetic temperature.

For each stage, the calculation checks which condition is reached first:
- the required propylene conversion,
- the equilibrium limit, or
- the maximum kinetic temperature.

If another stage is required, the stream is assumed to be cooled back to the
minimum inlet temperature at constant conversion before entering the next bed.

The detailed reactor design was subsequently evaluated in COCO.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


# ---------------------------------------------------------------------------
# Equilibrium data from COCO
# ---------------------------------------------------------------------------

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


# ---------------------------------------------------------------------------
# Heat of reaction from COCO Gibbs-reactor results
# ---------------------------------------------------------------------------

gibbs_heat_duty = np.array([
    -4959033.8,
    -4462733.2,
    -3953873.9,
    -3431767.4,
    -2895509.8,
    -2343890.7,
    -1775246.4,
    -1187204.4,
    -576224.3,
    63352.912,
    741539.78,
])

propylene_feed_mol_s = 183.35201 * 1000 / 3600

propylene_reacted = (
    propylene_feed_mol_s
    * equilibrium_conversion
)

heat_of_reaction = (
    gibbs_heat_duty
    / propylene_reacted
)

average_heat_of_reaction = np.mean(
    heat_of_reaction
)


# ---------------------------------------------------------------------------
# Heat-capacity data, J/(mol K)
# ---------------------------------------------------------------------------

heat_capacity_propylene = np.array([
    87.069325,
    88.472826,
    89.879521,
    91.285863,
    92.689010,
    94.086674,
    95.477002,
    96.858492,
    98.229925,
    99.590308,
])

heat_capacity_benzene = np.array([
    166.44194,
    171.86575,
    177.81313,
    184.51436,
    192.35531,
    202.04389,
    215.06381,
    235.27544,
    278.15508,
    328.17126,
])

heat_capacity_cumene = np.array([
    261.66167,
    267.43458,
    273.29416,
    279.26885,
    285.39672,
    291.72921,
    298.33695,
    305.31936,
    312.82100,
    321.06118,
])

heat_capacity_dipb = np.array([
    362.94914,
    370.10254,
    377.25833,
    384.43063,
    391.63668,
    398.89769,
    406.24006,
    413.69712,
    421.31157,
    429.13918,
])

heat_capacity_inert = np.array([
    102.59164,
    104.33649,
    106.08379,
    107.82930,
    109.56730,
    111.30243,
    113.02536,
    114.73685,
    116.43610,
    118.12059,
])

average_heat_capacities = np.array([
    np.mean(heat_capacity_propylene),
    np.mean(heat_capacity_benzene),
    np.mean(heat_capacity_cumene),
    np.mean(heat_capacity_dipb),
    np.mean(heat_capacity_inert),
])


# ---------------------------------------------------------------------------
# Feed concentrations and mixture heat capacity
# ---------------------------------------------------------------------------

molar_density_mol_m3 = 9325.1341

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

inert_initial = (
    molar_density_mol_m3
    * 0.025960953
    / 1000
)

feed_concentrations = np.array([
    propylene_initial,
    benzene_initial,
    cumene_initial,
    dipb_initial,
    inert_initial,
])

theta = (
    feed_concentrations
    / propylene_initial
)

# Preliminary screening assumption: delta Cp = 0
mixture_heat_capacity = np.dot(
    theta,
    average_heat_capacities,
)

adiabatic_slope = (
    -mixture_heat_capacity
    / average_heat_of_reaction
)


# ---------------------------------------------------------------------------
# Operating constraints
# ---------------------------------------------------------------------------

KINETIC_T_MIN_K = 453.15
KINETIC_T_MAX_K = 493.15
REQUIRED_CONVERSION = 0.999

MAXIMUM_STAGES = 20

FIGURE_PATH = (
    Path(__file__).resolve().parents[1]
    / "figures"
    / "adiabatic_staging_analysis.png"
)


def equilibrium_conversion_at_temperature(temperature_k):
    """Interpolate the COCO equilibrium-conversion data."""
    return np.interp(
        temperature_k,
        equilibrium_temperature_k,
        equilibrium_conversion,
    )


def operating_conversion(temperature_k, initial_conversion):
    """Calculate conversion along an adiabatic operating line."""
    return (
        initial_conversion
        + adiabatic_slope
        * (temperature_k - KINETIC_T_MIN_K)
    )


# ---------------------------------------------------------------------------
# Evaluate successive adiabatic stages with interstage cooling
# ---------------------------------------------------------------------------

stages = []
initial_conversion = 0.0

for stage_number in range(1, MAXIMUM_STAGES + 1):

    trial_temperature = np.linspace(
        KINETIC_T_MIN_K,
        KINETIC_T_MAX_K,
        20000,
    )

    trial_conversion = operating_conversion(
        trial_temperature,
        initial_conversion,
    )

    trial_equilibrium = (
        equilibrium_conversion_at_temperature(
            trial_temperature
        )
    )

    equilibrium_hits = np.where(
        trial_conversion >= trial_equilibrium
    )[0]

    required_hits = np.where(
        trial_conversion >= REQUIRED_CONVERSION
    )[0]

    candidate_limits = []

    if equilibrium_hits.size:
        candidate_limits.append(
            (
                int(equilibrium_hits[0]),
                "equilibrium",
            )
        )

    if required_hits.size:
        candidate_limits.append(
            (
                int(required_hits[0]),
                "required conversion",
            )
        )

    # Select whichever physical/design limit is reached first.
    if candidate_limits:
        end_index, limiting_condition = min(
            candidate_limits,
            key=lambda item: item[0],
        )

        stage_end_temperature = (
            trial_temperature[end_index]
        )

        if limiting_condition == "equilibrium":
            stage_end_conversion = (
                trial_equilibrium[end_index]
            )
        else:
            stage_end_conversion = (
                REQUIRED_CONVERSION
            )

    else:
        stage_end_temperature = (
            KINETIC_T_MAX_K
        )

        stage_end_conversion = (
            operating_conversion(
                stage_end_temperature,
                initial_conversion,
            )
        )

        limiting_condition = (
            "maximum temperature"
        )

    stage_temperature = np.linspace(
        KINETIC_T_MIN_K,
        stage_end_temperature,
        5000,
    )

    stage_conversion = operating_conversion(
        stage_temperature,
        initial_conversion,
    )

    stage_conversion = np.minimum(
        stage_conversion,
        equilibrium_conversion_at_temperature(
            stage_temperature
        ),
    )

    # Make the final point exactly equal to the selected constraint.
    stage_conversion[-1] = stage_end_conversion

    stages.append({
        "number": stage_number,
        "temperature": stage_temperature,
        "conversion": stage_conversion,
        "start_conversion": initial_conversion,
        "end_conversion": stage_end_conversion,
        "end_temperature": stage_end_temperature,
        "limiting_condition": limiting_condition,
    })

    print(
        f"Stage {stage_number}: "
        f"X_start = {initial_conversion:.8f}, "
        f"X_end = {stage_end_conversion:.8f}, "
        f"T_end = {stage_end_temperature:.3f} K, "
        f"limit = {limiting_condition}"
    )

    # Stop once the required conversion has been reached.
    if stage_end_conversion >= REQUIRED_CONVERSION:
        break

    if stage_end_conversion <= initial_conversion:
        raise RuntimeError(
            "The staging calculation made no conversion progress."
        )

    # Interstage cooling assumption:
    # cool back to the minimum kinetic temperature at constant conversion.
    initial_conversion = stage_end_conversion


# ---------------------------------------------------------------------------
# Determine the operating point where required conversion is reached
# ---------------------------------------------------------------------------

required_temperature_k = None
required_stage_number = None

for stage in stages:

    if (
        stage["conversion"][0]
        <= REQUIRED_CONVERSION
        <= stage["conversion"][-1]
    ):

        required_temperature_k = np.interp(
            REQUIRED_CONVERSION,
            stage["conversion"],
            stage["temperature"],
        )

        required_stage_number = (
            stage["number"]
        )

        break


if required_temperature_k is not None:

    temperature_margin_k = (
        KINETIC_T_MAX_K
        - required_temperature_k
    )

    print()
    print("Design-screening result")
    print("-" * 40)

    print(
        f"Required conversion reached in stage "
        f"{required_stage_number}."
    )

    print(
        f"Required conversion: "
        f"{REQUIRED_CONVERSION:.6f}"
    )

    print(
        f"Temperature at required conversion: "
        f"{required_temperature_k:.3f} K"
    )

    print(
        f"Temperature at required conversion: "
        f"{required_temperature_k - 273.15:.2f} °C"
    )

    print(
        f"Margin to upper kinetic limit: "
        f"{temperature_margin_k:.2f} K"
    )

else:

    print(
        "Required conversion was not reached "
        "within the allowed number of stages."
    )


# ---------------------------------------------------------------------------
# Plot full and high-conversion views
# ---------------------------------------------------------------------------

fig, axes = plt.subplots(
    1,
    2,
    figsize=(16, 6),
    constrained_layout=True,
)

colours = [
    "tab:blue",
    "tab:orange",
    "tab:green",
    "tab:purple",
]


def add_common_plot_elements(ax):
    """Add equilibrium and operating constraints."""

    ax.plot(
        equilibrium_temperature_k,
        equilibrium_conversion,
        color="black",
        linewidth=2.5,
        marker="o",
        markersize=4,
        label="Equilibrium curve",
        zorder=5,
    )

    ax.axhline(
        REQUIRED_CONVERSION,
        color="red",
        linestyle="--",
        linewidth=1.8,
        label="Required conversion, X = 0.999",
    )

    ax.axvspan(
        KINETIC_T_MIN_K,
        KINETIC_T_MAX_K,
        color="green",
        alpha=0.08,
        label="Valid kinetic region",
    )

    ax.axvline(
        KINETIC_T_MIN_K,
        color="grey",
        linestyle="--",
        linewidth=1.2,
    )

    ax.axvline(
        KINETIC_T_MAX_K,
        color="grey",
        linestyle=":",
        linewidth=1.2,
    )

    ax.set_xlabel("Temperature (K)")
    ax.set_ylabel("Propylene conversion, X")
    ax.grid(alpha=0.3)


for ax in axes:
    add_common_plot_elements(ax)


# ---------------------------------------------------------------------------
# Full stage-by-stage plot
# ---------------------------------------------------------------------------

for index, stage in enumerate(stages):

    colour = colours[
        index % len(colours)
    ]

    axes[0].plot(
        stage["temperature"],
        stage["conversion"],
        color=colour,
        linewidth=2.5,
        label=(
            f"Adiabatic stage "
            f"{stage['number']}"
        ),
    )

    # Show interstage cooling only when another stage follows.
    if index < len(stages) - 1:

        axes[0].plot(
            [
                stage["end_temperature"],
                KINETIC_T_MIN_K,
            ],
            [
                stage["end_conversion"],
                stage["end_conversion"],
            ],
            color=colour,
            linestyle=":",
            linewidth=2,
            label=(
                f"Cooling after stage "
                f"{stage['number']}"
            ),
        )


axes[0].set_xlim(
    equilibrium_temperature_k.min(),
    equilibrium_temperature_k.max(),
)

axes[0].set_ylim(
    0,
    1.005,
)

axes[0].set_title(
    "Adiabatic Staging Analysis"
)

axes[0].legend(
    loc="lower right",
    fontsize=8,
)


# ---------------------------------------------------------------------------
# High-conversion detail of the first-stage operating line
# ---------------------------------------------------------------------------

ZOOM_CONVERSION_MIN = 0.9989
ZOOM_CONVERSION_MAX = 1.000005

zoom_temperature = np.linspace(
    KINETIC_T_MIN_K,
    KINETIC_T_MAX_K,
    50000,
)

zoom_conversion = operating_conversion(
    zoom_temperature,
    0.0,
)

zoom_equilibrium = (
    equilibrium_conversion_at_temperature(
        zoom_temperature
    )
)

zoom_intersections = np.where(
    zoom_conversion >= zoom_equilibrium
)[0]

if zoom_intersections.size:

    zoom_end_index = int(
        zoom_intersections[0]
    )

    zoom_temperature = (
        zoom_temperature[
            : zoom_end_index + 1
        ]
    )

    zoom_conversion = (
        zoom_conversion[
            : zoom_end_index + 1
        ]
    )

    zoom_conversion[-1] = (
        zoom_equilibrium[
            zoom_end_index
        ]
    )

else:

    zoom_conversion = np.minimum(
        zoom_conversion,
        zoom_equilibrium,
    )


visible = (
    zoom_conversion
    >= ZOOM_CONVERSION_MIN
)

axes[1].plot(
    zoom_temperature[visible],
    zoom_conversion[visible],
    color=colours[0],
    linewidth=2.5,
    label="First-stage adiabatic line",
)


# Required operating point
if required_temperature_k is not None:

    for ax in axes:

        ax.scatter(
            required_temperature_k,
            REQUIRED_CONVERSION,
            s=75,
            color="red",
            edgecolor="white",
            linewidth=1,
            zorder=10,
            label="Required operating point",
        )


axes[1].set_xlim(
    equilibrium_temperature_k.min(),
    equilibrium_temperature_k.max(),
)

axes[1].set_ylim(
    ZOOM_CONVERSION_MIN,
    ZOOM_CONVERSION_MAX,
)

axes[1].ticklabel_format(
    axis="y",
    style="plain",
    useOffset=False,
)

axes[1].set_title(
    "High-Conversion Detail"
)

axes[1].legend(
    loc="best",
    fontsize=8,
)


fig.suptitle(
    "Equilibrium Curve and Adiabatic Staging Analysis",
    fontsize=14,
)

fig.savefig(
    FIGURE_PATH,
    dpi=300,
    bbox_inches="tight",
)

plt.show()