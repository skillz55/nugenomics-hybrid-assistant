# app.py (With Session Memory Tracking)


import os
import traceback
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from dotenv import load_dotenv
import asyncio
import google.generativeai as genai
import json

# Load environment
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Import ADK components
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

# Import your router agent
from my_agent.agent import root_agent

# Initialize session and runner
APP_NAME = "NuGenomicsApp"
USER_ID = "web_user"
session_service = InMemorySessionService()

manager_runner = Runner(
    agent=root_agent,
    session_service=session_service,
    app_name=APP_NAME
)

# Flask setup
app = Flask(__name__, template_folder="templates")
app.secret_key = "your-secret-key-here"  # For session management
CORS(app)

# Memory tracking
MEMORY_FILE = "conversation_memory.json"

def load_conversation_memory():
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_conversation_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=2)

conversation_memory = load_conversation_memory()

# Serve HTML
@app.route("/")
def home():
    return render_template("index.html")

# Handle chat
@app.route("/ask", methods=["POST"])
def ask_route():
    data = request.get_json()
    query = data.get("query", "").strip()

    if not query:
        return jsonify({"answer": "Please ask a question."}), 400

    print(f"\n📩 Query: {query}")

    # Get user's conversation history
    user_id = "default_user"  # You can make this dynamic
    if user_id not in conversation_memory:
        conversation_memory[user_id] = []

    # Add memory context to query
    memory_context = "\n".join(conversation_memory[user_id][-5:])  # Last 5 topics
    enhanced_query = query
    if memory_context:
        enhanced_query = f"[Previous topics discussed: {memory_context}]\n\nUser question: {query}"

    # Run async agent
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    
    try:
        result = loop.run_until_complete(ask_agent(enhanced_query))
        
        # Save topic to memory
        conversation_memory[user_id].append(query[:100])  # Save query
        save_conversation_memory(conversation_memory)
        
        return jsonify({"answer": result})
    finally:
        loop.close()

async def ask_agent(query):
    session_id = "session_main"
    full_response = ""

    try:
        # Reset session
        try:
            await session_service.delete_session(
                app_name=APP_NAME, 
                user_id=USER_ID, 
                session_id=session_id
            )
        except:
            pass
        
        await session_service.create_session(
            app_name=APP_NAME, 
            user_id=USER_ID, 
            session_id=session_id
        )

        # Send to router agent
        content = types.Content(role="user", parts=[types.Part(text=query)])
        
        async for event in manager_runner.run_async(
            user_id=USER_ID,
            session_id=session_id,
            new_message=content
        ):
            if event.content and hasattr(event.content, "parts"):
                for part in event.content.parts:
                    if hasattr(part, "text") and part.text:
                        full_response += part.text

            if hasattr(event, "is_final_response") and event.is_final_response():
                break

        return full_response or "No response."

    except Exception as e:
        print(f"❌ Error: {type(e).__name__}: {e}")
        traceback.print_exc()
        return f"Error: {str(e)[:100]}"

if __name__ == "__main__":
    print("\n🚀 NuGenomics Assistant Started (with Memory)")
    print("📍 http://localhost:5000\n")
    app.run(debug=True, port=5000)
