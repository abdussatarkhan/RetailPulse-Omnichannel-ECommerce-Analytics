"""RetailPulse Omnichannel E-Commerce Synthetic Data Generator."""

import argparse
import os
import numpy as np
import pandas as pd


def generate_dataset(
    n_customers: int = 500,
    n_orders: int = 6000,
    output_dir: str = "data",
    seed: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Generate synthetic customer dimension and omnichannel order fact CSVs."""
    os.makedirs(output_dir, exist_ok=True)
    rng = np.random.default_rng(seed)

    df_cust = pd.DataFrame(
        {
            "customer_id": [f"CUST_{i:05d}" for i in range(1, n_customers + 1)],
            "customer_segment": rng.choice(
                ["Champions", "Loyal Customers", "Potential Loyalists", "At-Risk", "Hibernating"],
                n_customers,
                p=[0.15, 0.25, 0.30, 0.20, 0.10],
            ),
            "rfm_score": rng.integers(111, 555, size=n_customers),
        }
    )
    df_cust.to_csv(os.path.join(output_dir, "dim_customer.csv"), index=False)

    df_ord = pd.DataFrame(
        {
            "order_id": [f"ORD_{i:06d}" for i in range(1, n_orders + 1)],
            "customer_id": rng.choice(df_cust["customer_id"], n_orders),
            "channel": rng.choice(["Online DTC", "Amazon Store", "Retail Flagship", "Mobile App"], n_orders),
            "gross_sales": np.round(rng.exponential(scale=120, size=n_orders) + 15, 2),
            "discount_amount": np.round(rng.uniform(0, 20, size=n_orders), 2),
        }
    )
    df_ord["net_margin"] = np.round((df_ord["gross_sales"] - df_ord["discount_amount"]) * 0.42, 2)
    df_ord.to_csv(os.path.join(output_dir, "fact_orders.csv"), index=False)
    print(f"RetailPulse synthetic order records generated in {output_dir}/")
    return df_cust, df_ord


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="RetailPulse Synthetic Data Generator")
    parser.add_argument("--customers", type=int, default=500)
    parser.add_argument("--records", type=int, default=6000)
    parser.add_argument("--out", type=str, default="data")
    args = parser.parse_args()
    generate_dataset(n_customers=args.customers, n_orders=args.records, output_dir=args.out)
