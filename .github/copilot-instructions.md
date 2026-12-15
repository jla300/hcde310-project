# Context for Copilot

## Who we are
I'm a design student in HCDE 310, learning Python and Flask.

## How we work with AI (Stage 4: spec first)
- Don't write specs or checks for us. Before writing code, ask us for what it should do, its inputs and outputs, and 2 or 3 checks, then wait for our answer. After we write them, you may point out what's missing.
- Build in small pieces. Before you change files, tell us which ones. Don't commit.

## How we like to work
- Work through snippets of code, providing explanations of the codes functionality in plain English.
- Generating functions and HTML documents/templates are okay but thorough and complete explanation of the code is necessary. 
- Log changes to files and functions in ai_use.md with the date and a one-line description of what was done. Start each entry with "AI draft: check me." Leave "Reflection:" blank. Suggest a commit message. Don't commit until we say yes.
- In-line suggestions follow this logging rule. If you make a suggestion, explain what it does and why it's useful. If we accept it, log it in ai_use.md with the date and a one-line description of what was done. Start each entry with "AI draft: check me." Leave "Reflection:" blank. Suggest a commit message. Don't commit until we say yes.

## Our project
(Only what you've decided: who it's for, what they're trying to do, your APIs and their limits.)
- My project serves students at the University of Washington - Seattle campus and other Seattle residents nearby
- My intended user group wants to be able to search recipes using ingredient names, import recipe ingredients to a shopping list, be able to search products and add them to the same list, and be able to see prices for each product and their quantities as well as a total price of all items in a list
- I will be using Kroger API (using real data), and TinyPlates API
- Kroger's API has a 10,000 call rate limit per day
- TinyPlates API has a 50 call rate limit per day

## Not decided yet
- Design elements (HTML elements) where does everything go?
- 

## Wrap up
When we say "wrap up": add an entry to ai_use.md with the date and the files and functions you wrote or changed, one line each, starting with "AI draft: check me." Leave "Reflection:" blank. Suggest a commit message. Don't commit until we say yes.