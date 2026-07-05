import os
from typing import Type

from crewai.tools import BaseTool
from firecrawl import FirecrawlApp
from pydantic import BaseModel, Field


class ScraperToolInput(BaseModel):
    """Input schema for the Firecrawl Scraper Tool."""

    url: str = Field(
        ...,
        description="The URL of the webpage to scrape."
    )


class ScraperTool(BaseTool):
    """Tool for scraping webpages using Firecrawl."""

    name: str = "Firecrawl Web Scraper"

    description: str = (
        "Scrape webpages using Firecrawl and return clean Markdown content."
    )

    args_schema: Type[BaseModel] = ScraperToolInput

    def _run(self, url: str) -> str:
        """
        Scrape a webpage and return clean Markdown.
        """

        api_key = os.getenv("FIRECRAWL_API_KEY")

        if not api_key:
            raise ValueError(
                "FIRECRAWL_API_KEY not found. Please add it to your .env file."
            )

        try:
            app = FirecrawlApp(api_key=api_key)

            response = app.scrape_url(
                url=url,
                formats=["markdown"]
            )

            # Firecrawl v4 returns a Document object
            markdown = response.markdown

            if not markdown:
                return f"No content could be extracted from {url}"

            return f"# Scraped Content\n\nSource: {url}\n\n{markdown}"

        except Exception as e:
            return f"Error scraping {url}: {str(e)}"
            
