from sqlalchemy import create_engine
import pandas as pd 
try:
    engine=create_engine("postgresql://postgres:1234567890@localhost:5432/ecommerce")
except Exception as e :
    print("data_load is unsuccesful")
    print(f"This is the Exception : \n{e}")
def total_succesful_orders():
    orders=pd.read_sql("""select count(order_id) as successfull_orders from public."Order_dataset" where order_status='delivered'  ;""",engine)  
    return orders
def Customers_demography():
    customer_demography=pd.read_sql("""select c.customer_state,count(c.customer_unique_id) as count_of_customers from public."Customers" c group by 
c.customer_state order by 
count_of_customers DESC LIMIT 5  ;""",engine)
    return customer_demography
def order_status():
    order_status_counts=pd.read_sql("""select o.order_status ,ROUND(Sum(p.payment_value)::numeric,2) as total_payments ,Case when o.order_status='delivered' Then 'completed' when o.order_status='canceled' then 'Failed' else 'in_progress' end as status_category from
public."Customers" c INNER JOIN public."Order_dataset" o on c.customer_id=o.customer_id 
INNER JOIN public."Order_payments" p on o.order_id=p.order_id  group by 
o.order_status ;""",engine)
    return order_status_counts
def Monthly_Orders():
    monthly_orders=pd.read_sql("""SELECT 
    EXTRACT('month' FROM o.order_purchase_timestamp::timestamp) AS month_2017,
    TO_CHAR(o.order_purchase_timestamp::timestamp, 'FMMonth') AS month_name,
    COUNT(o.order_id) AS total_orders  
FROM public."Order_dataset" o 
WHERE EXTRACT('year' FROM o.order_purchase_timestamp::timestamp) = 2017 
GROUP BY month_2017, TO_CHAR(o.order_purchase_timestamp::timestamp, 'FMMonth')
ORDER BY month_2017;""",engine)
    return monthly_orders
def top_5_states_rev():
    top_5_rev=pd.read_sql("""SELECT c.customer_state, ROUND(SUM(p.payment_value)::numeric, 2)as total_payments,
ROUND(
        (100 * SUM(p.payment_value) / SUM(SUM(p.payment_value)) OVER())::numeric, 
        2
    ) AS percentage_of_total 
FROM public."Customers" c 
INNER JOIN public."Order_dataset" o ON c.customer_id = o.customer_id 
INNER JOIN public."Order_payments" p ON o.order_id = p.order_id  
GROUP BY c.customer_state
ORDER BY total_payments DESC
LIMIT 5;""",engine)
    return top_5_rev
def customer_retention():
    customer_r = pd.read_sql("""
SELECT 
    COUNT(*) as total_customers,
    SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) as repeat_customers,
    ROUND(100.0 * SUM(CASE WHEN order_count > 1 THEN 1 ELSE 0 END) / COUNT(*), 2) as retention_rate
FROM (
    SELECT customer_unique_id, COUNT(o.order_id) as order_count
    FROM public."Customers" c
    INNER JOIN public."Order_dataset" o ON c.customer_id = o.customer_id
    GROUP BY customer_unique_id
) subquery
""", engine)
    return customer_r
def top_sellers_by_revenue():
    top_sellers=pd.read_sql("""
select seller ,Rank() 
over(order by total_revenue DESC)
as ranks, total_revenue
from (select s.seller_id as seller, ROUND(SUM(p.payment_value)::numeric,2)
as total_revenue from public."Sellers"s INNER join public."Order_items" ord on s.seller_id=ord.seller_id INNER JOIN public."Order_payments" p on ord.order_id =p.order_id group by s.seller_id)subquery
order by ranks limit 10;
""",engine)
    return top_sellers
def low_rated_categ():
    low_r=pd.read_sql('''
SELECT 
    pt.product_category_name_english,
    ROUND(AVG(r.review_score)::numeric, 2) AS avg_review_score
FROM public."Order_reviews" r 
INNER JOIN public."Order_items" ord ON r.order_id = ord.order_id 
INNER JOIN public."Order_products" pr ON ord.product_id = pr.product_id 
INNER JOIN public."Product_category" pt ON pr.product_category_name = pt.product_category_name
GROUP BY pt.product_category_name_english
ORDER BY avg_review_score ASC 
LIMIT 5''',engine)
    return low_r
def payement_analysis():
    payment_an=pd.read_sql('''select o.order_status ,ROUND(Sum(p.payment_value)::numeric,2) as total_payments from
public."Customers" c INNER JOIN public."Order_dataset" o on c.customer_id=o.customer_id 
INNER JOIN public."Order_payments" p on o.order_id=p.order_id  group by 
o.order_status ;
''',engine)
    return payment_an
def customer_seg():
    customer_segment=pd.read_sql('''-- Average order value by state — actionable insight hai
SELECT 
    c.customer_state,
    ROUND(AVG(p.payment_value)::numeric, 2) as avg_order_value,
    COUNT(DISTINCT o.order_id) as total_orders
FROM public."Customers" c
INNER JOIN public."Order_dataset" o ON c.customer_id = o.customer_id
INNER JOIN public."Order_payments" p ON o.order_id = p.order_id
GROUP BY c.customer_state
ORDER BY avg_order_value DESC
LIMIT 10
''',engine)
    return customer_segment
def _time():
    time_=pd.read_sql('''
SELECT 
    c.customer_state,
    ROUND(AVG(
        EXTRACT(DAY FROM (o.order_delivered_customer_date::timestamp - 
        o.order_purchase_timestamp::timestamp))
    )::numeric, 1) as avg_delivery_days
FROM public."Order_dataset" o
INNER JOIN public."Customers" c ON o.customer_id = c.customer_id
WHERE o.order_delivered_customer_date IS NOT NULL
GROUP BY c.customer_state
ORDER BY avg_delivery_days DESC
LIMIT 10;
''',engine)
    return time_
def high_rated_categ():
    high_r=pd.read_sql('''
SELECT 
    pt.product_category_name_english,
    ROUND(AVG(r.review_score)::numeric, 2) AS avg_review_score
FROM public."Order_reviews" r 
INNER JOIN public."Order_items" ord ON r.order_id = ord.order_id 
INNER JOIN public."Order_products" pr ON ord.product_id = pr.product_id 
INNER JOIN public."Product_category" pt ON pr.product_category_name = pt.product_category_name
GROUP BY pt.product_category_name_english
ORDER BY avg_review_score DESC
LIMIT 5;''',engine)
    return high_r

    