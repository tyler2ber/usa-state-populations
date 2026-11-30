import pandas as pd


# REVIEW usa-state-populations.csv
df_usa_state_populations = pd.read_csv("dataset/usa-state-populations.csv")

# .info()
df_usa_state_populations["State"] = df_usa_state_populations["State"].astype("string")

# printing

most_populated_states = df_usa_state_populations.sort_values(by="Population", ascending=False).head()
print(f"\n====> MOST POPULATED STATES\n{most_populated_states}\n")

least_populated_states = df_usa_state_populations.sort_values(by="Population").head()
print(f"\n====> LEAST POPULATED STATES\n{least_populated_states}\n")


# CREATE usa-state-populations-regional.csv
df_usa_state_populations_regional = pd.DataFrame(columns=["StateRegion", "Population"])

regions = {
    "East Coast north": ["Maine", "Vermont", "New Hampshire", "Massachusetts", "Connecticut", "Rhode Island", "New York", "Pennsylvania", "New Jersey", "Maryland", "Delaware", "Virginia", "West Virginia"],
    "East Coast south": ["North Carolina", "South Carolina", "Georgia"],
    "Great Lakes": ["Wisconsin", "Illinois", "Michigan", "Indiana", "Ohio"],
    "Gulf Coast": ["Texas", "Louisiana", "Mississippi", "Alabama", "Florida"],
    "West Coast": ["Washington", "Oregon", "California"],
    "ungrouped": ["Alaska", "Arizona", "Arkansas", "Colorado", "Hawaii", "Idaho", "Iowa", "Kansas", "Kentucky", "Minnesota", "Missouri", "Montana", "Nebraska", "Nevada", "New Mexico", "North Dakota", "Oklahoma", "South Dakota", "Tennessee", "Utah", "Wyoming"]
}

for region in regions:

    region_population = df_usa_state_populations[df_usa_state_populations["State"].isin(regions[region])]["Population"].sum()

    df_usa_state_populations_regional.loc[len(df_usa_state_populations_regional)] = {
        "StateRegion": region,
        "Population": region_population
    }

df_usa_state_populations_regional.to_csv("dataset/usa-state-populations-regional.csv", index=False)

# REVIEW usa-state-populations-regional.csv

# .info()
df_usa_state_populations_regional["StateRegion"] = df_usa_state_populations_regional["StateRegion"].astype("string")

# printing
print(df_usa_state_populations_regional)