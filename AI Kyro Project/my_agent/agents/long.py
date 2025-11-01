# my_agent/agents/long.py (Active Memory Version)

import json
import os
from google.adk.agents import Agent
from google.adk.tools import AgentTool

MEMORY_FILE = "genetic_memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=4)

def get_memory_text():
    """Get formatted memory for instruction"""
    memory = load_memory()
    if not memory or not memory.get("topics"):
        return "No previous conversation history."
    
    topics = memory.get("topics", [])
    return f"User's previous interests: {', '.join(topics[-10:])}"

# Create base agent (will be wrapped)
def create_wellness_agent():
    memory_context = get_memory_text()
    
    return Agent(
        model='gemini-2.5-flash',
        name='Genetic_Wellness_Agent',
        description='Genetic wellness expert with memory.',
        instruction=(
            f"**MEMORY CONTEXT:**\n{memory_context}\n\n"
            "You are a genetic wellness expert.\n"
            "ALWAYS reference previous topics when relevant.\n"
            "Examples:\n"
            "- 'Given your interest in sleep quality...'\n"
            "- 'Building on what we discussed about weight loss...'\n"
            "Educate about health, fitness, nutrition based on genetics."
        ),
    )

# Create agent instance
longagent = create_wellness_agent()
long_agent = AgentTool(agent=longagent)

# Function to update memory (call this after responses)
def update_wellness_memory(topic):
    memory = load_memory()
    if "topics" not in memory:
        memory["topics"] = []
    
    if topic not in memory["topics"]:
        memory["topics"].append(topic)
    
    # Keep last 20 topics
    memory["topics"] = memory["topics"][-20:]
    save_memory(memory)
