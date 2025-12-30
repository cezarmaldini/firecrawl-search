from firecrawl import Firecrawl
from schemas.schemas import ResultsSearch, ResultsSearchList


class FirecrawlSearch:
    def __init__(self, api_key: str):
        self.client = Firecrawl(api_key=api_key)

    def run_search(self, query: str, limit: int) -> ResultsSearchList:
        if not self.client:
            return {
                "error": "Web search unavailable - API not configured."
            }

        try:
            response = self.client.search(
                query=query,
                limit=limit
            )

            results = [
                ResultsSearch(
                    url=item.url,
                    title=item.title,
                    description=item.description
                )
                for item in response.web or []
            ]

            return ResultsSearchList(results=results)

        except Exception as e:
            return {
                "error": f"Web search unavailable due to technical issues: {str(e)}"
            }