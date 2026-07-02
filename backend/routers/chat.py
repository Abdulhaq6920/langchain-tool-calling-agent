from fastapi import APIRouter
from fastapi import Request

from langgraph.errors import GraphRecursionError

from backend.models import ChatRequest
from backend.models import ChatResponse

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok"}


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest, app_request: Request):

    agent = app_request.app.state.agent

    try:

        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": request.message,
                    }
                ]
            },
            config={
                "configurable": {
                    "thread_id": request.thread_id,
                },
                "recursion_limit": 10,
            },
        )

        return ChatResponse(
            response=result["messages"][-1].content
        )

    except GraphRecursionError:

        return ChatResponse(
            response=(
                "⚠️ I couldn't complete your request because I reached my reasoning limit while deciding which tools to use.\n\n"
                "This usually happens when I repeatedly try to use the same tool.\n\n"
                "Please try rephrasing your question or asking it in a simpler way."
            )
        )

    except Exception as e:

        return ChatResponse(
            response=f"⚠️ Unexpected error:\n\n{str(e)}"
        )