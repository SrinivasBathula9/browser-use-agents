import asyncio
import os
import sys
import logging
from dotenv import load_dotenv

import csv
from pydantic import BaseModel, SecretStr
from browser_use import Agent, Browser
from browser_use.llm.openai.chat import ChatOpenAI
from browser_use.llm.google.chat import ChatGoogle

# Configure logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("procurement_agent.log")
    ]
)
logger = logging.getLogger("ProcurementAgent")

load_dotenv()

# Ensure required environment variables
if not os.getenv("GEMINI_API_KEY") and not os.getenv("OPENAI_API_KEY"):
    logger.error("Neither GEMINI_API_KEY nor OPENAI_API_KEY is found in environment.")
    sys.exit(1)

# Default Mock Portal URL if not provided
PORTAL_URL = os.getenv("PORTAL_URL", "https://example-procurement-portal.com")

async def main():
    logger.info("Initializing SaaS Procurement Agent (First Use / Happy Path)")

    # 1. Initialize Browser Configuration
    # We configure a persistent context to handle session storage/cookies
    # which is crucial for reducing login friction in long-running scenarios.
    browser = Browser(
        headless=True, # Run headless to avoid hanging
        disable_security=True, # Often needed for complex enterprise portals
    )

    # 2. Define the Agent's Task
    task_prompt = f"""
    You are an automated web scraping agent.
    
    1. Go to the home page of {PORTAL_URL} (or navigating to a public trends dashboard if one exists).
    2. DO NOT log in. Skip any login steps.
    3. Look for the "Latest Trenders" or a similar trends section on the page.
    4. Extract the names, descriptions, or relevant data of these trending items.
    5. VERY IMPORTANT: You must output the final result as a valid JSON object matching the requested schema.
    """

    class TrenderItem(BaseModel):
        name: str
        description: str

    class TrendersList(BaseModel):
        items: list[TrenderItem]
    # Try initializing Gemini first, with a fallback to OpenAI if rate limits occur
    llm = None
    
    # Check if Gemini key exists
    gemini_key = os.getenv("GEMINI_API_KEY")
    if gemini_key:
        try:
            logger.info("Initializing Google Gemini as primary LLM (gemini-3-flash-preview)...")
            llm = ChatGoogle(
                model="gemini-3-flash-preview",
                api_key=gemini_key,
                temperature=0.0
            )
        except Exception as e:
            logger.warning(f"Failed to initialize Gemini or limits reached. Falling back to OpenAI. Error: {e}")
            llm = None
            
    # Fallback/Default to OpenAI
    if llm is None:
        openai_key = os.getenv("OPENAI_API_KEY")
        if openai_key:
            try:
                logger.info("Initializing OpenAI (gpt-4o) as fallback LLM...")
                llm = ChatOpenAI(
                    model="gpt-4o", 
                    api_key=openai_key,
                    temperature=0.0
                )
            except Exception as e:
                logger.error(f"Failed to initialize fallback LLM (OpenAI): {e}")
                sys.exit(1)
        else:
             logger.error("No valid LLM configuration found or both initializations failed.")
             sys.exit(1)

    # 4. Initialize the Agent
    agent = Agent(
        task=task_prompt,
        llm=llm,
        browser=browser,
        output_model_schema=TrendersList,
    )

    logger.info("Executing Agent Workflow...")
    
    try:
        # Run the agent (limit steps so it doesn't hang forever)
        history = await agent.run(max_steps=10)
        
        logger.info("Agent Execution Completed.")
        
        # Check if the final result indicates success
        if history.is_successful():
            logger.info("Task finished successfully.")
        else:
            logger.warning("Task finished, but goal may not have been fully met based on final state.")
        
        # Log the final output
        final_result = history.final_result()
        if final_result:
            logger.info("Successfully received structured result!")
            try:
                # `final_result` will be an instance of TrendersList due to output_model_schema
                # browser_use may return it as a string instead, so handle both:
                if isinstance(final_result, str):
                    import json
                    parsed_data = TrendersList.model_validate_json(final_result)
                else:
                    parsed_data = final_result
                    
                filename = 'latest_trenders.csv'
                with open(filename, mode='w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(['Name', 'Description'])
                    for item in parsed_data.items:
                        writer.writerow([item.name, item.description])
                
                logger.info(f"Successfully saved {len(parsed_data.items)} trenders to {filename}")
            except Exception as parse_error:
                logger.error(f"Failed to parse or save final result: {parse_error}\nRaw result: {final_result}")
        else:
            logger.info("No final result was returned by the agent.")
            
        await asyncio.sleep(2) # Give it a moment to flush files
            
    except Exception as e:
         logger.error(f"Agent encountered a fatal error during execution: {e}", exc_info=True)
         
    finally:
         # Always ensure the browser is closed properly
         logger.info("Closing browser context.")
         await browser.stop()

if __name__ == "__main__":
    try:
        if sys.platform == "win32":
            asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Process interrupted by user.")
    except Exception as e:
        logger.critical(f"Unhandled system exception: {e}", exc_info=True)
