# Cumene Reactor Design and Analysis

A chemical reactor design project investigating the production of cumene from benzene and propylene using equilibrium analysis, reaction kinetics, adiabatic reactor staging, process simulation, and sensitivity analysis.

Python was used for preliminary thermodynamic and kinetic analysis, while COCO Simulator was used for detailed reactor modelling and evaluation of alternative reactor configurations.

## Project Overview

Cumene is produced through the alkylation of benzene with propylene. The reactor design must achieve high propylene conversion while controlling temperature and limiting the formation of undesired by-products such as diisopropylbenzene (DIPB).

The main reaction considered was:

**Benzene + Propylene → Cumene**

A secondary alkylation reaction can convert cumene further to DIPB, creating a selectivity trade-off at higher temperatures and conversions.

The design therefore considered:

- propylene conversion
- reaction equilibrium
- reaction kinetics
- operating temperature constraints
- secondary-reaction significance
- adiabatic temperature rise
- interstage cooling
- reactor staging
- catalyst requirements
- pressure drop
- reactor geometry

The kinetic model was evaluated within an operating temperature range of approximately **180–220 °C**.

---

## Engineering Workflow

The project followed a staged design approach:

```text
Thermodynamic data
        ↓
Equilibrium analysis
        ↓
Reaction-rate analysis
        ↓
Adiabatic staging analysis
        ↓
Preliminary intercooled configuration
        ↓
Detailed COCO reactor modelling
        ↓
Configuration comparison
        ↓
Sensitivity analysis
        ↓
Final reactor design
```

### 1. Heat of Reaction

Heat-of-reaction data obtained from process simulation were analysed as a function of temperature.

The analysis was used to understand the thermal behaviour of the reaction system and support the subsequent adiabatic reactor calculations.

![Heat of reaction](figures/heat_of_reaction.png)

### 2. Equilibrium Analysis

Equilibrium propylene conversion was evaluated over a range of temperatures using COCO simulation results.

Because the equilibrium conversion remained very close to unity, a high-conversion view was also generated to make the temperature dependence visible.

![Equilibrium conversion](figures/equilibrium_conversion.png)

The analysis showed that the desired conversion was thermodynamically feasible throughout the kinetic operating region.

### 3. Reaction-Rate Analysis

Reaction-rate calculations were used to investigate the effect of temperature and propylene conversion on both the desired cumene-forming reaction and the secondary DIPB-forming reaction.

The relative contribution of the secondary reaction was calculated as:

\[
\frac{r_2}{r_1+r_2}
\]

This provided a way of visualising where the undesired reaction becomes increasingly significant.

![Reaction rate heatmaps](figures/reaction_rate_heatmaps.png)

The analysis indicated that increasing temperature accelerates both reactions, while the secondary reaction becomes more significant as cumene accumulates at higher conversion.

This creates an important reactor-design trade-off: high temperature improves reaction rate, but high-temperature operation at high conversion can increase the importance of secondary alkylation.

### 4. Adiabatic Staging Analysis

A Python staging algorithm was developed to investigate successive adiabatic reactor beds with interstage cooling.

For each stage, the algorithm evaluates whether the reactor reaches:

1. the required propylene conversion,
2. the equilibrium limit, or
3. the maximum kinetic temperature.

If another stage is required, the model assumes that the reactor effluent is cooled back to the minimum kinetic temperature at constant conversion before entering the next stage.

![Adiabatic staging analysis](figures/adiabatic_staging_analysis.png)

Under the preliminary screening assumptions, the algorithm found that the required propylene conversion of **0.999** could theoretically be reached in a single adiabatic stage.

The calculated operating point was approximately:

| Parameter | Result |
|---|---:|
| Required propylene conversion | 0.999 |
| Temperature at required conversion | 489.64 K |
| Temperature at required conversion | 216.49 °C |
| Upper kinetic temperature limit | 220 °C |
| Remaining temperature margin | ~3.51 K |

Although a single stage was theoretically sufficient, the small temperature margin motivated further investigation of reactor staging and interstage cooling.

### 5. Preliminary Intercooled Configuration

A preliminary two-reactor configuration was investigated in which the first reactor was stopped before the maximum conversion was reached.

The stream was then cooled back to approximately **180 °C** before entering a second reactor.

![Preliminary two-reactor configuration](figures/preliminary_two_reactor_configuration.png)

