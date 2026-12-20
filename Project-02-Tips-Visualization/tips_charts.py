"""InternCircle Project 02. Run this file from the project folder."""

# %% Read and check the data
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
import numpy as np
import pandas as pd
import seaborn as sns

output = Path("charts")
output.mkdir(exist_ok=True)
source = Path("data/tips.csv")
tips = pd.read_csv(source) if source.exists() else sns.load_dataset("tips")
days = ["Thur", "Fri", "Sat", "Sun"]
sessions = ["Lunch", "Dinner"]
assert tips.shape == (244, 7) and not tips.isna().any().any()
assert (tips[["tip", "total_bill", "size"]] > 0).all().all()
assert set(tips.day) == set(days) and set(tips.time) == set(sessions)
print(f"{len(tips)} meals, {tips.isna().sum().sum()} missing values, "
      f"{tips.duplicated().sum()} repeated row after the first occurrence.")
print(tips.head().to_string(index=False))

# %% Calculate the evidence before plotting
in_range = tips.total_bill.between(10, 25, inclusive="left").sum()
by_day = tips.groupby("day", observed=True).tip.agg(["size", "median"]).loc[days]
small = tips.loc[tips.total_bill < 20, "tip"].median()
large = tips.loc[tips.total_bill >= 20, "tip"].median()
corr = tips.select_dtypes(include="number").corr(method="pearson")
# Exclude the diagonal and count each pair just once.
pairs = corr.where(np.triu(np.ones(corr.shape, dtype=bool), k=1)).stack()
strongest = pairs.abs().idxmax()
r = pairs.loc[strongest]
counts = pd.crosstab(tips.day, tips.time).loc[days, sessions]
weekend = counts.loc[["Sat", "Sun"]]
assert counts.to_numpy().sum() == len(tips)
assert strongest == ("total_bill", "tip")
print(by_day.to_string())
print(counts.to_string())
print(corr.round(3).to_string())

# %% Each sentence also appears under its chart
notes = [
    f"{in_range} of {len(tips)} bills ({in_range / len(tips):.0%}) were at least $10 but under $25.",
    f"The median tip was ${by_day.loc['Sun', 'median']:.2f} on Sunday "
    f"and ${by_day.loc['Sat', 'median']:.2f} on Saturday.",
    f"The median tip was ${small:.2f} for bills under $20 and ${large:.2f} for bills of $20 or more.",
    f"Bill and tip had the strongest linear association (Pearson r = {r:.2f}).",
    f"All {weekend.Dinner.sum()} weekend meals were dinners, "
    f"while {counts.loc['Thur', 'Lunch']} of {counts.loc['Thur'].sum()} Thursday meals were lunches."
]
text = "Restaurant bills and tips | Seaborn Tips dataset | 244 meals\n\n"
text += "\n\n".join(f"{i}. {note}" for i, note in enumerate(notes, 1))
text += ("\n\nThe service mix varies by day. These comparisons describe this sample "
         "and cannot isolate the effect of the day or the meal service.\n")
Path("Takeaways.txt").write_text(text, encoding="utf-8")
print(text)

# %% Style and layout shared by the two figures
ink, muted, rule = "#142F48", "#435F78", "#D5E1E8"
blue, amber = "#17629A", "#D88417"
palette = {"Lunch": amber, "Dinner": blue}
sns.set_theme(style="whitegrid", font="DejaVu Sans", rc={
    "text.color": ink, "axes.labelcolor": ink, "xtick.color": muted,
    "ytick.color": muted, "grid.color": rule, "grid.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.spines.left": False, "axes.edgecolor": rule, "axes.labelpad": 6,
    "axes.labelsize": 12, "text.parse_math": False, "figure.facecolor": "white"
})


def line(fig, y):
    fig.add_artist(Line2D([.045, .955], [y, y], transform=fig.transFigure,
                          color=rule, linewidth=1.2))


def heading(ax, number, topic, title):
    ax.text(0, 1.21, f"{number:02}   /   {topic.upper()}", transform=ax.transAxes,
            color=blue, weight="bold", fontsize=10.5, va="bottom")
    ax.text(0, 1.06, title, transform=ax.transAxes, weight="bold",
            fontsize=16, va="bottom")
    ax.grid(axis="x", visible=False)
    ax.set_axisbelow(True)


def caption(ax, i):
    ax.text(0, -.31, notes[i - 1], transform=ax.transAxes,
            fontsize=11.2, color=ink, va="top")


def footer(fig, y):
    line(fig, y)
    fig.text(.045, y - .029, "Source: Seaborn Tips dataset   /   244 meals   /   Amounts in USD",
             fontsize=10.5, color=muted)
    fig.text(.955, y - .029, "INTERNCIRCLE     /     PROJECT 02", fontsize=10,
             color=muted, weight="bold", ha="right")

# %% Four charts on a common canvas
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.subplots_adjust(left=.085, right=.953, top=.817, bottom=.153,
                    wspace=.24, hspace=.81)
