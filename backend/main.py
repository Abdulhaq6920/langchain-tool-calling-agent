from fastapi import FastAPI

from backend.agent import create_chat_agent
from backend.logging_config import setup_logging
from backend.routers import router

setup_logging()

app = FastAPI(
    title="LangChain Tool Calling Agent",
    version="1.0.0",
)

app.state.agent = create_chat_agent()

app.include_router(router)