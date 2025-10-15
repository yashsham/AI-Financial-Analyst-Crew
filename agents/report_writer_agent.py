# agents/report_writer_agent.py

from crewai import Agent, Task

class ReportWriterAgents:
    def make_report_writer_agent(self, llm):
        return Agent(
            role='Expert Financial Report Writer',
            goal='Create a clear, concise, and insightful financial report in Markdown format based on the provided data and analysis.',
            backstory=(
                "A specialist in financial communications, you are known for your ability to "
                "distill complex financial information into a professional report that is "
                "easy for any stakeholder to understand."
            ),
            verbose=True,
            allow_delegation=False,
            llm=llm
        )

    def make_report_task(self, agent, context):
        return Task(
            description=(
                'Combine the raw stock data and the technical analysis into a single, well-structured Markdown report. '
                'The report should include:\n'
                '1. A title for the stock analysis.\n'
                '2. A brief summary of the technical analysis findings.\n'
                '3. A conclusion about the recent price trend.'
            ),
            expected_output='A complete financial report in Markdown format.',
            agent=agent,
            context=context
        )