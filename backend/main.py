import os
import random
import google.generativeai as genai
from datetime import datetime
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# 1. AI SETUP
load_dotenv()
# Ensure your GOOGLE_API_KEY is set in Render Environment Variables
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

app = FastAPI()

# 2. SECURITY: Allows GitHub Pages to talk to Render
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

all_alerts = []

@app.get("/")
def health_check():
    return {"status": "Rapid Crisis System is Online"}

@app.post("/panic")
async def trigger_panic():
    score = random.randint(7, 10)
    current_time = datetime.now().strftime("%H:%M:%S")
    
    # Real AI Tactical Instruction Generation
    prompt = (
        f"CRITICAL ALERT: Intrusion at Sector Alpha. Risk Score: {score}/10. "
        "Provide a 1-sentence tactical evacuation order for security staff. "
        "Include a specific distance (e.g., 400m) and 'Safe Zone B' as the target."
    )
    
    try:
        response = model.generate_content(prompt)
        ai_advice = response.text.strip()
    except Exception:
        ai_advice = "EVACUATE Sector Alpha immediately. Move 500m to Safe Zone B."

    new_alert = {
        "id": len(all_alerts) + 1,
        "time": current_time,
        "type": "Intrusion Detected",
        "score": score,
        "advice": ai_advice,
        "region": "Sector Alpha"
    }
    
    all_alerts.append(new_alert)
    return new_alert

@app.get("/admin/alerts")
def get_alerts():
    return all_alerts

@app.post("/clear")
def clear_alerts():
    all_alerts.clear()
    return {"message": "System Reset"}