The purpose of this configuration was to separate the highest-temperature region from the highest-conversion region and provide greater operating flexibility than the theoretical single-stage design.

This was a preliminary screening configuration rather than the final reactor design.

---

## Detailed Process Simulation

The preliminary Python analysis was followed by more detailed reactor modelling in **COCO Simulator**.

The simulation work included:

- kinetic packed-bed reactor modelling
- staged reactor configurations
- interstage cooling
- benzene recycle
- pressure-drop evaluation
- liquid-phase operating checks
- catalyst sizing
- reactor geometry calculations
- conversion and selectivity analysis

Two reactor configurations were investigated and compared.

### Configuration 1 — Series Adiabatic Beds

The first configuration used adiabatic packed-bed reactors in series with interstage cooling.

The reactor feed was cooled between beds to control the temperature rise while progressively increasing propylene conversion.

### Configuration 2 — Staged Feed with Benzene Recycle

A second configuration investigated staged propylene addition together with recycled benzene.

The objective was to maintain a high benzene-to-propylene ratio through the reactor system and investigate its effect on conversion and selectivity.

---

## Sensitivity Analysis

Sensitivity studies were performed to investigate how reactor performance responded to important operating variables.

The analysis included changes in:

- reactor inlet temperature
- benzene-to-propylene ratio

The results were used together with conversion, selectivity, pressure-drop, and reactor-sizing considerations when evaluating the final design.

---

## Final Design Outcome

Detailed simulation and reactor sizing ultimately led to a **three-bed packed-bed reactor configuration with interstage cooling**.

The final design was selected after considering:

- conversion requirements
- temperature constraints
- liquid-phase operation
- pressure drop
- catalyst requirements
- reactor dimensions
- secondary-reaction behaviour
- sensitivity to operating conditions

The detailed simulation and equipment-design files are not included in the public repository because they formed part of the original academic assessment.

---

## Repository Structure

```text
cumene-reactor-design/
│
├── figures/
│   ├── adiabatic_staging_analysis.png
│   ├── equilibrium_conversion.png
│   ├── heat_of_reaction.png
│   ├── preliminary_two_reactor_configuration.png
│   └── reaction_rate_heatmaps.png
│
├── src/
│   ├── adiabatic_staging.py
│   ├── equilibrium_analysis.py
│   ├── heat_of_reaction.py
│   ├── proposed_configuration.py
│   └── reaction_rate_heatmaps.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

The local project archive also contains the original COCO simulation files, calculation spreadsheets, and engineering reports. These files are intentionally excluded from the public repository.

---

## Python Scripts

### `heat_of_reaction.py`

Plots the simulated heat of reaction as a function of temperature and highlights the kinetic operating region.

### `equilibrium_analysis.py`

Visualises equilibrium propylene conversion against temperature, including a detailed high-conversion view.

### `reaction_rate_heatmaps.py`

Evaluates the desired and secondary reaction rates across temperature and conversion and visualises the relative significance of the secondary reaction.

### `adiabatic_staging.py`

Implements a stage-by-stage adiabatic reactor screening calculation with interstage cooling logic and determines which operating constraint is reached first.

### `proposed_configuration.py`

Visualises the preliminary two-reactor configuration investigated after the initial adiabatic screening analysis.

---

## Tools and Technologies

- **Python**
- **NumPy**
- **Matplotlib**
- **COCO Simulator**
- **Microsoft Excel**
- Chemical reaction engineering
- Process simulation
- Reactor design
- Data visualisation

---

## Running the Python Analysis

Clone the repository and install the required Python packages:

```bash
pip install -r requirements.txt
```

The individual analyses can then be run from the project root, for example:

```bash
python src/equilibrium_analysis.py
python src/reaction_rate_heatmaps.py
python src/adiabatic_staging.py
```

Generated figures are saved in the `figures/` directory.

---

## Key Takeaways

This project demonstrates the integration of **chemical engineering fundamentals with computational analysis and process simulation**.

Rather than selecting a reactor configuration directly, the design was developed progressively by using thermodynamic analysis, kinetic behaviour, Python-based screening, detailed process simulation, sensitivity studies, and equipment-design constraints to guide engineering decisions.

The project also illustrates an important distinction between a theoretically feasible design and a practically preferable one: although the preliminary adiabatic calculation indicated that a single stage could achieve the conversion target, its small temperature margin justified investigating staged operation and interstage cooling before completing the detailed reactor design.