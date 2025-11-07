import os

from crewai.tools import tool
from firecrawl import FirecrawlApp, ScrapeOptions
import requests
import re

@tool
def web_search_tool(query: str):
    """웹 검색을 수행하는 도구입니다.  
    주어진 쿼리를 바탕으로 관련 정보를 검색해 결과를 반환합니다."""
    
    url = "https://api.firecrawl.dev/v2/search"
    payload={
    "query": query,
    "limit": 5 ,
    "scrapeOptions": {
        "formats": ["markdown"],
    },
    }

    headers = {
    "Authorization":  f"Bearer {os.getenv('FIRECRAWL_API_KEY')}",
    "Content-Type": "application/json"
    }


    response = requests.post(url, json=payload, headers=headers)
    response = response.json()

    cleaned_chunks = []

    for result in response.get("data", {}).get("web", []):
        title=result.get("title", "No title"),
        url = result.get("url", "No url"),
        markdown = result.get("markdown", ""),

    # 마크다운 텍스트 정리
        cleaned = re.sub(r'\\+|\n+', '', markdown).strip()
        cleaned = re.sub(r"\[[^\]]+\]\([^\)]+\)|https?://[^\s]+", "", cleaned)

        cleaned_result = {
        "title": title,
        "url": url,
        "markdown": cleaned,
     }

        cleaned_chunks.append(cleaned_result)

    return cleaned_chunks
    

    