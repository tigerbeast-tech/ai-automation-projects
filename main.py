
from fastapi import FastAPI
import re

app = FastAPI()


# 1. Root endpoint
@app.get("/")
def read_root():
    return {
        "message": "AI Lead Management Python API is running"
    }


# 2. Validate customer lead
def valid_lead(lead: dict):

    budget = lead.get("budget")
    email = lead.get("customer_email")

    if not isinstance(budget, (int, float)) or budget <= 0:
        return {
            "valid": False,
            "reason": "Invalid budget"
        }

    elif not email:
        return {
            "valid": False,
            "reason": "Missing email"
        }

    else:
        return {
            "valid": True,
            "reason": "Lead is valid"
        }


# 3. Classify lead priority
def classify_lead(timeline: str):

    if not isinstance(timeline, str) or not timeline.strip():
        return "Unknown"

    match = re.search(r"(\d+)\s*(months?)", timeline.lower())

    if not match:
        return "Unknown"

    month = int(match.group(1))

    if month <= 2:
        return "High"

    elif month <= 6:
        return "Medium"

    else:
        return "Low"


# 4. Process customer lead
@app.post("/process-lead")
def process_lead(lead: dict):

    validation = valid_lead(lead)

    if not validation["valid"]:
        return {
            "status": "error",
            "reason": validation["reason"]
        }

    priority = classify_lead(
        lead.get("purchase_timeline")
    )

    return {
        "status": "success",
        "customer_name": lead.get("customer_name"),
        "customer_email": lead.get("customer_email"),
        "budget": lead.get("budget"),
        "property_type": lead.get("property_type"),
        "location": lead.get("location"),
        "purchase_timeline": lead.get("purchase_timeline"),
        "priority": priority
    }