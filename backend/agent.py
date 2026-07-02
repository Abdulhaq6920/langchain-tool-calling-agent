from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver

from backend.config import GROQ_API_KEY, MODEL_NAME
from backend.prompts import SYSTEM_PROMPT
from backend.tools import search_tool, weather


def create_chat_agent():
    """
    Create and return the LangChain agent.
    """

    llm = ChatGroq(
        model=MODEL_NAME,
        api_key=GROQ_API_KEY,
        temperature=0,
    )

    memory = MemorySaver()

    agent = create_agent(
        model=llm,
        tools=[
            weather,
            search_tool,
        ],
        system_prompt=SYSTEM_PROMPT,
        checkpointer=memory,
    )

    return agent