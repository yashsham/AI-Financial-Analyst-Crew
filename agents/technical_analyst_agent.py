# agents/technical_analyst_agent.py

from crewai import Agent, Task
from tools import calculate_sma_tool

class TechnicalAnalystAgents:
    def make_technical_analyst_agent(self, llm):
        return Agent(
            role='Expert Technical Analyst',
            goal='Analyze stock data to identify trends and patterns using financial indicators.',
            backstory=(
                "An expert in financial markets, you are skilled at using tools to perform "
                "technical analysis on stock data. You provide clear, actionable insights."
            ),
            verbose=True,
            allow_delegation=False,
            llm=llm,
            tools=[calculate_sma_tool]
        )

    def make_analysis_task(self, agent, context):
        return Task(
            description=(
                'Take the provided stock data and use the Simple Moving Average Tool to calculate the 50-day SMA. '
                'Analyze the result and provide a brief summary of the recent price trend based on the SMA.'
            ),
            expected_output='A JSON string of the recent data including the SMA, along with a short text summary of the trend.',
            agent=agent,
            # This 'context' is key for getting the data from the first agent
            context=context,
            tools=[calculate_sma_tool]
        )