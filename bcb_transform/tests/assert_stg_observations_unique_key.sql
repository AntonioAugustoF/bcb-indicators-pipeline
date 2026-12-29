select
    series_code,
    observation_date,
    count(*) as n_rows
from {{ ref('stg_bcb__observations') }}
group by series_code, observation_date
having count(*) > 1