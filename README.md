# Global Happiness Report Analysis

Exploratory data analysis (EDA) and visualization of the World Happiness Report 2021 dataset using Python, Pandas, Matplotlib, and Seaborn to understand the economic, social, and health factors associated with national happiness levels.

## Project Overview

This project analyzes happiness scores across 149 countries and examines how variables such as GDP per capita, social support, healthy life expectancy, freedom, generosity, and perceptions of corruption relate to overall life satisfaction (`Ladder score`).

## Dataset

- **File:** `data/world_happiness_2021.csv`
- **Source:** World Happiness Report 2021 (published by the Sustainable Development Solutions Network, available via Kaggle World Happiness Report datasets).
- **Size:** 149 rows (countries) and 20 columns, with 0 missing values and 0 duplicate rows.

## Assumptions

- The 2021 World Happiness Report cross-sectional snapshot (`world_happiness_2021.csv`) is used as the primary dataset for country-level comparison.
- `Ladder score` is treated as the overall `Happiness Score` for each country.
- Columns were renamed for readability (`Country`, `Region`, `Happiness Score`, `GDP per Capita`, `Social Support`, `Life Expectancy`, `Freedom`, `Corruption`), and UTF-8 BOM characters in headers were stripped during loading.
- Relationships between factors and happiness scores are evaluated using Pearson correlation coefficients (`r`), which measure linear association rather than causation.
- In the factor contribution comparison chart (`05_factor_contributions.png`), the `Explained by: Perceptions of corruption` metric represents the positive score contribution from lower perceived corruption (`Low Corruption`).

## Tools & Libraries

- **Python 3**
- **Pandas** — Data loading, cleaning, grouping, summary statistics, and correlation analysis
- **Matplotlib** — Chart layout, labels, and high-resolution image export
- **Seaborn** — Regional bar plots, correlation heatmap, and regression scatter plots

## Project Structure

```text
.
├── data/
│   └── world_happiness_2021.csv
├── outputs/
│   ├── 01_top_bottom_countries.png
│   ├── 02_regional_happiness.png
│   ├── 03_correlation_heatmap.png
│   ├── 04_key_factors_scatter.png
│   ├── 05_factor_contributions.png
│   └── terminal_output.png
├── happiness_analysis.py
├── requirements.txt
└── README.md
```

## How to Run

1. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the analysis script from the project root folder:
   ```bash
   python3 happiness_analysis.py
   ```
3. View the summary output in the terminal and generated charts inside the `outputs/` folder.

## Key Findings

- **Global Range:** Across 149 countries, the mean happiness score is `5.533` (std `1.074`), ranging from `2.523` (Afghanistan) to `7.842` (Finland).
- **Top & Bottom Countries:** Finland (`7.842`), Denmark (`7.620`), and Switzerland (`7.571`) lead the rankings, with 9 of the top 10 countries in Western Europe. Afghanistan (`2.523`), Zimbabwe (`3.145`), and Rwanda (`3.415`) record the lowest scores.
- **Regional Trends:** North America and ANZ (`7.128`) and Western Europe (`6.915`) have the highest average happiness scores, whereas Sub-Saharan Africa (`4.494`) and South Asia (`4.442`) have the lowest regional averages.
- **Strongest Correlations with Happiness:**
  - `GDP per Capita`: `r = 0.790`
  - `Life Expectancy`: `r = 0.768`
  - `Social Support`: `r = 0.757`
  - `Freedom`: `r = 0.608`
  - `Corruption`: `r = -0.421` (higher perceived corruption corresponds to lower happiness)
  - `Generosity`: `r = -0.018` (near-zero linear correlation)
- **Top 10 vs Bottom 10 Breakdown:** Top 10 countries gain substantially larger average score contributions from GDP per Capita (`1.52` vs `0.39`), Social Support (`1.09` vs `0.41`), and Life Expectancy (`0.77` vs `0.24`).

## Output Visuals

### Terminal Output
![Terminal Output](outputs/terminal_output.png)

### Top 10 vs Bottom 10 Countries
![Top and Bottom Countries](outputs/01_top_bottom_countries.png)

### Regional Average Happiness
![Regional Happiness](outputs/02_regional_happiness.png)

### Correlation Heatmap
![Correlation Heatmap](outputs/03_correlation_heatmap.png)

### Key Factors vs Happiness Score
![Key Factors Scatter](outputs/04_key_factors_scatter.png)

### Top 10 vs Bottom 10 Factor Contributions
![Factor Contributions](outputs/05_factor_contributions.png)
