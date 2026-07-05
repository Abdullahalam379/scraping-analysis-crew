# AI Web Research & Scraping Crew

A multi-agent AI system built with **CrewAI** that automates the complete web research pipeline—from searching the web and scraping webpages to analyzing information and generating structured reports.

The project demonstrates how multiple AI agents can collaborate using specialized tools to perform complex research tasks.

---

## Features

- Multi-agent workflow using CrewAI
- Automated web search using Tavily
- Webpage scraping using Firecrawl
- URL validation before scraping
- Markdown cleaning and formatting
- AI-powered content analysis
- Automatic report generation in:
  - Markdown (.md)
  - JSON (.json)
- Sequential agent execution with shared task context

---

---

## Agents

### Planner

- Understands the research topic
- Creates a research strategy
- Defines what information should be collected

---

### Searcher

Responsible for finding relevant webpages.

**Tools**

- Tavily Search Tool
- URL Validator Tool

---

### Scraper

Extracts webpage content.

**Tools**

- Firecrawl Scraper
- URL Validator Tool
- Markdown Cleaner Tool

---

### Analyst

Analyzes scraped information.

Responsibilities include:

- Identifying important findings
- Summarizing information
- Organizing insights

---

### Reporter

Creates the final report.

**Tool**

- Report Exporter Tool

Outputs:

- Markdown Report
- JSON Report

---

## Custom Tools

### Tavily Search Tool

Searches the web for relevant sources based on the research topic.

---

### Firecrawl Scraper Tool

Scrapes webpages and returns clean Markdown content.

---

### URL Validator Tool

Removes invalid or malformed URLs before scraping.

---

### Markdown Cleaner Tool

Cleans scraped Markdown by removing unnecessary formatting and whitespace.

---

### Report Exporter Tool

Exports the final research report as:

- Markdown
- JSON

---

## Project Structure

```text
scraping_analysis_crew/
│
├── knowledge/
│
├── src/
│   └── scraping_analysis_crew/
│       ├── config/
│       │   ├── agents.yaml
│       │   └── tasks.yaml
│       │
│       ├── crew.py
│       ├── main.py
│       └── tools/
│
├── skills/
│   ├── search_tool.py
│   ├── scraper_tool.py
│   ├── url_validator.py
│   ├── markdown_cleaner.py
│   └── report_exporter.py
│
├── test-skills/
│
├── pyproject.toml
├── uv.lock
├── README.md
└── .env.example
```

---

## Tech Stack

- Python 3.13
- CrewAI
- OpenAI GPT-4.1 Mini
- Tavily API
- Firecrawl API
- Pydantic
- UV Package Manager

---

## Installation

Clone the repository

```bash
git clone https://github.com/Abdullahalam379/scraping-analysis-crew.git
```

Move into the project

```bash
cd scraping-analysis-crew
```

Install dependencies

```bash
uv sync
```

---

## Environment Variables

Create a `.env` file.

```env
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key
FIRECRAWL_API_KEY=your_firecrawl_api_key

MODEL=gpt-4.1-mini-2025-04-14
```

---

## Running the Project

Start the crew

```bash
crewai run
```

The project will:

1. Plan the research
2. Search the web
3. Validate URLs
4. Scrape webpages
5. Analyze information
6. Generate reports

---

## Output

Reports are exported as:

```
reports/
├── research_report.md
└── research_report.json
```

---

## Example Workflow

```
Research Topic
      │
      ▼
Planner
      │
      ▼
Searcher
      │
      ▼
URL Validation
      │
      ▼
Scraper
      │
      ▼
Markdown Cleaner
      │
      ▼
Analyst
      │
      ▼
Reporter
      │
      ▼
Markdown + JSON Report
```

---

## Future Improvements

- RAG-based knowledge integration
- Human-in-the-loop approval
- Parallel agent execution
- PDF report generation
- Citation support
- Automatic source ranking
- Multi-model support
- Better tool-selection prompts for agents

---

## Learning Outcomes

This project demonstrates practical experience with:

- CrewAI
- Multi-agent systems
- AI tool integration
- Prompt engineering
- Web scraping
- API integration
- Workflow orchestration
- Report generation
- Python project structuring
- UV package management

---

## License

This project is intended for educational and portfolio purposes.