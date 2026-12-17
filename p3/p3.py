# new scope: focus on designing main user flow for one user and one list, ignore login and registration for now
# program and understand the interaction between the two APIs and how data is passed between them. 
# templates: home.html, list.html, recipes.html, recipe_details.html
# focus on user searching for recipes, adding them to their list, and saving list data.

from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/list')
def list():
    return render_template('list.html')

@app.route('/recipes')
def recipes():
    return render_template('recipes.html')

@app.route('/recipe-details')
def recipe_details():
    return render_template('recipe_details.html')