import pandas as pd

def transform_product(data):
    data = data[['title','description','price']]
    data = data.rename(columns={'title':'product_name','description':'product_description','price':'product_price'})

    return data

def transform_user(data):
    data = data.rename(columns={'username':'user_name','email':'user_email'})

    return data