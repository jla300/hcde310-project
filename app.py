import random
import string

from flask import Flask, json, render_template, request
from kroger import get_products, get_product_by_id
from plates import get_recipes, get_recipe_by_id

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

def load_data():
    # Reads lists.json. If the file is missing or empty, treat it as "no data yet"
    try:
        with open("lists.json", "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

@app.route("/login", methods=["GET", "POST"])
def login():
    # Just visiting: show the empty form
    if request.method == "GET":
        return render_template("login.html")

    # Form submitted
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    lists_data = load_data()

    if username in lists_data and lists_data[username] == password:
        return render_template("login.html", success="Login successful.")
    return render_template("login.html", error="Invalid username or password.")

@app.route("/signup", methods=["GET", "POST"])
def signup():
    # A plain visit (clicking the Signup link) just shows the empty form
    if request.method == "GET":
        return render_template("signup.html")

    # From here on, the form was submitted (POST)
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if username == "" or password == "":
        return render_template("signup.html", error="Username and password cannot be empty.")

    lists_data = load_data()

    if username in lists_data:
        return render_template("signup.html", error="Username already exists.")

    lists_data[username] = password
    with open("lists.json", "w") as f:
        json.dump(lists_data, f)

    return render_template("signup.html", success="Account created.")

@app.route("/list")
def list():
    # create new list with unique identifying code
    list_id = "".join(random.choices(string.ascii_letters + string.digits, k=6))  # AI-written: generates a random 6-character alphanumeric string to be used as the unique identifier for the list
    list_name = request.form.get("list_name")
    # save list id to .json file, under user account, along with list name and contents
    lists_data = load_data()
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