from flask import Flask, render_template, request
from kroger import get_products
from plates import get_recipes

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

    return render_template("login.html")

@app.route("/signup")
def signup():
    # signup page for user to create account
    username = request.form.get("username")
    password = request.form.get("password")
    # checks if username already exists in lists.json file
    
    # if username exists, returns an error message
    # if username does not exist, creates new user account and saves to lists.json file


    return render_template("signup.html")

@app.route("/list")
def list():
    # create new list with unique identifying code
    # save list id to .json file


    return render_template("list.html")

@app.route("/product_search")
def product_search():
    # product search 


    return render_template("products.html")

@app.route("/product_details")
def product_details():
    # product details 


    return render_template("products-details.html")
    
@app.route("/recipe_search")
def recipe_search():
    # recipe search 


    return render_template("recipes.html")

@app.route("/recipe_details")
def recipe_details():
    # recipe details 


    return render_template("recipe-details.html")