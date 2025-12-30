from langchain.tools import tool
from services.firecrawl import FirecrawlSearch
from configs.settings import firecrawl_config

@tool('web_search', description='Realiza uma busca na web e retorna uma lista de URLs com título e descrição.')
def web_search(query: str, limit: int = 3):
    """
    Executa uma busca na web usando Firecrawl.

    Args:
        query: Texto da busca
        limit: Número máximo de resultados

    Returns:
        Dicionário com a lista de resultados encontrados
    """
    FIRECRAWL_API_KEY = firecrawl_config.api_key
    firecrawl = FirecrawlSearch(api_key=FIRECRAWL_API_KEY)
    results = firecrawl.run_search(query=query, limit=limit) 
    return results.model_dump()