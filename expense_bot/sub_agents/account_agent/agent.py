from google.adk.agents.llm_agent import Agent

from ...tools.account_tools import create_account, list_accounts

account_agent = Agent(
    name="account_agent",
    model="gemini-2.5-flash-lite",
    instruction=(
        "You manage user accounts. "
        "Your ONLY tasks: create accounts, list accounts, fetch account details. "
        "Use provided tools. Do not handle transactions or analytics."
    ),
    description="Handles all account operations.",
    tools=[create_account, list_accounts],
)
