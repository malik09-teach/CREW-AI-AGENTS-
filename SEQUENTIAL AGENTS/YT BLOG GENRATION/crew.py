from crewai import Crew, Process
from agent import blog_researcher, blog_writer
from task import research_task, write_task

# Forming the tech-focused crew with enhanced configuration
crew = Crew(
    agents=[blog_researcher, blog_writer],
    tasks=[research_task, write_task],
    process=Process.sequential,  # Sequential task execution
    memory=False,  # Set to False to avoid OpenAI embedding dependency for crew memories
    cache=True,
    max_rpm=100,
    share_crew=False
)

# Starting the task execution process
if __name__ == "__main__":
    print("🚀 Kicking off the CrewAI YouTube Blog Generation...")
    result = crew.kickoff(inputs={'topic': 'what is gen ai and how it works?'})
    print("\n## Here is your blog post creation result:\n")
    print(result)