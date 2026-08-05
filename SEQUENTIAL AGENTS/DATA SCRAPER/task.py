from crewai import Task
from tool import scrape_tool
from agent import web_scraper_agent, data_structuring_agent


scrape_task = Task(
    description=(
        "Scrape the target website at '{url}' using the scraping tool to find and extract information "
        "relevant to the following extraction goal: '{extraction_goal}'. "
        "Gather all salient facts, details, technical specs, statistics, and main discussion points."
    ),
    expected_output=(
        "A comprehensive raw research summary containing clean, accurate extracted excerpts and structured data points "
        "scraped from '{url}' that address '{extraction_goal}'."
    ),
    tools=[scrape_tool],
    agent=web_scraper_agent,
)

structure_task = Task(
    description=(
        "Review the raw extracted web data collected from '{url}' regarding '{extraction_goal}'. "
        "Clean, synthesize, and format the extracted data into a high-quality, professional structured report. "
        "Use clear markdown tables, categorized bullet points, and an executive summary to present the findings cleanly."
    ),
    expected_output=(
        "A beautifully structured data report in Markdown format containing an Executive Summary, "
        "Formatted Data Tables / Structured Lists, Key Findings, and Actionable Insights extracted from '{url}'."
    ),
    agent=data_structuring_agent,
    async_execution=False,
    output_file='scraped_data_report.md'
)
