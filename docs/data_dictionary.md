# RetailPulse Data Dictionary

## Dimension Tables

- `dim_customer`: Customer cohort table (`customer_id`, `customer_segment`, `first_order_date`, `rfm_score`).
- `dim_product`: Merchandising SKU catalog (`product_id`, `product_name`, `category`, `cost_price`, `retail_price`).

## Fact Table

- `fact_orders`: Order line items (`order_id`, `customer_id`, `order_date`, `channel`, `gross_sales`, `discount_amount`, `shipping_cost`, `net_margin`).
