# main.py
from fastapi import FastAPI   # Import FastAPI class

app = FastAPI()               # Create an app instance

# Define a GET endpoint at "/"
@app.get("/")
def home():
    return {"message": "Hello, FastAPI!"}
#hey so this is a  change to check  for github working or nto right now
#this is an experimentals only, do not try this  at home.
wefefewfw