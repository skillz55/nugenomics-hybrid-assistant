NuGenomics Hybrid AI Assistant (Powered by Google ADK)
This project is a sophisticated, dual-memory multi-agent chat application built using the Google Agent Development Kit (ADK). It features a central Router Agent that intelligently routes user queries to one of two specialized agents: a Customer Support Agent with real-time web scraping capabilities and Short-Term Memory, and a Genetic Wellness Agent with Long-Term Memory that persists across sessions.

The application is built with a Python Flask backend and demonstrates a modern approach to creating complex, memory-aware AI systems.

Key Features
Advanced Multi-Agent Architecture
A central Router Agent acts as a smart dispatcher, analyzing user intent to delegate tasks to the appropriate specialist agent (Customer Support or Genetic Wellness).

Google ADK Integration
Leverages Google's official Agent Development Kit (google-adk) to structure the agents, manage conversation state using InMemorySessionService, and handle asynchronous tool execution with Runner, ensuring a robust and scalable design.

Dual Memory System

Short-Term Memory (STM): The Customer Support Agent maintains contextual awareness within a single session, correctly answering follow-up questions (e.g., "What is the cost?" after asking about a test).

Long-Term Memory (LTM): The Genetic Wellness Agent demonstrates persistent memory across separate sessions by storing conversation topics in conversation_memory.json and recalling them to personalize future responses.

Real-Time Web Scraping
The Customer Support Agent dynamically scrapes the NuGenomics FAQ website using BeautifulSoup to provide up-to-date answers.

Tool-Using Agents
The Router Agent uses ADK's AgentTool to call the specialist agents, showcasing a powerful pattern for building complex, interconnected AI systems.

Stateful Conversations
The application uses InMemorySessionService from the ADK to maintain distinct conversation histories, with custom memory injection for cross-session persistence.

My Development Process and Role
My approach for this project was to act as the architect and orchestrator, using the powerful framework provided by the Google Agent Development Kit to build a dual-memory multi-agent system.

My Role as Architect and Orchestrator
My primary responsibilities included:

System Design
I designed the dual-memory multi-agent architecture, defining the roles and responsibilities of the Router, Customer Support (Short-Term Memory), and Genetic Wellness (Long-Term Memory) agents. I chose to use the Google ADK to provide a structured and scalable foundation.

Agent and Tool Implementation
I implemented the core logic for each agent using the ADK Agent class and created the AgentTool wrappers that allow the Router Agent to call the specialist agents. I also built a custom web scraping tool for real-time FAQ retrieval.

Memory Architecture Design
A critical innovation was designing the dual-memory system: Short-Term Memory for within-session context using ADK's native session management, and Long-Term Memory for cross-session persistence using a custom JSON-based storage system that injects previous topics into new queries.

Prompt Engineering and Logic Refinement
I iteratively refined the instruction prompts for each agent. I engineered the prompts to be highly explicit, with the Router Agent containing clear routing rules and examples, and the Long Agent dynamically incorporating memory context for personalized responses.

Integration and Debugging
I integrated all the ADK components (Agent, Runner, InMemorySessionService, AgentTool) with a Flask backend, implemented asynchronous request handling, and debugged the interactions to create a seamless user experience.

How I Leveraged AI Assistance
I used AI tools strategically to enhance productivity and resolve complex issues:

Perplexity AI
My primary technical partner for this project. I used Perplexity for debugging ADK session management, designing the cross-session memory injection architecture, refining agent routing logic, implementing Flask async patterns, and creating comprehensive test cases for both STM and LTM validation.

Setup and Installation
Clone the Repository
bash
git clone <your-repository-link>
cd nugenomics-hybrid-assistant
Create and Activate a Virtual Environment
bash
python -m venv .venv

# On Windows
.venv\Scripts\activate

# On macOS/Linux
source .venv/bin/activate
Install Dependencies
Create a requirements.txt file with the following content:

text
flask==3.0.0
flask-cors==4.0.0
python-dotenv==1.0.0
google-generativeai==0.8.3
google-genai==0.2.2
requests==2.31.0
beautifulsoup4==4.12.3
Then, install the dependencies:

bash
pip install -r requirements.txt
Configure Credentials
Create a file named .env in the root directory.

Add your Google API Key to it:

text
GOOGLE_API_KEY="YOUR_API_KEY_HERE"
How to Run the Application
With the setup complete, run the Flask application from the root directory:

bash
python app.py
Open your browser and navigate to:

text
http://localhost:5000
Your NuGenomics Hybrid AI Assistant is now running!