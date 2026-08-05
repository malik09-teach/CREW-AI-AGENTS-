import os
from dotenv import load_dotenv
from crewai import Agent, LLM
from tool import scrape_tool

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
    temperature=0.5
)

web_scraper_agent = Agent(
    role='Senior Web Data Scraper & Extractor',
    goal='Accurately scrape and extract key information, content, and data points from the provided website URL ({url}) matching the criteria: {extraction_goal}',
    verbose=True,
    memory=False,  # Set to False to avoid relying on default OpenAI memory embeddings
    backstory=(
        "You are an expert web data extractor and scraper with extensive experience navigating web page structures, "
        "identifying crucial information, extracting text and tables, and filtering out noise or irrelevant boilerplate content."
    ),
    tools=[scrape_tool],
    llm=groq_llm,
    allow_delegation=False
)

data_structuring_agent = Agent(
    role='Lead Data Analyst & Content Structurer',
    goal='Analyze, clean, verify, and organize raw scraped web data into a comprehensive, professional structured report based on: {extraction_goal}',
    verbose=True,
    memory=False,  # Set to False to avoid relying on default OpenAI memory embeddings
    backstory=(
        "You are a detail-oriented data architect and analyst who takes raw, unstructured web scraping outputs, "
        "cleanses the data, ensures accuracy and consistency, and transforms it into valuable, neat markdown tables, "
        "bulleted datasets, and executive insights."
    ),
    tools=[],  # Operates directly on the scraped context from the previous agent
    llm=groq_llm,
    allow_delegation=False
)
