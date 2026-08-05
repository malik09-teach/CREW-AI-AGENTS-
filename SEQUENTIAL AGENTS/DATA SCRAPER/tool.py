import os
from dotenv import load_dotenv
from crewai_tools import ScrapeWebsiteTool

load_dotenv()

# Initialize the website scraping tool.
# Left without a fixed URL so agents can dynamically scrape any provided target URL ({url}).
scrape_tool = ScrapeWebsiteTool()
