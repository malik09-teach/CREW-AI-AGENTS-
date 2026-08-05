from crewai import Task
from tool import scrape_tool
from agent import web_scraper_agent, data_structuring_agent


scrape_task = Task(
    description=(
        "Scrape the target website at '{url}' using the scraping tool to capture all valuable content, "
        "articles, statistics, technical details, and key discussion points present on the webpage."
    ),
    expected_output=(
        "A comprehensive raw text summary containing clean, accurate extracted content, sections, and structured data points "
        "scraped directly from '{url}'."
    ),
    tools=[scrape_tool],
    agent=web_scraper_agent,
    output_file='raw_scraped_data.txt'
)

structure_task = Task(
    description=(
        "Review the raw extracted web data collected from '{url}'. Clean, synthesize, and format all extracted information "
        "into a high-quality, professional structured report. Organize the content logically using markdown tables, categorized bullet points, "
        "and key takeaways so that all valuable scraped information from the site is neatly summarized and easily digestible."
    ),
    expected_output=(
        "A beautifully structured web scraping report in Markdown format containing an Overview, "
        "Formatted Data Tables / Categorized Lists, Key Highlights, and Detailed Summaries extracted from '{url}'."
    ),
    agent=data_structuring_agent,
    async_execution=False,
    output_file='scraped_data_report.md'
)