fig.text(.045, .950, "Restaurant bills and tips", fontsize=29, weight="bold")
fig.text(.045, .912, "What 244 meals tell us about spending, service and party size",
         color=muted, fontsize=15)
line(fig, .893)
line(fig, .477)

# 1. Equal-width, left-inclusive bins make the number of bills easy to compare.
ax = axes[0, 0]
heading(ax, 1, "Bill distribution", "Seven in ten bills fell between $10 and $25")
sns.histplot(data=tips, x="total_bill", bins=np.arange(0, 56, 5),
             color=blue, alpha=1, edgecolor="white", linewidth=1.2, ax=ax)
ax.set(xlim=(0, 55), xticks=range(0, 56, 5), ylim=(0, 76), yticks=range(0, 71, 10),
       xlabel="Total bill (USD)", ylabel="Meals (count)")
for bar in ax.patches:
    if bar.get_height() > 0:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height()+1,
                str(int(bar.get_height())), ha="center", fontsize=10, color=ink)
caption(ax, 1)

# 2. Boxes show the central half of tips. Keep the unusual observations visible.
ax = axes[0, 1]
heading(ax, 2, "Tips by day", "Sunday had the highest median tip")
sns.boxplot(data=tips, x="day", y="tip", order=days, color="#A2CDE6",
            linecolor=blue, medianprops={"color": ink, "linewidth": 2.5},
            width=.55, fliersize=4.5, linewidth=1.5, ax=ax)
ax.set(ylim=(0, 10.8), yticks=range(0, 11, 2), xlabel="Day of week",
       ylabel="Tip (USD)")
ax.set_xticks(range(4), [f"{day} (n={n})" for day, n in by_day["size"].items()])
caption(ax, 2)

# 3. Shape and color both identify meal service.
ax = axes[1, 0]
heading(ax, 3, "Bill and tip", "Larger bills tended to come with larger tips")
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time", style="time",
                hue_order=sessions, style_order=sessions, palette=palette,
                markers={"Lunch": "^", "Dinner": "o"}, s=58, alpha=.79,
                edgecolor="white", linewidth=.5, ax=ax)
ax.set(xlim=(0, 55), ylim=(0, 10.8), yticks=range(0, 11, 2),
       xlabel="Total bill (USD)", ylabel="Tip (USD)")
ax.legend(loc="upper left", facecolor="white", edgecolor="none", framealpha=1,
          ncol=2, columnspacing=1, handletextpad=.3)
caption(ax, 3)

# 4. Use a fixed, symmetric scale so equal coefficients always have equal color.
ax = axes[1, 1]
heading(ax, 4, "Pearson correlation", "Bill and tip had the strongest correlation")
labels = ["Bill (USD)", "Tip (USD)", "Party size"]
cmap = LinearSegmentedColormap.from_list(
    "meal", ["#813D06", "#D58C41", "#FAFBFC", "#40769E", "#073963"])
sns.heatmap(corr, annot=True, fmt=".2f", cmap=cmap, vmin=-1, vmax=1, center=0,
            xticklabels=labels, yticklabels=labels, linewidths=2, linecolor="white",
            annot_kws={"fontsize": 14, "weight": "bold"}, cbar=False, ax=ax)
ax.tick_params(axis="both", labelrotation=0, length=0)
ax.set_xlabel("Each cell shows Pearson r, from -1 to +1")
caption(ax, 4)
footer(fig, .046)
fig.savefig(output / "tips_dashboard.png", dpi=150)
if plt.get_backend().lower() != "agg":
    plt.show()
plt.close(fig)

# %% A separate bar chart puts daily comparisons in context
fig, ax = plt.subplots(figsize=(12, 7.5))
fig.subplots_adjust(left=.115, right=.945, top=.78, bottom=.265)
heading(ax, 5, "Service mix", "Every weekend meal in this sample was a dinner")
# Stack counts at zero and write the actual meal counts inside each segment.
bottom = np.zeros(len(days))
for service in sessions:
    values = counts[service].to_numpy()
    bars = ax.bar(days, values, bottom=bottom, width=.59,
                  color=palette[service], label=service)
    for bar, value, base in zip(bars, values, bottom):
        if value >= 5:
            ax.text(bar.get_x() + bar.get_width()/2, base + value/2, str(value),
                    ha="center", va="center", weight="bold", fontsize=13,
                    color=ink if service == "Lunch" else "white")
        elif value:
            ax.annotate(f"{value} dinner", (bar.get_x()+bar.get_width()/2, base+value),
                        xytext=(0, 8), textcoords="offset points", ha="center",
                        weight="bold", color=blue)
    bottom += values
ax.set(ylim=(0, 100), yticks=range(0, 101, 20), xlabel="Day of week",
       ylabel="Meals (count)")
ax.legend(ncol=2, loc="upper left", frameon=False)
ax.text(0, -.27, notes[4], transform=ax.transAxes, fontsize=13)
footer(fig, .079)
fig.savefig(output / "service_by_day.png", dpi=150)
if plt.get_backend().lower() != "agg":
    plt.show()
plt.close(fig)
