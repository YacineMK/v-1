from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.scrapegraph import ScrapeGraphTools

# Search for design inspiration online
search_tools = DuckDuckGoTools(
    enable_search=True,
    enable_news=True,
)

# Scrape design sites for images, layouts, etc.
scrape_tools = ScrapeGraphTools(
    enable_smartscraper=True,
    enable_searchscraper=True,
)