import os
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from tavily import TavilyClient


class SearchToolInput(BaseModel):
    """Input schema for the Tavily Search Tool."""

    query: str = Field(
        ...,
        description="The search query to find relevant web sources."
    )


class SearchTool(BaseTool):
    """Tool for searching the web using Tavily."""

    name: str = "Tavily Web Search Tool"

    description: str = (
        "Search the web for relevant, authoritative, and up-to-date "
        "information using the Tavily Search API."
    )

    args_schema: Type[BaseModel] = SearchToolInput

    def _run(self, query: str) -> str:
        """
        Search the web using Tavily and return formatted Markdown results.
        """

        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            raise ValueError(
                "TAVILY_API_KEY not found. Please add it to your .env file."
            )

        try:
            client = TavilyClient(api_key=api_key)

            response = client.search(
                query=query,
                search_depth="advanced",
                max_results=5,
                include_answer=True,
                include_raw_content=False
            )

            markdown = f"# Search Results for: {query}\n\n"

            if response.get("answer"):
                markdown += f"## AI Summary\n{response['answer']}\n\n"

            markdown += "## Sources\n\n"

            results = response.get("results", [])

            if not results:
                return "No relevant search results were found."

            for index, result in enumerate(results, start=1):
                markdown += (
                    f"### {index}. {result.get('title', 'Untitled')}\n"
                    f"**URL:** {result.get('url', 'N/A')}\n\n"
                    f"**Content Preview:**\n"
                    f"{result.get('content', 'No preview available.')}\n\n"
                    "---\n\n"
                )

            return markdown

        except Exception as e:
            return f"An error occurred while searching Tavily: {str(e)}"