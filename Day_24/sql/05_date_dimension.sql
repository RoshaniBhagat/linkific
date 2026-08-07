SET search_path TO warehouse;

INSERT INTO dim_date
(
    date_key,
    full_date,
    day,
    month,
    month_name,
    quarter,
    year,
    week,
    weekday,
    weekday_name,
    is_weekend,
    is_month_start,
    is_month_end,
    day_of_year,
    holiday_flag
)

SELECT

    TO_CHAR(d,'YYYYMMDD')::INTEGER AS date_key,

    d AS full_date,

    EXTRACT(DAY FROM d),

    EXTRACT(MONTH FROM d),

    TO_CHAR(d,'Month'),

    EXTRACT(QUARTER FROM d),

    EXTRACT(YEAR FROM d),

    EXTRACT(WEEK FROM d),

    EXTRACT(ISODOW FROM d),

    TO_CHAR(d,'Day'),

    CASE
        WHEN EXTRACT(ISODOW FROM d) IN (6,7)
        THEN TRUE
        ELSE FALSE
    END,

    CASE
        WHEN d = DATE_TRUNC('month',d)
        THEN TRUE
        ELSE FALSE
    END,

    CASE
        WHEN d = (DATE_TRUNC('month',d) + INTERVAL '1 month -1 day')::DATE
        THEN TRUE
        ELSE FALSE
    END,

    EXTRACT(DOY FROM d),

    FALSE

FROM generate_series(

    '2020-01-01'::DATE,

    '2035-12-31'::DATE,

    '1 day'

) d;