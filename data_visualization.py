import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
palette = ["#2A6F97", "#61A5C2", "#A9D6E5"]
species_palette = {"Adelie": "#2A6F97", "Chinstrap": "#F4A261", "Gentoo": "#2A9D8F"}

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/penguins.csv"
df = pd.read_csv(url)
print(df.head())
df.info()
print(df.describe())
print("Missing values:\n", df.isnull().sum())

clean_df = df.drop_duplicates().copy()
for col in clean_df.select_dtypes(include="number").columns:
    clean_df[col] = clean_df[col].fillna(clean_df[col].median())
for col in clean_df.select_dtypes(include="object").columns:
    clean_df[col] = clean_df[col].fillna(clean_df[col].mode()[0])

fig, axes = plt.subplots(1, 2, figsize=(12, 4))
sns.histplot(data=clean_df, x="flipper_length_mm", bins=20, kde=True, color=palette[0], ax=axes[0])
sns.histplot(data=clean_df, x="body_mass_g", bins=20, kde=True, color=palette[1], ax=axes[1])
plt.tight_layout()
plt.show()

sns.barplot(data=clean_df, x="species", y="body_mass_g", hue="species",
            palette=species_palette, errorbar=None, legend=False)
plt.title("Average Body Mass by Penguin Species")
plt.tight_layout()
plt.show()

sns.scatterplot(data=clean_df, x="flipper_length_mm", y="body_mass_g",
                hue="species", palette=species_palette)
plt.title("Flipper Length vs Body Mass")
plt.tight_layout()
plt.show()

sns.boxplot(data=clean_df, x="species", y="body_mass_g", hue="species",
            palette=species_palette, legend=False)
plt.title("Body Mass Distribution by Species")
plt.tight_layout()
plt.show()

corr = clean_df.select_dtypes(include="number").corr()
print(corr.round(2))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1)
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

clean_df.to_csv("penguins_cleaned.csv", index=False)
print("Saved penguins_cleaned.csv")
