import random
import string

from flask import Flask, json, render_template, request
from kroger import get_products, get_product_by_id
from plates import get_recipes, get_recipe_by_id

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login")
def login():
    # login page for user to enter credentials
    username = request.form.get("username")
    password = request.form.get("password")
    # checks user credentials against stored data in lists.json file
    # if credentials are valid, logs in the user
    # if credentials are invalid, returns an error message
    with open("lists.json", "r") as f:
        lists_data = json.load(f)
    if username in lists_data and lists_data[username] == password:
        return render_template("login.html", success="Login successful.")
    else:
        return render_template("login.html", error="Invalid username or password.")

@app.route("/signup")
def signup():
    # signup page for user to create account
    username = request.form.get("username")
    password = request.form.get("password")
    # checks if username already exists in lists.json file
    # if username exists, returns an error message
    # if username does not exist, creates new user account and saves to lists.json file
    if username.strip() == "" or password.strip() == "":
        return render_template("signup.html", error="Username and password cannot be empty.")
    # Check if username already exists
    # If it does, return an error message
    # If it doesn't, create a new user account and save to lists.json file
    with open("lists.json", "r") as f:
        lists_data = json.load(f)
    if username in lists_data:
        return render_template("signup.html", error="Username already exists.")
    # Create a new user account and save to lists.json file
    lists_data[username] = password
    with open("lists.json", "w") as f:      # saves the updated lists.json file with the new user account
        json.dump(lists_data, f)

    return render_template("signup.html")

@app.route("/list")
def list():
    # create new list with unique identifying code
    list_id = "".join(random.choices(string.ascii_letters + string.digits, k=6))  # AI-written: generates a random 6-character alphanumeric string to be used as the unique identifier for the list
    list_name = request.form.get("list_name")
    # save list id to .json file, under user account, along with list name and contents
    with open("lists.json", "r") as f:
        lists_data = json.load(f)
    lists_data[list_id] = {"name": list_name, "contents": {}}
    with open("lists.json", "w") as f:
        json.dump(lists_data, f)

    return render_template("list.html")

@app.route("/product_search")
def product_search():
    # product search 
    query = request.form.get("query")
    products = get_products(query)

    return render_template("products.html", products=products)

@app.route("/product_details")
def product_details():
    # product details, page for user to view a product's details and add it to their list
    product_id = request.form.get("product_id")
    product = get_product_by_id(product_id)

    return render_template("products-details.html", product=product)
    
@app.route("/recipe_search")
def recipe_search():
    # recipe search 
    query = request.form.get("query")
    recipes = get_recipes(query)

    return render_template("recipes.html")

@app.route("/recipe_details")
def recipe_details():
    # recipe details 
    recipe_id = request.form.get("recipe_id")
    recipe = get_recipe_by_id(recipe_id)

    return render_template("recipe-details.html", recipe=recipe)