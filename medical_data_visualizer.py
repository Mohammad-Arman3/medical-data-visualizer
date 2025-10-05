import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

def draw_cat_plot():
    # 1) Import data
    df = pd.read_csv("medical_examination.csv")

    # 2) Add 'overweight' column
    bmi = df['weight'] / ((df['height'] / 100) ** 2)
    df['overweight'] = (bmi > 25).astype(int)

    # 3) Normalize 'cholesterol' and 'gluc' to 0 (good) and 1 (bad)
    df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
    df['gluc'] = (df['gluc'] > 1).astype(int)

    # 4) Create DataFrame for cat plot using pd.melt
    df_cat = pd.melt(df,
                     id_vars=['cardio'],
                     value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'])

    # 5) Group and reformat the data to show counts
    df_cat = df_cat.groupby(['cardio', 'variable', 'value']).size().reset_index(name='total')

    # 6) Draw the catplot with seaborn
    g = sns.catplot(data=df_cat, x='variable', y='total', hue='value', col='cardio', kind='bar')
    g.set_axis_labels("variable", "total")
    g._legend.set_title("value")

    # 7) Get the figure for the output
    fig = g.fig
    return fig

def draw_heat_map():
    # 1) Import data
    df = pd.read_csv("medical_examination.csv")

    # 2) Add 'overweight' column
    bmi = df['weight'] / ((df['height'] / 100) ** 2)
    df['overweight'] = (bmi > 25).astype(int)

    # 3) Normalize 'cholesterol' and 'gluc'
    df['cholesterol'] = (df['cholesterol'] > 1).astype(int)
    df['gluc'] = (df['gluc'] > 1).astype(int)

    # 4) Clean the data
    df_heat = df[
        (df['ap_lo'] <= df['ap_hi']) &
        (df['height'] >= df['height'].quantile(0.025)) &
        (df['height'] <= df['height'].quantile(0.975)) &
        (df['weight'] >= df['weight'].quantile(0.025)) &
        (df['weight'] <= df['weight'].quantile(0.975))
    ]

    # 5) Calculate correlation matrix
    corr = df_heat.corr()

    # 6) Generate a mask for the upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # 7) Set up the matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # 8) Draw the heatmap
    sns.heatmap(corr, mask=mask, annot=True, fmt=".1f", vmax=0.3, center=0, square=True, linewidths=.5, cbar_kws={"shrink": .5}, ax=ax)

    return fig

if __name__ == "__main__":
    # If run directly, produce and save both figures for quick manual check
    fig1 = draw_cat_plot()
    fig1.savefig("catplot.png")
    fig2 = draw_heat_map()
    fig2.savefig("heatmap.png")
