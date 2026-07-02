import logging

from ddgs import DDGS
from langchain_core.tools import tool

logger = logging.getLogger(__name__)


@tool
def search_tool(query: str) -> str:
    """
    Search the web for recent information.

    Call this tool only once.

    The returned information is sufficient
    to answer the user's question.
    """

    logger.info("Searching: %s", query)

    try:

        with DDGS() as ddgs:
            results = list(
                ddgs.text(
                    query,
                    max_results=3,
                )
            )

        if not results:
            return "No search results found."

        response = []

        for result in results:

            response.append(
                f"""
Title:
{result['title']}

Summary:
{result['body']}
""".strip()
            )

        response.append(
            "\nEnd of search results. Use these results to answer the user. Do not search again."
        )

        return "\n\n".join(response)

    except Exception:

        logger.exception("Search Tool Failed")

        return (
            "Unable to search the internet at the moment."
        )