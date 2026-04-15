import os
from agno.models.groq import Groq
from agno.agent import Agent
from agno.tools.youtube import YouTubeTools

api_key = "your_groq_api_key"
os.environ.setdefault("GROQ_API_KEY", api_key)

def yt_agent(instructions):
    
    youtube_agent = Agent(
    name="YouTube Agent",
    model=Groq(id="qwen/qwen3-32b"),
    tools=[YouTubeTools()],  
    add_datetime_to_context=True,
    markdown=True,
    instructions = instructions  
    )

    return youtube_agent




