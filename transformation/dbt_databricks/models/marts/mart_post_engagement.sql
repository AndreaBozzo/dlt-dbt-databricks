-- Mart: one row per post with engagement metrics.
-- Compare current engagement to the mart so independent comment updates can trigger a merge.
-- Full-refresh with: dbt build --full-refresh -s mart_post_engagement
{{
    config(
        materialized='incremental',
        incremental_strategy='merge',
        unique_key='post_id',
        file_format='delta',
    )
}}

with post_engagement as (
    select
        p.post_id,
        p.user_id,
        p.title,
        coalesce(c.comment_count, 0) as comment_count,
        coalesce(c.distinct_commenters, 0) as distinct_commenters,
        p._dlt_load_id
    from {{ ref('stg_rest_posts') }} p
    left join {{ ref('int_post_comment_counts') }} c on p.post_id = c.post_id
)

select engagement.*
from post_engagement engagement
{% if is_incremental() %}
left join {{ this }} existing on engagement.post_id = existing.post_id
where existing.post_id is null
    or coalesce(engagement._dlt_load_id, '') <> coalesce(existing._dlt_load_id, '')
    or engagement.comment_count <> existing.comment_count
    or engagement.distinct_commenters <> existing.distinct_commenters
{% endif %}
