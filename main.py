from fastapi import FastAPI
from app.agents.react_agent import ReActAgent

app = FastAPI()
agent = ReActAgent()

@app.get("/react")
def react(task:str):
    return {"trace": agent.run(task)}
