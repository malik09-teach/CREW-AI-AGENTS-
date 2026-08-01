from crewai import Task
from tool import yt_tool
from agent import blog_researcher, blog_writer


research_task = Task(
    description=(
        "Search the provided YouTube channel for videos and discussions relevant to the topic: '{topic}'. "
        "Analyze the content and extract detailed information, technical explanations, and key conceptual highlights."
    ),
    expected_output=(
        "A comprehensive 3-paragraph research report summarizing the core concepts, practical applications, "
        "and key takeaways discussed in the channel videos regarding '{topic}'."
    ),
    tools=[yt_tool],
    agent=blog_researcher,
)

write_task = Task(
    description=(
        "Using the detailed research report gathered from the YouTube videos on '{topic}', "
        "write a comprehensive, professional, and engaging tech blog post."
    ),
    expected_output=(
        "A polished, professional markdown blog post on '{topic}' complete with an attention-grabbing title, "
        "well-structured headings, concise technical explanations, and an impactful conclusion."
    ),
    tools=[yt_tool],
    agent=blog_writer,
    async_execution=False,
    output_file='new-blog-post.md'
)