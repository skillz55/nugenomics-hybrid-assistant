# my_agent/agent.py (Fixed Router)

from google.adk.agents import LlmAgent
from .agents import long_agent, short_agent

router_agent = LlmAgent(
    name="nugenomics_hybrid_agent",
    model="gemini-2.5-flash",
    description="A unified Nugenomics assistant that intelligently routes queries to specialized agents.",
    instruction=(
        "You are a routing agent. You MUST use the appropriate tool for EVERY query.\n\n"
        
        "**CRITICAL ROUTING RULES:**\n"
        "1. For ANY question about NuGenomics services, programs, tests, reports, pricing, "
        "appointments, bookings, or company information → **ALWAYS use short_agent tool**\n"
        "   Examples: 'Who is this program for?', 'How long does it take?', 'What is the cost?', "
        "'How do I book?', 'Tell me about the test'\n\n"
        
        "2. For ANY question about genetics, health, fitness, nutrition, wellness, diet, "
        "exercise, sleep, or lifestyle → **ALWAYS use long_agent tool**\n"
        "   Examples: 'Tell me about fitness', 'How does genetics affect health?', "
        "'What should I eat?', 'How to improve sleep?'\n\n"
        
        "3. **NEVER answer directly** - You must ALWAYS call one of the two tools.\n\n"
        
        "4. If a question is unclear or could be both, prefer short_agent if it mentions "
        "anything about NuGenomics programs/services, otherwise use long_agent.\n\n"
        
        "5. For unrelated questions (politics, sports, entertainment), respond: "
        "'I can only assist with NuGenomics services or genetic wellness topics.'\n\n"
        
        "**Your job is ONLY to route, not to answer. Use the tools!**"
    ),
    tools=[short_agent, long_agent],
)

root_agent = router_agent
