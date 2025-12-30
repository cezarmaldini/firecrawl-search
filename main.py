from langchain.agents import create_agent
from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage
from tools.tools import web_search
from configs.settings import llm_config
from prompts.prompt import SYSTEM_PROMPT

llm = ChatOpenAI(
    api_key=llm_config.api_key,
    model='gpt-4o',
    temperature=0.5
)

agent = create_agent(
    model=llm,
    tools=[web_search],
    system_prompt=SYSTEM_PROMPT
)   

query = input('Faça sua pergunta:')

result = agent.invoke(
    {"messages": [{"role": "user", "content": query}]}
)

messages = result.get("messages", [])

for msg in reversed(messages):
    if isinstance(msg, AIMessage) and msg.content:
        print(msg.content)