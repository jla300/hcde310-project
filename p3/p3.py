# new scope: focus on designing main user flow for one user and one list, ignore login and registration for now
# program and understand the interaction between the two APIs and how data is passed between them. 
# templates: home.html, list.html, recipes.html, recipe_details.html
# focus on user searching for recipes, adding them to their list, and saving list data.

from flask import Flask, json, render_template, request, redirect, url_for
from kroger import get_products, get_product_by_id
from plates import get_recipes, get_recipe_by_id

app = Flask(__name__)

def load_data():
    # Reads list.json. If the file is missing or empty, treat it as "no data yet"
    try:
        with open("list.json", "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_data(data):
    # Saves data to list.json
    with open("list.json", "w") as f:
        json.dump(data, f, indent=4)

@app.route('/')
def home():

    return render_template('home.html')

@app.route('/list') # in this scope, there is only one list, no need for list id or list name, only contents
def list():
    list_data = load_data()
    # list updates 
    list_updates = request.args.get('list_updates', None)
    if list_updates:
        list_data['products'].append(list_updates)
    save_data(list_data)
    return render_template('list.html', list_data=list_data, list_updates=list_updates)

@app.route('/recipes') 
def recipes():
    # recipe search term comes from home page search form, passed as query parameter in URL
    search_term = request.args.get('search_term', '')
    recipes_data = get_recipes(term=search_term)
    return render_template('recipes.html', recipes_data=recipes_data, search_term=search_term)

@app.route('/recipe-details')
def recipe_details():
    # page is shown when user clicks on recipe card from recipes.html, recipe_id is passed as query parameter in URL
    recipe_data = get_recipe_by_id(recipe_id=request.args.get('recipe_id', ''))
    return render_template('recipe_details.html', recipe_data=recipe_data)