Will be using GitHub's VSCode Copilot assistant (student subscription) to help program/code and Claude for explanations of concepts and also programming assistance. In-line suggestions will be used but all AI use will be done with a spec or directions written by me first and all AI use will be logged here.


API calls pulled from p0 files, assisted by Claude to use OAuth for Kroger API.
Link:
https://claude.ai/share/2a7e8d3f-1cf3-41ea-89fa-a7452db2ee31

Used in-line text suggestions to flush out and describe the purpose and components of each function in list.py

Heavily relied on AI assistance when designing HTML templates

Asked Copilot to explain how to pass a user input from HTML back into a python file
https://claude.ai/share/89e1b5d9-25bd-4e91-83cf-8003e569f4ad

In-line text suggestions used to process user credentials, and save to file
Also used to generate list ID and save that to file under user account as well

Created additional functions for product details and recipe details pages, works with one specific product/recipe rather than providing a list of results to display

Generated code for a function that manages adding ingredients from a recipe to the list, made changes to login code, and updated copilot instructions to hopefully log each action done by AI

AI-written add_item() function, using find_price() with item name as an input, takes item name and item price, sets quantity and adds to list, saves list contents

AI-written set_quantity(), remove_item(), and clear() functions

AI-written find_price(), product_search(), and recipe_search() functions

AI used to fix errors referencing lists.json file, was not loaded/read before trying to save to file

Encountered Internal server error when trying to test app, asked Claude for help
https://claude.ai/share/634144ae-8163-48b7-9724-f69023f2a179

