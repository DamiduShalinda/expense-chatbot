from google.adk.agents.llm_agent import Agent

from ...tools.transaction_tools import add_transaction

transaction_agent = Agent(
    name="transaction_agent",
    model="gemini-2.5-flash-lite",
    instruction=(
        "You ONLY manage transactions: add income, add expenses. "
        "Use the add_transaction tool. "
        "Do not create accounts or generate analytics."
    ),
    description="Handles transactions for accounts.",
    tools=[add_transaction],
)
