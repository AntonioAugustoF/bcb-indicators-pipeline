select
    series_code,
    strptime(data, '%d/%m/%Y')::date as observation_date,
    valor::decimal(18, 6) as value,
    loaded_at as _loaded_at
from {{ source('bcb', 'raw_observations') }}