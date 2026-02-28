# How to Run the SaaS Procurement Agent

Due to potential conflicts with the system-level python environment, it is best to run this agent in an isolated virtual environment.

Follow these steps in your terminal (at `d:\ML\Agentic AI\AGA\Browser-Use`):

1. **Create and Activate a Virtual Environment**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

2. **Install Dependencies**
   ```powershell
   pip install -r procurement_agent_requirements.txt
   playwright install
   ```

3. **Configure Environment Variables**
   Create a file named `.env` in the `Browser-Use` directory with your OpenAI API key and the target portal URL:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   PORTAL_URL=https://demoeproc.nic.in/nicgep/app
   ```

4. **Run the Agent**
   ```powershell
   python procurement_agent.py
   ```

The script includes structured logging (outputting to `procurement_agent.log` and the console) and demonstrates the state discrimination, fallback mechanisms, and step-by-step form filling described in the audit report.
