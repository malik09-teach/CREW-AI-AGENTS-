import os
from dotenv import load_dotenv
from crewai import Agent, LLM
from tool import yt_tool

load_dotenv()

# Configure environment variables
if os.getenv("GROQ_API_KEY"):
    os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')
if os.getenv("LANGCHAIN_API_KEY"):
    os.environ["LANGCHAIN_API_KEY"] = os.getenv('LANGCHAIN_API_KEY')
    os.environ['LANGCHAIN_TRACING_V2'] = "true"

# Instantiate Groq LLM cleanly using CrewAI's native LLM class
groq_llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.7
)

blog_researcher = Agent(
    role='YouTube Tech Blog Researcher',
    goal='Identify and synthesize key information, concepts, and transcripts from the provided YouTube channel for the topic: {topic}',
    verbose=True,
    memory=False,  # Set to False to avoid relying on default OpenAI memory embeddings
    backstory=(
        "You are an experienced tech content researcher specializing in AI, Data Science, "
        "Machine Learning, and Generative AI. You excel at extracting impactful insights, "
        "key takeaways, and technical accuracy from educational YouTube videos."
    ),
    tools=[yt_tool],
    llm=groq_llm,
    allow_delegation=True
)

blog_writer = Agent(
    role='Senior Tech Blog Writer',
    goal='Transform technical research into compelling, highly engaging blog posts on the topic: {topic}',
    verbose=True,
    memory=False,  # Set to False to avoid relying on default OpenAI memory embeddings
    backstory=(
        "You are a seasoned technology communicator and senior writer with a flair for simplifying "
        "complex tech topics. You craft engaging, accessible narratives that educate and captivate readers, "
        "translating deep technical video research into polished articles."
    ),
    tools=[yt_tool],
    llm=groq_llm,
    allow_delegation=False
)