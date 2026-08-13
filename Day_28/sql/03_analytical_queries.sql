SELECT
    COUNT(DISTINCT order_id) AS total_orders,

    COUNT(DISTINCT customer_id) AS total_customers,

    SUM(quantity) AS total_units,

    ROUND(SUM(net_sales), 2) AS total_sales,

    ROUND(SUM(profit), 2) AS total_profit,

    ROUND(
        SUM(profit) /
        NULLIF(SUM(net_sales), 0) * 100,
        2
    ) AS profit_margin_pct,

    ROUND(
        SUM(net_sales) /
        NULLIF(COUNT(DISTINCT order_id), 0),
        2
    ) AS average_order_value

FROM analytics.fact_sales

WHERE status = 'Completed';


SELECT
    d.year,
    d.month_num,
    d.month_year,

    ROUND(SUM(f.net_sales), 2) AS sales,

    ROUND(SUM(f.profit), 2) AS profit,

    COUNT(DISTINCT f.order_id) AS orders

FROM analytics.fact_sales f

JOIN analytics.dim_date d
    ON f.order_date = d.date

WHERE f.status = 'Completed'

GROUP BY
    d.year,
    d.month_num,
    d.month_year

ORDER BY
    d.year,
    d.month_num;


SELECT
    p.category,

    ROUND(SUM(f.net_sales), 2) AS sales,

    ROUND(SUM(f.profit), 2) AS profit,

    SUM(f.quantity) AS units,

    ROUND(
        SUM(f.profit) /
        NULLIF(SUM(f.net_sales), 0) * 100,
        2
    ) AS margin_pct

FROM analytics.fact_sales f

JOIN analytics.dim_product p
    ON f.product_id = p.product_id

WHERE f.status = 'Completed'

GROUP BY p.category

ORDER BY sales DESC;


SELECT
    c.region,

    COUNT(DISTINCT f.order_id) AS orders,

    ROUND(SUM(f.net_sales), 2) AS sales,

    ROUND(SUM(f.profit), 2) AS profit

FROM analytics.fact_sales f

JOIN analytics.dim_customer c
    ON f.customer_id = c.customer_id

WHERE f.status = 'Completed'

GROUP BY c.region

ORDER BY sales DESC;


SELECT
    channel,

    COUNT(DISTINCT order_id) AS orders,

    ROUND(SUM(net_sales), 2) AS sales,

    ROUND(SUM(profit), 2) AS profit,

    ROUND(
        SUM(net_sales) /
        NULLIF(COUNT(DISTINCT order_id), 0),
        2
    ) AS average_order_value

FROM analytics.fact_sales

WHERE status = 'Completed'

GROUP BY channel

ORDER BY sales DESC;


SELECT
    p.product_name,
    p.category,

    SUM(f.quantity) AS units,

    ROUND(SUM(f.net_sales), 2) AS sales,

    ROUND(SUM(f.profit), 2) AS profit

FROM analytics.fact_sales f

JOIN analytics.dim_product p
    ON f.product_id = p.product_id

WHERE f.status = 'Completed'

GROUP BY
    p.product_name,
    p.category

ORDER BY sales DESC

LIMIT 10;

SELECT
    c.segment,

    COUNT(DISTINCT f.customer_id) AS customers,

    COUNT(DISTINCT f.order_id) AS orders,

    ROUND(SUM(f.net_sales), 2) AS sales,

    ROUND(SUM(f.profit), 2) AS profit

FROM analytics.fact_sales f

JOIN analytics.dim_customer c
    ON f.customer_id = c.customer_id

WHERE f.status = 'Completed'

GROUP BY c.segment

ORDER BY sales DESC;

WITH monthly AS (

    SELECT
        d.year,
        d.month_num,
        d.month_year,
        SUM(f.net_sales) AS sales

    FROM analytics.fact_sales f

    JOIN analytics.dim_date d
        ON f.order_date = d.date

    WHERE f.status = 'Completed'

    GROUP BY
        d.year,
        d.month_num,
        d.month_year
)

SELECT
    year,
    month_num,
    month_year,

    ROUND(sales, 2) AS monthly_sales,

    ROUND(
        SUM(sales) OVER (
            ORDER BY year, month_num
        ),
        2
    ) AS running_sales

FROM monthly

ORDER BY
    year,
    month_num;

WITH yearly AS (

    SELECT
        d.year,
        SUM(f.net_sales) AS sales

    FROM analytics.fact_sales f

    JOIN analytics.dim_date d
        ON f.order_date = d.date

    WHERE f.status = 'Completed'

    GROUP BY d.year
)

SELECT
    year,

    ROUND(sales, 2) AS sales,

    ROUND(
        sales -
        LAG(sales) OVER (ORDER BY year),
        2
    ) AS sales_change,

    ROUND(
        (
            sales /
            NULLIF(
                LAG(sales) OVER (ORDER BY year),
                0
            ) - 1
        ) * 100,
        2
    ) AS yoy_growth_pct

FROM yearly

ORDER BY year;


SELECT
    p.category,

    ROUND(SUM(f.net_sales), 2) AS sales,

    ROUND(SUM(f.profit), 2) AS profit,

    ROUND(
        SUM(f.profit) /
        NULLIF(SUM(f.net_sales), 0) * 100,
        2
    ) AS margin_pct,

    RANK() OVER (
        ORDER BY
        SUM(f.profit) /
        NULLIF(SUM(f.net_sales), 0)
        DESC
    ) AS margin_rank

FROM analytics.fact_sales f

JOIN analytics.dim_product p
    ON f.product_id = p.product_id

WHERE f.status = 'Completed'

GROUP BY p.category

ORDER BY margin_rank;