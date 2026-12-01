 #order rows
 orders: 99441 rows 

| Column | Nulls | Null % |
|---|---:|---:|
| order_id | 0 | 0% |
| customer_id | 0 | 0% |
| order_status | 0 | 0% |
| order_purchase_timestamp | 0 | 0% |
| order_approved_at | 160 | 0.16% |
| order_delivered_carrier_date | 1,783 | 1.79% |
| order_delivered_customer_date | 2,965 | 2.98% |
| order_estimated_delivery_date | 0 | 0% |



items: 112650 rows
| Column | Nulls | Null % |
|---|---:|---:|
| order_id | 0 | 0% |
| order_item_id | 0 | 0% |
| product_id | 0 | 0% |
| seller_id | 0 | 0% |
| shipping_limit_date | 0 | 0% |
| price | 0 | 0% |
| freight_value | 0 | 0% |


payments: 103886 rows
| Column | Nulls | Null % |
|---|---:|---:|
| order_id | 0 | 0% |
| payment_sequential | 0 | 0% |
| payment_type | 0 | 0% |
| payment_installments | 0 | 0% |
| payment_value | 0 | 0% |


reviews: 99224 rows
| Column | Nulls | Null % |
|---|---:|---:|
| review_id | 0 | 0% |
| order_id | 0 | 0% |
| review_score | 0 | 0% |
| review_comment_title | 87,656 | 88.34% |
| review_comment_message | 58,247 | 58.7% |
| review_creation_date | 0 | 0% |
| review_answer_timestamp | 0 | 0% |

customers: 99441 rows
| Column | Nulls | Null % |
|---|---:|---:|
| customer_id | 0 | 0% |
| customer_unique_id | 0 | 0% |
| customer_zip_code_prefix | 0 | 0% |
| customer_city | 0 | 0% |
| customer_state | 0 | 0% |


sellers: 3095 rows
| Column | Nulls | Null % |
|---|---:|---:|
| seller_id | 0 | 0% |
| seller_zip_code_prefix | 0 | 0% |
| seller_city | 0 | 0% |
| seller_state | 0 | 0% |


products: 32951 rows
| Column | Nulls | Null % |
|---|---:|---:|
| product_id | 0 | 0% |
| product_category_name | 610 | 1.85% |
| product_name_lenght | 610 | 1.85% |
| product_description_lenght | 610 | 1.85% |
| product_photos_qty | 610 | 1.85% |
| product_weight_g | 2 | 0.01% |
| product_length_cm | 2 | 0.01% |
| product_height_cm | 2 | 0.01% |
| product_width_cm | 2 | 0.01% |


| Data Quality Check | Result |
|---|---:|
| Duplicate orders (`order_id`) | 0 |
| Duplicate reviews (`review_id`) | 789 |
| Orders with more than 1 review row | 547 |
| Duplicate order items (`order_id`, `order_item_id`) | 0 |
| Duplicate customers (`customer_id`) | 0 |

| order_status | count |
|---|---:|
| invoiced | 314 |
| processing | 301 |
| shipped | 1,107 |
| unavailable | 609 |
| created | 5 |
| approved | 2 |
| delivered | 96,478 |
| canceled | 625 |


| customer_state | count |
|---|---:|
| AC | 81 |
| AL | 413 |
| AM | 148 |
| AP | 68 |
| BA | 3,380 |
| CE | 1,336 |
| DF | 2,140 |
| ES | 2,033 |
| GO | 2,020 |
| MA | 747 |
| MG | 11,635 |
| MS | 715 |
| MT | 907 |
| PA | 975 |
| PB | 536 |
| PE | 1,652 |
| PI | 495 |
| PR | 5,045 |
| RJ | 12,852 |
| RN | 485 |
| RO | 253 |
| RR | 46 |
| RS | 5,466 |
| SC | 3,637 |
| SE | 350 |
| SP | 41,746 |
| TO | 280 |


delivered but no delivery date: 8
delivered before purchase: 0

| product_category_name |
|---|
| pc_gamer |
| portateis_cozinha_e_preparadores_de_alimentos |