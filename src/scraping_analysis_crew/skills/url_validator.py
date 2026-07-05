from typing import Type
from urllib.parse import urlparse

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class URLValidatorInput(BaseModel):
    """Input schema for URL Validator Tool."""

    urls: list[str] = Field(
        ...,
        description="A list of URLs to validate and clean."
    )


class URLValidatorTool(BaseTool):
    """Tool to validate, normalize, and deduplicate URLs."""

    name: str = "URL Validator Tool"

    description: str = (
        "Validates URLs, removes duplicates, normalizes them, "
        "and returns only valid HTTP/HTTPS URLs."
    )

    args_schema: Type[BaseModel] = URLValidatorInput

    def _run(self, urls: list[str]) -> str:
        """
        Validate and clean a list of URLs.
        """

        valid_urls = []
        seen = set()

        for url in urls:
            url = url.strip().rstrip("/")

            parsed = urlparse(url)

            if parsed.scheme not in ("http", "https"):
                continue

            if not parsed.netloc:
                continue

            if url in seen:
                continue

            seen.add(url)
            valid_urls.append(url)

        if not valid_urls:
            return "No valid URLs found."

        markdown = "# Validated URLs\n\n"

        for index, url in enumerate(valid_urls, start=1):
            markdown += f"{index}. {url}\n"

        return markdown