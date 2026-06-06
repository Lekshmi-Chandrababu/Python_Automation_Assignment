import pandas as pd

# Read CSV file
df = pd.read_csv("data/leads.csv")

# Remove duplicates
df = df.drop_duplicates()

# Reset row numbers
df = df.reset_index(drop=True)

# Handle missing values
df = df.fillna("Not Available")

# Generate email column
df["Email"] = df["Website"].apply(
    lambda website: "Not Available"
    if website == "Not Available"
    else "info@" + website
)

# Save to Excel
df.to_excel("output/cleaned_leads.xlsx", index=False)

print("Excel file created successfully!")