-- RetailPulse Channel Contribution Margin & RFM Segment Queries

-- 1. Omnichannel Net Margin & Discount Intensity
SELECT
    channel,
    COUNT(order_id) AS total_orders,
    ROUND(SUM(gross_sales), 2) AS gross_sales,
    ROUND(SUM(discount_amount), 2) AS total_discounts,
    ROUND(SUM(net_margin), 2) AS total_net_margin,
    ROUND(SUM(net_margin) / NULLIF(SUM(gross_sales), 0) * 100, 2) AS net_margin_pct
FROM fact_orders
GROUP BY channel
ORDER BY gross_sales DESC;

-- 2. RFM Segment Contribution Ranking
SELECT
    c.customer_segment,
    COUNT(DISTINCT o.customer_id) AS active_customers,
    COUNT(o.order_id) AS order_count,
    ROUND(AVG(c.rfm_score), 1) AS avg_rfm_score,
    ROUND(SUM(o.net_margin), 2) AS segment_net_margin,
    RANK() OVER (ORDER BY SUM(o.net_margin) DESC) AS margin_rank
FROM fact_orders o
JOIN dim_customer c ON o.customer_id = c.customer_id
GROUP BY c.customer_segment
ORDER BY segment_net_margin DESC;
