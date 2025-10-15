# app.py

import streamlit as st
from agents.research_agent import ResearchAgents
from agents.technical_analyst_agent import TechnicalAnalystAgents
from agents.report_writer_agent import ReportWriterAgents
from langchain_google_genai import ChatGoogleGenerativeAI
from crewai import Crew, Process
from dotenv import load_dotenv
import os

# --- Page Configuration ---
st.set_page_config(page_title="AI Financial Analyst", layout="wide")
st.title("📈 AI Financial Research Analyst")

# --- Initialize Session State for payment flow ---
if 'view' not in st.session_state:
    st.session_state.view = 'analysis'
    st.session_state.report_content = None
    st.session_state.ticker = ""

# --- Main App Logic ---

# View 1: The main analysis input screen
if st.session_state.view == 'analysis':
    st.header("Step 1: Run Analysis")
    ticker_input = st.text_input("Enter a stock ticker to analyze (e.g., TSLA, MSFT):")

    if st.button("Run Analysis Crew"):
        if ticker_input:
            st.session_state.ticker = ticker_input
            with st.spinner(f"Running full analysis for {ticker_input}..."):
                # --- Agent Crew Logic ---
                load_dotenv()
                from crewai import LLM

                llm = LLM(
               model="gemini/gemini-2.0-flash",
               temperature=0.7,
                   )
                
                research_agents = ResearchAgents()
                analyst_agents = TechnicalAnalystAgents()
                writer_agents = ReportWriterAgents()

                research_agent = research_agents.make_research_agent(llm)
                analyst_agent = analyst_agents.make_technical_analyst_agent(llm)
                writer_agent = writer_agents.make_report_writer_agent(llm)

                research_task = research_agents.make_research_task(research_agent, ticker_input)
                analysis_task = analyst_agents.make_analysis_task(agent=analyst_agent, context=[research_task])
                report_task = writer_agents.make_report_task(agent=writer_agent, context=[analysis_task])

                crew = Crew(
                    agents=[research_agent, analyst_agent, writer_agent],
                    tasks=[research_task, analysis_task, report_task],
                    process=Process.sequential
                )
                
                result = crew.kickoff()
                st.session_state.report_content = result.raw
                st.session_state.view = 'payment' # Move to the payment view
                st.rerun()
        else:
            st.warning("Please enter a stock ticker.")

# View 2: The payment screen
elif st.session_state.view == 'payment':
    st.header("Step 2: Your Report is Ready")
    st.info("Please complete the payment to download your detailed financial report.")
    
    # Placeholder for a Google Pay button image
    st.write("Click below to pay:")
    
    if st.button("Pay ₹5 Now"): # This button simulates the payment action
        st.session_state.view = 'download' # Move to the download view
        st.rerun()

# View 3: The download screen
elif st.session_state.view == 'download':
    st.header("Step 3: Download Your Report")
    st.success("Payment successful! Your report is now available for download.")
    st.balloons()

    st.download_button(
        label="⬇️ Download Report",
        data=st.session_state.report_content,
        file_name=f"{st.session_state.ticker}_financial_report.md",
        mime="text/markdown"
    )

    if st.button("Start New Analysis"):
        # Reset the state to go back to the beginning
        st.session_state.view = 'analysis'
        st.session_state.report_content = None
        st.session_state.ticker = ""
        st.rerun()