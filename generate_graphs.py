import csv
from pathlib import Path
from statistics import mean

import matplotlib.pyplot as plt
import numpy as np


DATA_PATH = Path("results/simulation_results.csv")
OUTPUT_DIR = Path("docs/graphs")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

with DATA_PATH.open("r", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))


def select(strategy, scenario):
    return [
        row for row in rows
        if row["strategy"] == strategy
        and row["scenario"] == scenario
    ]


def save_graph(fig, filename):
    path = OUTPUT_DIR / filename
    fig.tight_layout()
    fig.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Graph saved: {path}")


# GRAPH 1: Resource fulfillment during disruption

data = select("proportional", "disruption")
days = [int(row["day"]) for row in data]

fig, ax = plt.subplots(figsize=(12, 6))

colors = {
    "energy": "#E69F00",
    "water": "#0072B2",
    "food": "#009E73",
}

for resource, color in colors.items():
    values = [
        float(row[f"{resource}_fulfillment"]) * 100
        for row in data
    ]

    ax.plot(
        days, values,
        label=resource.capitalize(),
        color=color,
        linewidth=2,
    )

ax.axvspan(
    29.5, 44.5,
    color="red",
    alpha=0.10,
    label="Energy disruption",
)

ax.set_title("AVA-QUANT.SIM | Resource Disruption and Recovery")
ax.set_xlabel("Simulation Day")
ax.set_ylabel("Resource Fulfillment (%)")
ax.set_ylim(0, 105)
ax.legend(loc="lower right")
ax.grid(alpha=0.25)

save_graph(fig, "resource_recovery.png")


# GRAPH 2: Allocation strategy comparison

metrics = [
    "system_reliability",
    "household_fulfillment",
    "industrial_output",
]

labels = [
    "System\nReliability",
    "Household\nFulfillment",
    "Industrial\nOutput",
]

strategies = {
    "proportional": "Proportional",
    "household_first": "Household-first",
}

x = np.arange(len(metrics))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))

for index, (strategy, label) in enumerate(strategies.items()):

    data = select(strategy, "disruption")

    values = [
        mean(float(row[metric]) for row in data) * 100
        for metric in metrics
    ]

    offset = (index - 0.5) * width

    bars = ax.bar(
        x + offset,
        values,
        width,
        label=label,
    )

    ax.bar_label(bars, fmt="%.2f%%", padding=3)

ax.set_title("AVA-QUANT.SIM | Allocation Strategy Comparison")
ax.set_ylabel("Average Performance (%)")
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.set_ylim(0, 110)
ax.legend(loc="lower left")
ax.grid(axis="y", alpha=0.25)

save_graph(fig, "allocation_comparison.png")


# GRAPH 3: Household and industry trade-offs

fig, axes = plt.subplots(
    2, 1,
    figsize=(12, 9),
    sharex=True,
)

for strategy, label in strategies.items():

    data = select(strategy, "disruption")
    days = [int(row["day"]) for row in data]

    household = [
        float(row["household_fulfillment"]) * 100
        for row in data
    ]

    industry = [
        float(row["industrial_output"]) * 100
        for row in data
    ]

    axes[0].plot(days, household, label=label, linewidth=2)
    axes[1].plot(days, industry, label=label, linewidth=2)

axes[0].set_title("Household Resource Fulfillment")
axes[1].set_title("Industrial Output")

for ax in axes:

    ax.axvspan(
        29.5, 44.5,
        color="red",
        alpha=0.10,
    )

    ax.set_ylabel("Performance (%)")
    ax.set_ylim(0, 105)
    ax.grid(alpha=0.25)
    ax.legend(loc="lower right")

axes[1].set_xlabel("Simulation Day")

fig.suptitle(
    "AVA-QUANT.SIM | Resource Allocation Trade-offs",
    fontsize=16,
)

save_graph(fig, "allocation_tradeoffs.png")

print("\nAll three research graphs generated successfully.")