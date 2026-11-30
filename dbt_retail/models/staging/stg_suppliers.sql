with source as (

    select * from {{ source('bronze', 'raw_suppliers') }}

),

renamed as (

    select
        supplier_id,
        supplier_name,
        city
    from source

)

select * from renamed