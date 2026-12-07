with expected as (
    select order_date, count(*) as order_count, sum(amount_cents) as revenue_cents
    from {{ source('bronze', 'orders') }}
    group by order_date
)
select coalesce(expected.order_date, actual.order_date) as order_date
from expected
full outer join {{ ref('daily_sales') }} as actual
    on expected.order_date = actual.order_date
where expected.order_date is null
   or actual.order_date is null
   or expected.order_count <> actual.order_count
   or expected.revenue_cents <> actual.revenue_cents
