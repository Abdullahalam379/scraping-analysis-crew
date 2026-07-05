import re
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class MarkdownCleanerInput(BaseModel):
    """Input schema for Markdown Cleaner Tool."""

    markdown: str = Field(
        ...,
        description="The markdown content to clean."
    )


class MarkdownCleanerTool(BaseTool):
    """Tool to clean and normalize markdown content."""

    name: str = "Markdown Cleaner Tool"

    description: str = (
        "Cleans markdown by removing excessive blank lines, trailing "
        "whitespace, repeated separators, and formatting inconsistencies."
    )

    args_schema: Type[BaseModel] = MarkdownCleanerInput

    def _run(self, markdown: str) -> str:
        """
        Clean markdown content while preserving its meaning and structure.
        """

        # Normalize line endings
        markdown = markdown.replace("\r\n", "\n").replace("\r", "\n")

        # Remove trailing spaces
        markdown = "\n".join(line.rstrip() for line in markdown.split("\n"))

        # Replace multiple blank lines with two
        markdown = re.sub(r"\n{3,}", "\n\n", markdown)

        # Replace repeated horizontal rules
        markdown = re.sub(r"(-\s*){6,}", "\n---\n", markdown)

        # Remove extra spaces
        markdown = re.sub(r"[ \t]+", " ", markdown)

        return markdown.strip()