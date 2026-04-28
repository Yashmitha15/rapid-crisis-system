import os
import random
import google.generativeai as genai
from datetime import datetime
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# 1. SECURITY SETUP
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-1.5-flash')

app = FastAPI()

# SECURITY: Allows your HTML frontend to talk to this Python server
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# DATABASE: Stores alerts in memory while server is running
all_alerts = []

@app.get("/")
def check_system():
    return {"status": "Rapid Crisis System is Online"}

@app.post("/trigger")
async def trigger_alert():
    """
    Triggers when the Panic Button is pressed.
    Calls Google Gemini AI to generate evacuation instructions.
    """
    score = random.randint(8, 10)
    current_time = datetime.now().strftime("%H:%M:%S")
    
    # 2. GOOGLE AI INTEGRATION
    # We ask Gemini to give specific instructions including distance/direction
    prompt = (
        f"CRITICAL ALERT: Security breach at Sector Alpha. Risk Score: {score}/10. "
        f"Provide a 1-sentence tactical evacuation order for security staff. "
        f"You MUST include a specific evacuation distance (e.g., 300m) and 'Safe Zone B' as the target."
    )
    
    try:
        response = model.generate_content(prompt)
        ai_advice = response.text
    except Exception as e:
        # Fallback if the API key fails during the demo
        ai_advice = "EVACUATE Sector Alpha immediately. Move 500m to Safe Zone B."

    # 3. CREATE ALERT RECORD
    new_alert = {
        "id": len(all_alerts) + 1,
        "time": current_time,
        "type": "Intrusion Detected",
        "score": score,
        "advice": ai_advice,
        "region": "Sector Alpha" # This ID tells the Map which part to turn RED
    }
    
    all_alerts.append(new_alert)
    return new_alert

@app.get("/admin/alerts")
def get_all_alerts():
    return all_alerts

@app.post("/clear")
def clear_alerts():
    all_alerts.clear()
    return {"message": "All alerts cleared"}