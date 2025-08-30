import pandas as pd
import matplotlib.pyplot as plt
# File paths
file_main = "API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv"
file_country_meta = "Metadata_Country_API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv"
file_indicator_meta = "Metadata_Indicator_API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv"
# Read the main population dataset (skip the first 4 rows of metadata)
df_main = pd.read_csv(file_main, skiprows=4)
# Filter for India
india_data = df_main[df_main["Country Name"] == "India"].iloc[0]
# Extract years and population values
years = [str(year) for year in range(1960, 2025)]
population = india_data[years].astype(float)
# Create bar chart
plt.figure(figsize=(12, 6))
plt.bar(years, population, color='skyblue')
# Formatting
plt.xticks(rotation=45)
plt.xlabel("Year")
plt.ylabel("Population")
plt.title("India's Total Population (1960–2024)")
# Add data labels for key years
for i, year in enumerate(years):
    if year in ["1960", "1980", "2000", "2020", "2024"]:
        plt.text(i, population[i] + 20_000_000, f"{int(population[i] / 1e6)}M", 
                 ha='center', fontsize=9)
plt.tight_layout()
plt.show()
