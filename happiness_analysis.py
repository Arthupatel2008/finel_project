import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.makedirs("outputs", exist_ok=True)
sns.set_theme(style="whitegrid")
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 140)

raw_df = pd.read_csv("data/world_happiness_2021.csv", encoding="utf-8-sig")
raw_df.columns = raw_df.columns.str.strip()

print("Dataset Shape:", raw_df.shape)
print("Total Missing Values:", int(raw_df.isnull().sum().sum()))
print("Duplicate Rows:", int(raw_df.duplicated().sum()))

df = raw_df.rename(columns={
    "Country name": "Country",
    "Regional indicator": "Region",
    "Ladder score": "Happiness Score",
    "Logged GDP per capita": "GDP per Capita",
    "Social support": "Social Support",
    "Healthy life expectancy": "Life Expectancy",
    "Freedom to make life choices": "Freedom",
    "Perceptions of corruption": "Corruption"
})

df = df.drop_duplicates().dropna()

main_cols = [
    "Happiness Score",
    "GDP per Capita",
    "Social Support",
    "Life Expectancy",
    "Freedom",
    "Generosity",
    "Corruption"
]

print("\nSummary Statistics:")
print(df[main_cols].describe().round(3))

top_10 = df.nlargest(10, "Happiness Score")[["Country", "Region", "Happiness Score"]]
bottom_10 = df.nsmallest(10, "Happiness Score")[["Country", "Region", "Happiness Score"]]

print("\nTop 10 Happiest Countries:")
print(top_10.to_string(index=False))

print("\nBottom 10 Countries:")
print(bottom_10.to_string(index=False))

region_summary = (
    df.groupby("Region")[["Happiness Score", "GDP per Capita", "Social Support", "Life Expectancy"]]
    .mean()
    .sort_values(by="Happiness Score", ascending=False)
    .round(3)
)
print("\nRegional Average Scores:")
print(region_summary)

corr_matrix = df[main_cols].corr()
print("\nCorrelation with Happiness Score:")
print(corr_matrix["Happiness Score"].sort_values(ascending=False).round(3))

explained_cols = [
    "Explained by: Log GDP per capita",
    "Explained by: Social support",
    "Explained by: Healthy life expectancy",
    "Explained by: Freedom to make life choices",
    "Explained by: Generosity",
    "Explained by: Perceptions of corruption"
]
explained_labels = [
    "GDP per Capita",
    "Social Support",
    "Life Expectancy",
    "Freedom",
    "Generosity",
    "Low Corruption"
]

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

top_plot = top_10.sort_values("Happiness Score")
axes[0].barh(top_plot["Country"], top_plot["Happiness Score"], color="#2a9d8f")
axes[0].set_title("Top 10 Happiest Countries (2021)", fontsize=12, fontweight="bold")
axes[0].set_xlabel("Happiness Score")
axes[0].set_xlim(0, 8.8)
for i, v in enumerate(top_plot["Happiness Score"]):
    axes[0].text(v + 0.1, i, f"{v:.2f}", va="center", fontsize=9)

bottom_plot = bottom_10.sort_values("Happiness Score")
axes[1].barh(bottom_plot["Country"], bottom_plot["Happiness Score"], color="#e76f51")
axes[1].set_title("Bottom 10 Least Happy Countries (2021)", fontsize=12, fontweight="bold")
axes[1].set_xlabel("Happiness Score")
axes[1].set_xlim(0, 8.8)
for i, v in enumerate(bottom_plot["Happiness Score"]):
    axes[1].text(v + 0.1, i, f"{v:.2f}", va="center", fontsize=9)

plt.tight_layout()
plt.savefig("outputs/01_top_bottom_countries.png", dpi=300, bbox_inches="tight")
plt.close()

plt.figure(figsize=(11, 6))
region_order = region_summary.index.tolist()
sns.barplot(
    data=df,
    y="Region",
    x="Happiness Score",
    order=region_order,
    hue="Region",
    palette="viridis",
    legend=False,
    errorbar=None
)
plt.title("Average Happiness Score by Region (2021)", fontsize=13, fontweight="bold")
plt.xlabel("Average Happiness Score")
plt.ylabel("Region")
plt.xlim(0, 8.2)
for i, region in enumerate(region_order):
    val = region_summary.loc[region, "Happiness Score"]
    plt.text(val + 0.08, i, f"{val:.2f}", va="center", fontsize=9)
plt.tight_layout()
plt.savefig("outputs/02_regional_happiness.png", dpi=300, bbox_inches="tight")
plt.close()

plt.figure(figsize=(9, 7))
sns.heatmap(
    corr_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5,
    vmin=-1,
    vmax=1
)
plt.title("Correlation Heatmap of Happiness Factors", fontsize=13, fontweight="bold")
plt.xticks(rotation=30, ha="right")
plt.yticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/03_correlation_heatmap.png", dpi=300, bbox_inches="tight")
plt.close()

factors = ["GDP per Capita", "Social Support", "Life Expectancy", "Freedom"]
colors = ["#264653", "#2a9d8f", "#e9c46a", "#e76f51"]
fig, axes = plt.subplots(2, 2, figsize=(13, 10))
axes = axes.flatten()

for idx, factor in enumerate(factors):
    r_val = df["Happiness Score"].corr(df[factor])
    sns.regplot(
        data=df,
        x=factor,
        y="Happiness Score",
        ax=axes[idx],
        scatter_kws={"alpha": 0.7, "s": 40, "color": colors[idx]},
        line_kws={"color": "#1d3557", "linewidth": 2}
    )
    axes[idx].set_title(f"Happiness Score vs {factor} (r = {r_val:.2f})", fontsize=11, fontweight="bold")
    axes[idx].set_xlabel(factor)
    axes[idx].set_ylabel("Happiness Score")

plt.suptitle("Key Factors vs Happiness Score", fontsize=14, fontweight="bold", y=1.01)
plt.tight_layout()
plt.savefig("outputs/04_key_factors_scatter.png", dpi=300, bbox_inches="tight")
plt.close()

top_bottom_comp = pd.DataFrame({
    "Top 10 Countries": df.nlargest(10, "Happiness Score")[explained_cols].mean().values,
    "Bottom 10 Countries": df.nsmallest(10, "Happiness Score")[explained_cols].mean().values
}, index=explained_labels)

ax = top_bottom_comp.plot(kind="bar", figsize=(11, 6), color=["#2a9d8f", "#e76f51"], width=0.72)
plt.title("Average Factor Contributions: Top 10 vs Bottom 10 Countries", fontsize=13, fontweight="bold")
plt.xlabel("Contributing Factor")
plt.ylabel("Score Contribution")
plt.xticks(rotation=25, ha="right")
plt.legend(title="Group")
for container in ax.containers:
    ax.bar_label(container, fmt="%.2f", padding=3, fontsize=8)
plt.tight_layout()
plt.savefig("outputs/05_factor_contributions.png", dpi=300, bbox_inches="tight")
plt.close()

print("\nSaved 5 charts to outputs/ folder successfully.")
