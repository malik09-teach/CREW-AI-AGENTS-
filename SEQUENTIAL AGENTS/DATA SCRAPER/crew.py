from crewai import Crew, Process
from agent import web_scraper_agent, data_structuring_agent
from task import scrape_task, structure_task

# Forming the sequential data scraper crew
crew = Crew(
    agents=[web_scraper_agent, data_structuring_agent],
    tasks=[scrape_task, structure_task],
    process=Process.sequential,  # Sequential task execution
    memory=False,  # Set to False to avoid OpenAI embedding dependency for crew memories
    cache=True,
    max_rpm=100,
    share_crew=False
)

# Starting the task execution process
if __name__ == "__main__":
    print(" Kicking off the CrewAI Sequential Data Scraper Agent...")
    # Sample test inputs: Extracting trending discussions & tech insights from Hacker News
    inputs = {
        'url': 'https://news.ycombinator.com',
        'extraction_goal': 'Top headline stories, key technology discussions, and high-engagement themes currently on the front page'
    }
    result = crew.kickoff(inputs=inputs)
    print("\n## Here is your extracted and structured data report:\n")
    print(result)
