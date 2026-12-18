web app that takes recipes and converts ingredients into grocery list, for this assignment, only one list and only one user
APIs: Kroger, TinyPlates

list.json:
file that stores list data (list of items/products added to the list)

adding ingredients:
- makes call to kroger API, returns .json of product details for first item
- need to take ingredient name from list of ingredients from recipe
path: ['results']['ingredients']['name'], iterate for each ingredient
- loop call for each ingredient
- take json file for each API call, convert data into correct format for list.json
fields and path:
name: given from ingredient call or ['data']['description'](most apt/related data found in example API call, even if same as description field)
description: ['data']['description']
image: ['data']['images']
price: not accessible without location data
quantity (defaults to 1, may add functionality later): no path, quantity is defined by user
- append each item to list.json

home page:
inputs: none
features:
- button to view list, routes to list view page
- search bar with search button, searches recipes using user input

list view page:
inputs: list updates from recipe results or recipe details
- loads list data from list.json
- button to return to home page
- list of products/items, each item entry formatted as follows: image, product name, description, product price, quantity
- appends and saves list with list updates
- reloads list with updates before displaying to user

recipe results page:
inputs: search query from home page
- grid of cards of recipe results
- small '+' button on each card which adds ingredients to list

recipe details page:
inputs: recipe id from recipe results
- button to add ingredients to list
- instructions and greater details about recipe like cook time and nutritional values 