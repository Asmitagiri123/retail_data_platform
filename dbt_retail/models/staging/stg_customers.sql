with source as (

    select * from {{ source('bronze', 'raw_customers') }}

),

renamed as (

    select
        customer_id,
        initcap({{ clean_text('customer_name') }})     as customer_name,
        lower({{ clean_text('email') }})               as email,
        {{ standardize_phone('phone') }}               as phone,
        city,
        upper(loyalty_tier)                            as loyalty_tier,
        try_to_date(signup_date)                       as signup_date,
        try_to_date(updated_at)                        as updated_at
    from source

)

select * from renamed