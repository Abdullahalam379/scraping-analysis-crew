from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from scraping_analysis_crew.skills.search_tool import SearchTool
from scraping_analysis_crew.skills.scraper_tool import ScraperTool
from scraping_analysis_crew.skills.url_validator import URLValidatorTool
from scraping_analysis_crew.skills.markdown_cleaner import MarkdownCleanerTool
from scraping_analysis_crew.skills.report_exporter import ReportExporterTool

search_tool = SearchTool()
scraper_tool = ScraperTool()
url_validator_tool = URLValidatorTool()
markdown_cleaner_tool = MarkdownCleanerTool()
report_exporter_tool = ReportExporterTool()


#====================================================================
@CrewBase
class ScrapingAnalysisCrew():
    """ScrapingAnalysisCrew crew"""

    agents: List[BaseAgent]
    tasks: List[Task]
#=======================================================
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"
#========================================================
    @agent
    def planner(self) -> Agent :
        return Agent(
            config=self.agents_config["planner"]
        )
    
    @agent
    def searcher(self) -> Agent :
        return Agent(
            config=self.agents_config["searcher"],
            tools=[
        search_tool,
        url_validator_tool
    ]
        )
    
    @agent
    def scraper(self) -> Agent :
        return Agent(
            config=self.agents_config["scraper"],
            tools=[
        scraper_tool,
        url_validator_tool,
        markdown_cleaner_tool
    ]
        )
    
    @agent
    def analyst(self) -> Agent :
        return Agent(
            config=self.agents_config["analyst"]
        )
    
    @agent
    def reporter(self) -> Agent :
        return Agent(
            config=self.agents_config["reporter"],
            tools=[
        report_exporter_tool
    ]

        )
#========================================================

    @task
    def planning_task(self) -> Task:
        return Task(
            config=self.tasks_config["planning_task"]
        )
    
    @task
    def searching_task(self) -> Task:
        return Task(
            config=self.tasks_config["searching_task"],
            context=[self.planning_task()]
        )
    
    @task
    def scraping_task(self) -> Task:
        return Task(
            config=self.tasks_config["scraping_task"],
            context=[
    self.planning_task(),
    self.searching_task()
]

        )
    
    @task
    def analyzing_task(self) -> Task:
        return Task(
            config=self.tasks_config["analyzing_task"],
            context=[
    self.planning_task(),
    self.searching_task(),
    self.scraping_task()
]

        )
    
    @task
    def reporting_task(self) -> Task:
        return Task(
            config=self.tasks_config["reporting_task"],
            context=[
    self.planning_task(),
    self.searching_task(),
    self.scraping_task(),
    self.analyzing_task()
]
        )
    
#==========================================================

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential
        )
    