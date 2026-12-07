select order_id, order_date, amount_cents
from {{ source('bronze', 'orders') }}
