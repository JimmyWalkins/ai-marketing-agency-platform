from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
import os

app = FastAPI(title="AI Marketing Agency Platform")

class Lead(BaseModel):
    name: str
    email: str
    phone: str | None = None
    business_name: str
    location: str
    services: str
    source: str = "lead_generator"

leads_db = []  # Replace with real DB

@app.post("/webhooks/leads")
async def intake_lead(lead: Lead, background_tasks: BackgroundTasks):
    leads_db.append(lead.dict())
    background_tasks.add_task(start_outreach, lead)
    background_tasks.add_task(generate_preview, lead)
    return {"status": "received", "message": "Outreach and preview generation started"}

def start_outreach(lead: Lead):
    # TODO: Integrate Twilio SMS + Resend Email
    # Personalize with AI
    print(f"Starting outreach for {lead.name} at {lead.business_name}")
    # Example: send_email(lead), send_sms(lead)

def generate_preview(lead: Lead):
    # TODO: Call AI to generate website mock, ads, SEO report
    # Use image generation for visuals
    print(f"Generating asset preview for {lead.business_name}")

@app.post("/webhooks/inbound-sms")
async def handle_sms(data: dict):
    # AI responder for two-way SMS
    return {"response": "Thanks for replying! Here's more info..."}

@app.post("/webhooks/payment")
async def on_paid(client_data: dict):
    # Trigger autopilot: website deploy, ads, SEO
    print("Client paid - starting autopilot delivery")
    return {"status": "autopilot initiated"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
