import pandas as pd
from anonymizer.anonymization import anonymize_dataset
from anonymizer.k_anonymity import apply_k_anonymity

# Files
input_file = "dataset/user_data.csv"
anonymized_file = "output/anonymized_data.csv"
k_anonymous_file = "output/k_anonymous_data.csv"

# Read dataset
df = pd.read_csv(input_file)

# Step 1: Basic anonymization
anonymized_df = anonymize_dataset(df)
anonymized_df.to_csv(anonymized_file, index=False)

# Step 2: Apply k-anonymity
quasi_identifiers = ["Age", "City"]
k = 2

k_anonymous_df = apply_k_anonymity(
    anonymized_df,
    quasi_identifiers,
    k
)

k_anonymous_df.to_csv(k_anonymous_file, index=False)

print("✅ Anonymization completed")
print("✅ k-Anonymity applied (k = 2)\n")
print(k_anonymous_df)