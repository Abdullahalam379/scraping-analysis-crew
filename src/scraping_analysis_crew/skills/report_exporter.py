import json
from pathlib import Path
from typing import Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class ReportExporterInput(BaseModel):
    """Input schema for Report Exporter Tool."""

    report: str = Field(
        ...,
        description="The final report content to save."
    )

    filename: str = Field(
        ...,
        description="The filename (without extension) for the exported report."
    )


class ReportExporterTool(BaseTool):
    """Tool to export reports in Markdown and JSON formats."""

    name: str = "Report Exporter Tool"

    description: str = (
        "Exports the final research report to Markdown and JSON files."
    )

    args_schema: Type[BaseModel] = ReportExporterInput

    def _run(self, report: str, filename: str) -> str:
        """
        Save the report as Markdown and JSON.
        """

        reports_dir = Path("reports")
        reports_dir.mkdir(parents=True, exist_ok=True)

        markdown_path = reports_dir / f"{filename}.md"
        json_path = reports_dir / f"{filename}.json"

        # Save Markdown
        markdown_path.write_text(report, encoding="utf-8")

        # Save JSON
        report_json = {
            "title": filename,
            "content": report
        }

        json_path.write_text(
            json.dumps(report_json, indent=4),
            encoding="utf-8"
        )

        return (
            f"Report exported successfully.\n"
            f"Markdown: {markdown_path}\n"
            f"JSON: {json_path}"
        )