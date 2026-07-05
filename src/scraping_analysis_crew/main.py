import warnings

from scraping_analysis_crew.crew import ScrapingAnalysisCrew

warnings.filterwarnings(
    "ignore",
    category=SyntaxWarning,
)

def run():
    """
    Run the Scraping Analysis Crew.
    """

    inputs = {
        "research_topic": "Impact of AI Agents on Software Engineering Jobs in 2025"
    }

    try:
        ScrapingAnalysisCrew().crew().kickoff(inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


if __name__ == "__main__":
    run()
