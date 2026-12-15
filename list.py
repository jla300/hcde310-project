# import 
import json
from urllib import request

from kroger import get_products, get_product_by_id
from plates import get_recipe_by_id, get_recipes

# data structure hierarchy: user, list id, list name, list contents

user = ""
list_id = ""
list_name = ""
# list item format: {"product_name" : "", "product_price": #.##, "product_quantity": #}
list_contents = {}

# for each function, short description, inputs and returns

def new_list():
    """user creating a new list"""
    # input: list name, default list name is "My List"
    # if no list name is provided, use "My List"
    if list_name.strip() == "":
        list_name = "My List"
    # load lists.json to check existing list IDs
    # creates list ID, 6-character randomized alphanumeric String
    # all IDs should be saved to lists.json and no two lists should have the same ID
    # list ID, list name, and list contents should all be saved to lists.json
    with open("lists.json", "r") as f:
        lists = json.load(f)
    lists[list_id] = {"name": list_name, "contents": list_contents}
    with open("lists.json", "w") as f:
        json.dump(lists, f)

def add_item(item_name, item_price):
    """user adding an item to the list"""
    # input: item name, item price
    # gets item name from form, uses find_price() to find price of item/product, adds item to list contents
    list_contents[item_name] = {"product_price": item_price, "product_quantity": 1}
    # appends item to a list of dictionaries formatted as: {"product_name" : "", "product_price": #.##, "product_quantity": #} stored in list_contents alongside list ID and list name in lists.json
    with open("lists.json", "r") as f:
        lists = json.load(f)
    lists[list_id]["contents"][item_name] = {"product_price": item_price, "product_quantity": 1}
    with open("lists.json", "w") as f:
        json.dump(lists, f)
    # return: error if fails
    return None

def set_quantity(item_name, quantity):
    """sets item quantity"""
    # input: user input integer value
    # gets user input from form
    quantity = request.form.get("quantity")
    # sets quantity of item in the list, must reference item from list contents when changing value, default value is 1
    list_contents[item_name]["product_quantity"] = int(quantity)
    # return: error if fails
    return None

def remove_item(item_name):
    """user removing an item from the list"""
    # input: item name taken from list contents
    # gets item name from form
    item_name = request.form.get("item_name")
    # removes item from list contents
    del list_contents[item_name]
    # return: error if fails
    return None

def clear():
    """user clearing all items from the list"""
    # clears all items from list contents
    list_contents.clear()
    # return: error if fails
    return None

def find_price(item_name):
    """finding price of item/product using Kroger API call"""
    # input: item name
    # item_name = request.form.get("item_name")
    # uses get_products() to find price of item/product
    price = get_product_by_id(item_name)["data"][0]["items"][0]["price"]["regular"]
    # return: price of item/product
    return price

def product_search():
    """searches for products using query and Kroger API"""
    # get search query from text field/search bar
    query = request.form.get("query")
    # use get_products()
    products = get_products(query)
    # return: list of products
    return products

def recipe_search():
    """searches for recipes using query and TinyPlates API"""
    # get search query from text field/search bar
    query = request.form.get("query")
    # use get_recipes()
    recipes = get_recipes(query)
    # return: list of recipes
    return recipes

def add_ingredients(recipe_id):
    """adds ingredients from recipe to list"""
    # input: recipe ID
    # gets recipe ID from form
    recipe_id = request.form.get("recipe_id")
    # uses get_recipe_by_id() to find ingredients of recipe
    recipe = get_recipe_by_id(recipe_id)
    # loops call to Kroger API to find each ingredient
    for ingredient in recipe["ingredients"]:
        # find the price of each ingredient
        price = find_price(ingredient)
        # add each ingredient to the list
        add_item(ingredient, price)

def save_list():
    """saves list and data to lists.json"""
    # saves any changes about the list to lists.json (list name, list contents, list ID should never change)
    with open("lists.json", "r") as f:
        lists = json.load(f)
    lists[list_id] = {"name": list_name, "contents": list_contents}
    with open("lists.json", "w") as f:
        json.dump(lists, f)

def load_list(list_id):
    """loads list and data from lists.json"""
    # loads list by list ID from lists.json, user must log in and list IDs are stored with the user's account
    # list name and contets fall under the list ID and should be loaded into the list object in memory
    with open("lists.json", "r") as f:
        lists = json.load(f)
    return lists[list_id]