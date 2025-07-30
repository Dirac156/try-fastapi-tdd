"""
This is a simple FastAPI application that returns a "Hello, World!" message.
"""

from fastapi import FastAPI

app = FastAPI()


@app.get("/hello")
def hello():
    """_summary_

    Returns:
        _type_: _description_
    """
    return {"message": "Hello, World!"}
