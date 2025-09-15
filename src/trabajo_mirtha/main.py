import pandas as pd
import pingouin as pg

# Read the Excel file, using the first row as header
df = pd.read_excel("data.xlsx", header=0)

# Step 1: Use the first non-empty row as header
df.columns = df.iloc[0]  # Set first row as header
df = df[1:].reset_index(drop=True)  # Drop header row and reset index

# Step 2: Slice the columns you want
subset = df.iloc[:, 5:52] #5:22 24:31, 32:39, 40:45, 46:52]
print(subset)

# Step 3: Ensure numeric values
subset = subset.apply(pd.to_numeric, errors='coerce')

# Step 4: Calculate Cronbach's Alpha
alpha, _ = pg.cronbach_alpha(data=subset)
print(f"Cronbach's Alpha: {alpha:.3f}")