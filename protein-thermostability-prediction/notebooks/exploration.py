import pandas as pd
import re

# Load dataset
df = pd.read_csv("../data/raw/thermostability_flip.csv")

# 1. Remove duplicate sequences
df = df.drop_duplicates(subset="protein")

# 2. Remove missing values
df = df.dropna()

# 3. Keep only valid amino acids
import re

# Remove '#' characters
df["protein"] = df["protein"].str.replace("#", "", regex=False)

# Convert sequences to uppercase
df["protein"] = df["protein"].str.upper()

# Remove duplicates
df = df.drop_duplicates(subset="protein")

# Remove missing values
df = df.dropna()

# Keep only valid amino acids
valid_aa = re.compile("^[ACDEFGHIKLMNPQRSTVWY]+$")
df = df[df["protein"].apply(lambda x: bool(valid_aa.match(x)))]

# Remove very short sequences
df = df[df["protein"].apply(len) >= 30]



# 4. Remove very short sequences (example: < 30 aa)
df = df[df["protein"].apply(len) >= 30]

print("Cleaned dataset shape:", df.shape)
df.head()
# Dataset size
print("Final dataset size:", df.shape)

# Target distribution
print("\nTarget (label) summary:")
print(df["label"].describe())

# Sequence length analysis
df["seq_length"] = df["protein"].apply(len)
print("\nSequence length summary:")
print(df["seq_length"].describe())

# Train / test split
print("\nStage distribution:")
print(df["stage"].value_counts())