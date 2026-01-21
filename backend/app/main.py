from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.langgraph_agent.agent import run_agent

app = FastAPI()

# ✅ ENABLE CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all for assignment
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
def chat(user_input: str):
    result = run_agent(user_input)
    return {"response": result}
