{# Remove spaces around a text and turn an empty text into NULL #}
{% macro clean_text(column) -%}
    nullif(trim({{ column }}), '')
{%- endmacro %}


{# Keep only the last 10 digits of a phone number: +977-9812345678 and 9812345678 become 9812345678 #}
{% macro standardize_phone(column) -%}
    right(regexp_replace({{ column }}, '[^0-9]', ''), 10)
{%- endmacro %}


{# One standard value for every way people write a payment method (like single / no / k for marital status) #}
{% macro standardize_payment_method(column) -%}
    case
        when upper(trim({{ column }})) in ('CASH', 'NAKAD') then 'CASH'
        when upper(trim({{ column }})) in ('CARD', 'CREDIT CARD', 'DEBIT CARD', 'VISA') then 'CARD'
        when upper(trim({{ column }})) in ('ESEWA', 'E-SEWA', 'E SEWA') then 'ESEWA'
        when upper(trim({{ column }})) in ('KHALTI') then 'KHALTI'
        when upper(trim({{ column }})) in ('FONEPAY', 'FONE PAY', 'FONE-PAY') then 'FONEPAY'
        else 'OTHER'
    end
{%- endmacro %}