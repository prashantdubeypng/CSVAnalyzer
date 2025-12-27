import pandas as pd
from pipeline.cleandata import clean_data
import matplotlib.pyplot as plt

def visualize_dataSets(data_path , primary_key):
    df, report = clean_data(data_path , primary_key)
        # Convert Subscription Date to datetime
    df["Subscription Date"] = pd.to_datetime(df["Subscription Date"], errors="coerce")

        # Drop rows with invalid dates
    df = df.dropna(subset=["Subscription Date"])
        # Create Year-Month column
    df["YearMonth"] = df["Subscription Date"].dt.to_period("M")

    # Count subscriptions per month
    monthly_growth = (
        df.groupby("YearMonth")
        .size()
        .reset_index(name="Subscriptions")
    )

    # Convert period to timestamp for plotting
    monthly_growth["YearMonth"] = monthly_growth["YearMonth"].dt.to_timestamp()
    plt.figure(figsize=(10, 5))
    plt.plot(
        monthly_growth["YearMonth"],
        monthly_growth["Subscriptions"],
        marker="o"
    )

    plt.title("Customer Subscriptions Over Time (Monthly)")
    plt.xlabel("Month")
    plt.ylabel("Number of Subscriptions")

    plt.grid(True, linestyle="--", alpha=0.5)
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()

