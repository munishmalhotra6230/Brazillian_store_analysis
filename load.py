import pandas as pd 
from sqlalchemy import create_engine
try:
    engine=create_engine("postgresql://postgres:password@localhost:5432/ecommerce")
except Exception as e :
    print("data_load is unsuccesful")
    print(f"This is the Exception : \n{e}")
else:
    try:
        customer_dataset=pd.read_csv(r"data/olist_customers_dataset.csv")
        customer_location=pd.read_csv(r"data/olist_geolocation_dataset.csv")
        order_items=pd.read_csv(r"data/olist_order_items_dataset.csv")
        order_payments=pd.read_csv(r"data/olist_order_payments_dataset.csv")
        order_reviews=pd.read_csv(r"data/olist_order_reviews_dataset.csv")
        order_datset=pd.read_csv(r"data/olist_orders_dataset.csv")
        order_products=pd.read_csv(r"data/olist_products_dataset.csv")
        sellers=pd.read_csv(r"data/olist_sellers_dataset.csv")
        product_category=pd.read_csv(r"data/product_category_name_translation.csv")
        print("The data loaded from csv files is successfull")
    except Exception as e :
        print("There is error during the  loading csv")
    else:
        customer_dataset.to_sql("Customers",engine,if_exists='replace',index=False)    
        customer_location.to_sql("Customer_location",engine,if_exists='replace',index=False)    
        order_items.to_sql("Order_items",engine,if_exists='replace',index=False)    
        order_payments.to_sql("Order_payments",engine,if_exists='replace',index=False)    
        order_reviews.to_sql("Order_reviews",engine,if_exists='replace',index=False)    
        order_datset.to_sql("Order_dataset",engine,if_exists='replace',index=False)    
        order_products.to_sql("Order_products",engine,if_exists='replace',index=False)  
        sellers.to_sql("Sellers",engine,if_exists='replace',index=False)    
        product_category.to_sql("Product_category",engine,if_exists='replace',index=False) 
        print("The data loaded to Sql server is succesfull")     

   

