import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()

class FirecrawlConfig(BaseSettings):
    api_key: str = os.getenv('FIRECRAWL_API_KEY')
    
class LLMConfig(BaseSettings):
    api_key: str = os.getenv('OPENAI_API_KEY')
    
firecrawl_config = FirecrawlConfig()
llm_config = LLMConfig()