
import pandas as pd
import plotly.express as px

# Load Dataset
data = pd.read_csv("raw_data.csv")

# Data Cleaning
data = data.dropna(subset=["location", "total_cases", "total_deaths"])

# Aggregate Data Country-wise
country_data = data.groupby("location").agg({
    "total_cases": "max",
    "total_deaths": "max",
    "population": "max"
}).reset_index()

country_data.columns = [
    "Country",
    "Total Cases",
    "Total Deaths",
    "Population"
]

# Calculate Death Rate
country_data["Death Rate (%)"] = (
    country_data["Total Deaths"] /
    country_data["Total Cases"]
) * 100

# Select Top 10 Countries
top10 = country_data.sort_values(
    by="Total Cases",
    ascending=False
).head(10)

print(top10)

# Visualization 1
fig = px.bar(
    top10,
    x="Country",
    y="Total Cases",
    title="Top 10 Countries by Total Covid Cases",
    color="Total Cases"
)
fig.show()

# Visualization 2
fig2 = px.bar(
    top10,
    x="Country",
    y="Death Rate (%)",
    title="Death Rate (%) in Top 10 Countries",
    color="Death Rate (%)"
)
fig2.show()