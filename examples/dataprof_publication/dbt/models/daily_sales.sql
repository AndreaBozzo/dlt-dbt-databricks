select
    order_date,
    count(*) as order_count,
    sum(amount_cents) as revenue_cents
from {{ ref('stg_orders') }}
group by order_date
