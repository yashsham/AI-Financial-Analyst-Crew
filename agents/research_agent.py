# agents/research_agent.py

from crewai import Agent, Task
# Import our new tool
from tools import get_stock_data_tool

class ResearchAgents:
    def make_research_agent(self, llm):
        return Agent(
            role='Expert Financial Research Analyst',
            goal='Use the provided tools to gather all necessary financial data for a given stock ticker.',
            backstory=(
                "You are a seasoned financial analyst, known for your ability to efficiently "
                "find and compile critical data for investment reports. You use specialized "
                "tools to access real-time financial data."
            ),
            verbose=True,
            allow_delegation=False,
            llm=llm,
            # Add the tool to the agent's toolbox
            tools=[get_stock_data_tool]
        )

    def make_research_task(self, agent, ticker):
        return Task(
            description=f'Fetch the last year of stock data for the ticker: {ticker}. Use the Stock Data Tool.',
            expected_output='A JSON string containing the historical stock data.',
            agent=agent,
            # Also tell the task which tools it is allowed to use
            tools=[get_stock_data_tool]
        )