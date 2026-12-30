# AVA-QUANT.SIM

### Computational Simulation of Interconnected Resource Systems

**Status:** Experimental research prototype — Reconstruction v0.1

**Developer:** Aryan Shyamu Sahani

## Overview

AVA-QUANT.SIM explores how interconnected resource systems

respond to changes in supply, demand and allocation policies.

The project simulates artificial energy, water and food

resources, population-driven consumption, industrial demand,

resource storage and supply disruptions.

It investigates the trade-offs between competing resource

allocation objectives within a simplified computational model.

## Development History

The project originated as an earlier experimental simulation

concept that was discontinued due to technical limitations.

The original implementation is no longer available.

Reconstruction v0.1 began in December 2026 as an AI-assisted

implementation of the original research concept, using a

new computational modelling approach.

## Research Question

How do resource allocation strategies influence household

resource availability and industrial productivity during

supply disruptions?

## Simulation Configuration

| Parameter | Configuration |
|---|---|
| Simulation type | Discrete-time stochastic simulation |
| Duration | 90 simulated days |
| Initial population | 1,000 |
| Daily population growth | 0.15% |
| Resources | Energy, water and food |
| Consumer groups | Households and industry |
| Allocation strategies | 2 |
| Experimental scenarios | 2 |
| Experimental runs | 4 |
| Total daily records | 360 |
| Random seed | 42 |

All resource quantities are synthetic modelling units.

## Methodology

The simulation progresses through discrete daily timesteps.

At each timestep, the engine:

1. Updates the simulated population.

2. Calculates resource demand.

3. Generates stochastic resource supplies.

4. Applies resource dependencies and disruptions.

5. Allocates available resources.

6. Updates resource storage.

7. Calculates system performance metrics.

Daily resource generation varies between 85% and 115%

of the nominal production level.

Water and food production depend partly on energy

fulfillment during the previous timestep.

A resource conservation assertion checks the balance

between supply, allocation, remaining storage and spill.

## Allocation Strategies

### Proportional Allocation

Available resources are distributed according to the

relative demand of households and industry.

### Household-First Allocation

Household demand is prioritized before remaining

resources are allocated to industry.

## Experimental Scenarios

- Baseline: normal stochastic resource generation.

- Disruption: a 60% reduction in nominal energy supply

&#x20; from simulation day 30 through day 44.

The same random seed is used across experimental

configurations to support controlled comparisons.

## Experimental Results

### Resource Disruption and Recovery

![Resource Recovery](docs/graphs/resource_recovery.png)

The simulation demonstrates how an energy shortage can

reduce water and food availability through the model's

defined resource dependencies.

### Allocation Strategy Comparison

![Allocation Comparison](docs/graphs/allocation_comparison.png)

Average performance across the full 90-day disruption scenario:

| Metric | Proportional | Household-first |
|---|---:|---:|
| System reliability | 95.85% | 95.85% |
| Household fulfillment | 95.85% | 98.35% |
| Industrial output | 90.70% | 82.33% |

Both strategies achieved 100% average performance across

these metrics in the baseline scenario.

### Resource Allocation Trade-offs

![Allocation Trade-offs](docs/graphs/allocation_tradeoffs.png)

Household-first allocation improves average household

fulfillment by 2.50 percentage points but reduces average

industrial output by 8.37 percentage points.

Industrial output temporarily reaches zero under the

household-first strategy during the disruption.

Overall system reliability remains unchanged because the

two strategies redistribute the same available resources

in the current model.

These are synthetic simulation findings, not empirical

evidence about actual economies or infrastructure.

## Performance Metrics

- System reliability: mean resource fulfillment across

&#x20; energy, water and food.

- Household fulfillment: mean fraction of household

&#x20; resource demand satisfied.

- Industrial output: the minimum industrial resource

&#x20; fulfillment ratio, representing a production bottleneck.

## Validation and Reproducibility

- Fixed random seed.

- Identical stochastic inputs across allocation strategies.

- Resource conservation assertions.

- Successful completion of all four simulation runs.

- Identical CSV SHA256 hashes across repeated executions.

Repeatability has been verified locally. Statistical

robustness across multiple seeds remains future work.

## Technology Stack

- Python

- Python Standard Library

- NumPy

- Matplotlib

- Git and GitHub

## Running the Project

Clone the repository:

&#x20;   git clone https://github.com/AlphaVonAntraxia/AVA-QUANT.SIM.git

&#x20;   cd AVA-QUANT.SIM

Install visualization dependencies:

&#x20;   python -m pip install -r requirements.txt

Execute the simulation:

&#x20;   python simulator.py

Generate research graphs:

&#x20;   python generate_graphs.py

The simulation engine itself requires only the Python

standard library.

## Repository Structure

&#x20;   AVA-QUANT.SIM/

&#x20;   |-- simulator.py

&#x20;   |-- generate_graphs.py

&#x20;   |-- requirements.txt

&#x20;   |-- results/

&#x20;   |   |-- simulation_results.csv

&#x20;   |-- docs/

&#x20;   |   |-- graphs/

&#x20;   |-- README.md

## Current Limitations

- Resource quantities and dependencies are synthetic.

- The model is not calibrated against real-world data.

- Population growth is externally specified.

- Industrial output is a simplified bottleneck metric.

- Only two allocation strategies are implemented.

- Results currently represent one random seed.

- Economic markets and environmental feedback are

&#x20; not yet implemented.

## Future Research Directions

- Monte Carlo simulation across multiple random seeds.

- Sensitivity analysis of model parameters.

- Network-based infrastructure modelling.

- Optimization-based resource allocation.

- Economic and environmental feedback systems.

- Configurable disruption scenarios.

- Interactive simulation dashboard.

## Project Purpose

AVA-QUANT.SIM is an exploratory computational research

project focused on systems engineering, resource dynamics,

mathematical modelling and reproducible experimentation.
