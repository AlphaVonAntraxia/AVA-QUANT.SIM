import csv
import random
from pathlib import Path
from statistics import mean

# AVA-QUANT.SIM - Reconstruction v0.1
# Synthetic interconnected resource systems simulator

DAYS = 90
SEED = 42

RESOURCES = ("energy", "water", "food")

CAPACITY = {
    "energy": 180.0,
    "water": 240.0,
    "food": 200.0,
}

PRODUCTION = {
    "energy": 100.0,
    "water": 125.0,
    "food": 90.0,
}


def allocate(available, household, industry, strategy):
    total_demand = household + industry

    if strategy == "proportional":
        ratio = min(1.0, available / total_demand)
        household_supply = household * ratio
        industry_supply = industry * ratio

    elif strategy == "household_first":
        household_supply = min(household, available)
        industry_supply = min(
            industry, available - household_supply
        )

    else:
        raise ValueError("Unknown allocation strategy")

    return household_supply, industry_supply


def simulate(strategy, scenario, seed=SEED):
    rng = random.Random(seed)

    stock = {
        resource: CAPACITY[resource] * 0.5
        for resource in RESOURCES
    }

    population = 1000.0
    energy_reliability = 1.0
    records = []

    for day in range(1, DAYS + 1):

        population *= 1.0015
        population_factor = population / 1000.0

        # Synthetic disruption from day 30 through day 44.
        shock = scenario == "disruption" and 30 <= day <= 44

        household_demand = {
            "energy": 55 * population_factor,
            "water": 75 * population_factor,
            "food": 65 * population_factor,
        }

        industry_demand = {
            "energy": 40.0,
            "water": 40.0,
            "food": 15.0,
        }

        household_rates = {}
        industry_rates = {}
        total_rates = {}

        record = {
            "day": day,
            "strategy": strategy,
            "scenario": scenario,
            "population": round(population, 2),
            "disruption": int(shock),
        }

        for resource in RESOURCES:

            generation = (
                PRODUCTION[resource]
                * rng.uniform(0.85, 1.15)
            )

            if resource == "energy" and shock:
                generation *= 0.40

            # Water and food production depend partly
            # on the previous day's energy availability.
            if resource in ("water", "food"):
                generation *= 0.4 + 0.6 * energy_reliability

            available = stock[resource] + generation

            h_demand = household_demand[resource]
            i_demand = industry_demand[resource]

            h_supply, i_supply = allocate(
                available,
                h_demand,
                i_demand,
                strategy,
            )

            remaining = max(
                0.0, available - h_supply - i_supply
            )

            stock[resource] = min(
                CAPACITY[resource], remaining
            )

            spill = remaining - stock[resource]

            # Resource conservation check.
            assert abs(
                available
                - h_supply
                - i_supply
                - stock[resource]
                - spill
            ) < 1e-6

            household_rates[resource] = h_supply / h_demand
            industry_rates[resource] = i_supply / i_demand

            total_rates[resource] = (
                (h_supply + i_supply) / (h_demand + i_demand)
            )

            record[f"{resource}_production"] = generation
            record[f"{resource}_stock"] = stock[resource]
            record[f"{resource}_spill"] = spill
            record[f"{resource}_fulfillment"] = total_rates[resource]

        energy_reliability = total_rates["energy"]

        record["household_fulfillment"] = mean(
            household_rates.values()
        )

        # Industrial output is constrained by the
        # least adequately supplied required resource.
        record["industrial_output"] = min(
            industry_rates.values()
        )

        record["system_reliability"] = mean(
            total_rates.values()
        )

        records.append(record)

    return records


def main():

    print("=" * 60)
    print("AVA-QUANT.SIM | Reconstruction v0.1")
    print("Interconnected Resource Systems Simulator")
    print("=" * 60)

    all_records = []

    for scenario in ("baseline", "disruption"):

        for strategy in ("proportional", "household_first"):

            records = simulate(strategy, scenario)
            all_records.extend(records)

            reliability = mean(
                r["system_reliability"] for r in records
            ) * 100

            households = mean(
                r["household_fulfillment"] for r in records
            ) * 100

            industry = mean(
                r["industrial_output"] for r in records
            ) * 100

            print(f"\nScenario: {scenario}")
            print(f"Strategy: {strategy}")
            print(f"System reliability: {reliability:.2f}%")
            print(f"Household fulfillment: {households:.2f}%")
            print(f"Industrial output: {industry:.2f}%")

    output = Path("results/simulation_results.csv")
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=list(all_records[0].keys()),
        )

        writer.writeheader()
        writer.writerows(all_records)

    print(f"\nSimulation records: {len(all_records)}")
    print(f"Results saved to: {output}")
    print("Simulation completed successfully.")


if __name__ == "__main__":
    main()