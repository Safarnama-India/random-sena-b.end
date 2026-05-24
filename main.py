


from fastapi import FastAPI
from graph import graph
from dijkstra import shortest_path

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Backend is running 🚀"}

@app.get("/route")
def get_route(start: str, end: str):
    if start not in graph or end not in graph:
        return {"error": "Invalid location"}

    result = shortest_path(graph, start, end)
    return result