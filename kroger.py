import os
import requests
from dotenv import load_dotenv
from requests.auth import HTTPBasicAuth
from pprint import pprint

load_dotenv()
kr_id = os.getenv("client_id")
kr_st = os.getenv("client_secret")

# Initial checks that keys were obtained from .env
print(kr_id is None)
print(kr_st is None)

# Kroger Sample Response
kr_url = "https://api.kroger.com"

# From Claude
# Function used to send request to server for access token
# Comments are written by me to explain my understanding of what each line of code does
def fetch_new_token():
    token_resp = requests.post(                                                 # requests.post() is the method from the requests library that sends data rather than obtain data like requests.get()
        f"{kr_url}/v1/connect/oauth2/token",                                    # formatted URL, endpoints lead to a connection/page that provides the access token
        auth=HTTPBasicAuth(kr_id, kr_st),                                       # "auth" indicates authentication, HTTPBasicAuth is a tool from the requests.auth package that encodes the following credentials (kr_id & kr_st) into the URL sent to the server
        headers={"Content-Type": "application/x-www-form-urlencoded"},          # HTTP headers are key-value pairs that encode more metadata into HTTP links when they are sent between servers. In this case, the 'Content Type' header indicates the type of information being sent through this link
        data={"grant_type": "client_credentials", "scope": "product.compact"}   # these data fields are parameters which control what requests are granted access and what they get access to, in this case, using my credentials granted me access to Kroger's product data
    )
    token_resp.raise_for_status()                                               # built-in method in the requests library that catches when an HTTP request fails and raises an exception, this was the failsave/catch implemented by Claude,  could use "if token_resp.status_code() == 200:" to catch failed requests instead
    token_data = token_resp.json()                                              # storing json file data from token_resp function
    # print(token_data)                                                           # I needed this to check for key names for expiry time and access token
    return token_data["access_token"]                                   # sets access_token equal to the value linked to the key "access_token" in the data received from the server (a String that is the access token)
    # print(token_data.get("expires_in"))                                         # these access tokens expire after a time, prints value linked with key "expires_in"

# access_token = fetch_new_token()
# # # API Call request using access token
# kr_response = requests.get(
#     f"{kr_url}/v1/products",                                                # used base URL with different endpoints to access product data
#     headers={"Authorization": f"Bearer {access_token}",                     # sends authorization credentials using a header, formatted as "Bearer {access_token}". Again, headers encode metadata into the HTTP link
#         "Accept": "application/json",},                                     # this is similar to the 'Content Type' header, it encodes metadata to tell the server what is expected from the request (a json file)
#     params={
#         "filter.term" : "milk",                                             # similar to a search, filters data using a linked String value
#         "filter.limit" : 5                                                  # limits number of results to appear in the json file/data
#     }
# )
# products = kr_response.json()
# print (products)

def get_products(term):
    access_token = fetch_new_token()
    for attempt in range(2):
        r = requests.get(
            f"{kr_url}/v1/products",
            headers={"Authorization": f"Bearer {access_token}", "Accept": "application/json"},
            params={"filter.term": term, 
                    "filter.limit" : 1,
                    "fields": [""]},
                    # "filter.locationId": location_id},        not necessary for current scope
            timeout=10,
        )
        if r.status_code == 401 and attempt == 0:
            access_token = fetch_new_token()
            continue
        r.raise_for_status()
    return r.json()

def get_product_by_id(product_id):
    access_token = fetch_new_token()
    for attempt in range(2):
        r = requests.get(
            f"{kr_url}/v1/products/{product_id}",
            headers={"Authorization": f"Bearer {access_token}", "Accept": "application/json"},
            timeout=10,
        )
        if r.status_code == 401 and attempt == 0:
            access_token = fetch_new_token()
            continue
        r.raise_for_status()
    return r.json()

# # testing functions
# access_token = fetch_new_token()
# pprint (get_products("potato"))
# # e = get_products("potato")
# # for product in e['data']:
# #     print(product['description'])