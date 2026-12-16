import requests 
import pandas as pd

base_url = 'https://fakestoreapi.com'

def extract_product():
    url = f"{base_url}/products"

    #if API refused to connect, add headers = headers in get request

#     headers = {
#     "User-Agent": (
#         "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
#         "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
#     ),
#     "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
#     "Accept-Language": "en-US,en;q=0.9",
# }

    response = requests.get(url, timeout=(10,30))
    response.raise_for_status()
    data = response.json()

    product_df = pd.DataFrame(data)

    return product_df

def extract_user():
    url = f"{base_url}/users"

    #if API refused to connect, add headers = headers in get request

#     headers = {
#     "User-Agent": (
#         "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
#         "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
#     ),
#     "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
#     "Accept-Language": "en-US,en;q=0.9",
# }

    response = requests.get(url, timeout=(10,30))
    response.raise_for_status()
    data = response.json()

    user_df = pd.DataFrame(data)

    return user_df