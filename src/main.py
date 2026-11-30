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