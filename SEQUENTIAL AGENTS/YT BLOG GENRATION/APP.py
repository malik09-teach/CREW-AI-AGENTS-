from crewai import Crew, Process
from agent import blog_researcher, blog_writer
from task import research_task, write_task

# Forming the tech-focused crew with some enhanced configurations
crew = Crew(
    agents=[blog_researcher, blog_writer],
    tasks=[research_task, write_task],
    process=Process.sequential,  # Sequential execution of tasks
    memory=True,
    cache=True,
    max_rpm=100,
    share_crew=True
)

# Starting the task execution process
if __name__ == "__main__":
    result = crew.kickoff(inputs={'topic': 'AI vs ML vs DL vs Data Science'})
    print("## Here is your blog post creation result:")
    print(result)
ewai import Crew
from agent import blog_researcher,blog_writer
from task import research_task ,write_task


crew=Crew(

agents=[],
tasks=[],
process=Process.sequential,
verbose=True,

)