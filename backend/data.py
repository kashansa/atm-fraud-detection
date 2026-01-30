import pandas as pd

def load_data():
    # CSV load
    df = pd.read_csv("CreditCardData.csv")
    
    # Amount column se £ aur commas remove karke float me convert karo
    df["Amount"] = df["Amount"].replace('[£,]', '', regex=True).astype(float)

    # Target column rename for simplicity
    df.rename(columns={"Fraud": "fraud"}, inplace=True)

    # Optional: irrelevant columns drop karo
    cols_to_drop = [
        "Transaction ID", "Date", "Day of Week", "Time",
        "Type of Card", "Entry Mode", "Type of Transaction",
        "Merchant Group", "Country of Transaction",
        "Shipping Address", "Country of Residence", "Gender",
        "Age", "Bank"
    ]
    df = df.drop(columns=[col for col in cols_to_drop if col in df.columns])

    return df
