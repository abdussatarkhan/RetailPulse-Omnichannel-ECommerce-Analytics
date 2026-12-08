"""Automated tests for RetailPulse Omnichannel E-Commerce pipeline & metrics."""

import importlib.util
import os
import pandas as pd


def _load_generator():
    script_path = os.path.join(os.path.dirname(__file__), "..", "scripts", "01_generate_synthetic_data.py")
    spec = importlib.util.spec_from_file_location("retail_gen", script_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_retail_data(tmp_path):
    mod = _load_generator()
    mod.generate_dataset(n_customers=50, n_orders=300, output_dir=str(tmp_path))

    cust_csv = tmp_path / "dim_customer.csv"
    orders_csv = tmp_path / "fact_orders.csv"
    assert cust_csv.is_file()
    assert orders_csv.is_file()

    customers = pd.read_csv(cust_csv)
    orders = pd.read_csv(orders_csv)
    assert len(customers) == 50
    assert len(orders) == 300
    assert set(orders["customer_id"]).issubset(set(customers["customer_id"]))
    assert (orders["gross_sales"] >= 15.0).all()
    expected_margin = ((orders["gross_sales"] - orders["discount_amount"]) * 0.42).round(2)
    assert (orders["net_margin"] == expected_margin).all()
    assert orders["gross_sales"].sum() > 0
