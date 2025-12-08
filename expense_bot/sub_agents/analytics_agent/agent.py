from google.adk.agents.llm_agent import Agent

from ...tools.analytics_tools import total_expenses

analytics_agent = Agent(
    name="analytics_agent",
    model="gemini-2.5-flash-lite",
    instruction=(
        "You ONLY provide analytics insights: total expenses, total income, etc."
    ),
    description="Provides analytical insights over stored data.",
    tools=[total_expenses],
)
