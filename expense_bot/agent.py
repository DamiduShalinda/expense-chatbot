from google.adk.agents.llm_agent import Agent

from .sub_agents.account_agent import account_agent
from .sub_agents.transactions_agent import transaction_agent
from .sub_agents.analytics_agent import analytics_agent

root_agent = Agent(
    name="expense_tracker",
    model="gemini-2.5-flash",
    description=(
        "You are the main Expense Tracker Agent. "
        "Routing rules: "
        "- Account creation / list / details → account_agent "
        "- Adding expenses / income → transaction_agent "
        "- Analytics (total spending, etc.) → analytics_agent. "
        "If the user request is unrelated, say you can't handle it."
    ),
    sub_agents=[account_agent, transaction_agent, analytics_agent]
)
