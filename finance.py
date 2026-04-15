import os
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools

# Securely setting the API Key
api_key = "your_groq_api_key"
os.environ["GROQ_API_KEY"] = api_key

def build_agent():
    return Agent(
        model=Groq(id="qwen/qwen3-32b"),
        tools=[
            YFinanceTools()            
        ],
        markdown=True,
        add_datetime_to_context=True,
        description="You are a comprehensive investment analyst researching stock data, financials, and news.",
        instructions=[
            "Format your response using markdown.",
            "Use tables to display financial data and ratios for better readability."
        ],
    )

query = 'What is the current price of NIFTY50 index ?'

groq_ai = build_agent()
groq_ai.print_response(query, stream=True)