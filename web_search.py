import os

from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.duckduckgo import DuckDuckGoTools


api_key = "your_groq_api_key"
os.environ.setdefault("GROQ_API_KEY", api_key)


def build_agent():
    return Agent(
        model=Groq(id="qwen/qwen3-32b"),
        tools=[DuckDuckGoTools()],
        markdown=True,
        add_datetime_to_context=True,
        instructions="Answer the question as accurately as possible. If you don't know the answer, say you don't know. If the question is not clear, ask for clarification.",
    )

query = "What is the capital of France ?"
groq_ai = build_agent()
groq_ai.print_response(query, stream=True)



