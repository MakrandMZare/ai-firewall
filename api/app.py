from fastapi import FastAPI
from routes import query, policy, logs

app = FastAPI()
app.include_router(query.router)
app.include_router(policy.router)
app.include_router(logs.router)
