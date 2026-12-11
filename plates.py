import os
import requests
from dotenv import load_dotenv
from pprint import pprint

load_dotenv()
tinykey = os.getenv("tinykey")

# Initial checks that keys were obtained from .env
print(tinykey is None)

def get_recipes(term):
    tiny_response = requests.get(
        'https://api.tinyplates.dev/search?',
        headers={"Authorization": f"Bearer {tinykey}"},                         # same functionality as seen in the Kroger API call, encodes authorization credentials into HTTP link
        params={
            "query" : term,
            "limit" : 1,
            
        }
    )
    recipes = tiny_response.json()
    pprint (recipes)

get_recipes("potato")