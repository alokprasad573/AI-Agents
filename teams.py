
import os
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools
from agno.team import Team

api_key = "your_groq_api_key"
os.environ["GROQ_API_KEY"] = api_key


eng_agent = Agent(name="English Agent", role="You answer questions in English")
chi_agent = Agent(name="Chinese Agent", role="You answer questions in Chinese")
hind_agent = Agent(name="Hindi Agent", role="You answer questions in Hindi")

team_leader = Team(
    name = "Translator",
    members = [eng_agent, chi_agent, hind_agent],
    markdown=True,
    model=Groq(id="qwen/qwen3-32b"),
    show_members_responses=True
)

query = "I want to know about the current stock price of NIFTY50 index , Sensex index and Banknifty index ?"
team_leader.print_response(query)