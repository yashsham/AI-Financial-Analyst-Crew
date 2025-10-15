# AI Financial Research Analyst 📈

This project is an autonomous multi-agent AI system designed to automate financial market research. A user can provide a stock ticker, and a "crew" of AI agents will collaborate to fetch data, perform technical analysis, and generate a comprehensive investment report.

The application features a user-friendly web interface built with Streamlit and includes a simulated payment gateway before the final report can be downloaded.

## The Agent Crew 🤖

The system is composed of three specialized agents:

1.  **🔎 ResearchAgent:** Fetches historical stock price data for a given ticker.
2.  **💹 TechnicalAnalystAgent:** Takes the raw data and performs calculations, such as the 50-day Simple Moving Average (SMA), to identify trends.
3.  **✍️ ReportWriterAgent:** Synthesizes the data and analysis into a well-structured, human-readable report in Markdown format.

## Tech Stack 🛠️

* **Agent Framework:** CrewAI
* **LLM:** Google Gemini Pro
* **Data & Analysis:** Pandas, yfinance
* **UI & Web:** Streamlit
* **Core Language:** Python

## Setup & Installation ⚙️

**1. Clone the repository:**
```bash
git clone [https://github.com/YOUR_USERNAME/AI-Financial-Analyst-Crew.git](https://github.com/YOUR_USERNAME/AI-Financial-Analyst-Crew.git)
cd AI-Financial-Analyst-Crew
```

**2. Create and activate a virtual environment:**
```bash
# For Windows
python -m venv venv
.\venv\Scripts\activate

# For macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
```

**4. Set up your API Key:**
Create a file named `.env` in the root of the project directory and add your Google API key:
```
GOOGLE_API_KEY="YOUR_API_KEY_HERE"
```

## How to Run 🚀

Launch the Streamlit web application with the following command:

```bash
streamlit run app.py
```
Navigate to the local URL provided in your terminal to interact with the app.