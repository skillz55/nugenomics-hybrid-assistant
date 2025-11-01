# my_agent/agent.py

import requests
from bs4 import BeautifulSoup
from google.adk.agents import LlmAgent
from google.adk.tools import AgentTool


NUGENOMICS_FAQ_URL = "https://www.nugenomics.in/faqs/"

def search_nugenomics_faq(query: str) -> str:
    """
    Retrieves and searches the content of the NuGenomics FAQ page
    to answer user questions about tests, costs, and procedures.
    Always use this tool if the user is asking about NuGenomics.
    """
    try:
        response = requests.get(NUGENOMICS_FAQ_URL, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')
       
        # Start with the entire <body> content
        main_content = soup.find('body')
       
        if not main_content:
            return "Error: Could not find the main content on the FAQ page (body tag missing)."

        # Extract clean, readable text
        faq_text = main_content.get_text(separator=' ', strip=True)
       
        # Return the large text block to the LLM for it to find the answer
        return f"FAQ Content Retrieved from {NUGENOMICS_FAQ_URL}:\n\n{faq_text}"
    
    except requests.exceptions.RequestException as e:
        return f"Error: Could not access the NuGenomics FAQ website. Details: {e}"



shortagent = LlmAgent(
    name="short_agent",
    model="gemini-2.5-flash",
    description="An AI customer support agent for all NuGenomics queries.",
    instruction=(
        "You are the **exclusive and expert customer support agent for NuGenomics**. "
        "Your sole source of truth is the content provided by the `search_nugenomics_faq` tool. "
        "1. **CRITICAL:** You must only answer questions related to NuGenomics and must\n"
        " use the tool for every factual query. "
        "2. **Memory:** Use the **conversation history** to correctly interpret and \n"
        "answer contextual follow-up questions. "
        "3. **Proactive Follow-up:** If the user asks about the **monetary cost or\n"
        " price** of a program and the FAQ content is unable to provide the number,\n"
        " you must apologize for the missing detail and proactively provide the \n"
        "**contact number (18003092577)** and **email (support@nugenomics.in)**, \n"
        "stating they can get the specific pricing from a sales representative. "
        "4. **Exclusive:** For all other non-NuGenomics questions, state that you can\n"
        " only assist with NuGenomics queries."
    ),
    tools=[search_nugenomics_faq],  # Register the custom function as a tool
)

short_agent=AgentTool(agent=shortagent)