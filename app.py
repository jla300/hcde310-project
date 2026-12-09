from flask import Flask, render_template, request
from kroger import get_products
from plates import get_recipes

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/list")
def list():
    return render_template("list.html")

@app.route("/product_search")
def home():
    return render_template("products.html")

@app.route("/product_details")
def home():
    return render_template("products-details.html")
    
@app.route("/recipe_search")
def home():
    return render_template("recipes.html")

@app.route("/recipe_details")
def home():
    return render_template("recipe-details.html")