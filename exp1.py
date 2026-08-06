# main.py
from fastapi import FastAPI   # Import FastAPI class

app = FastAPI()               # Create an app instance

# Define a GET endpoint at "/"
@app.get("/")
def home():
    return {"message": "Hello, FastAPI!"}
