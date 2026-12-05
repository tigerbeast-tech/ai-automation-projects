# AI Real Estate Lead Management System

## Overview
An AI-powered real estate lead management system that automates lead validation, prioritization, AI-based property recommendations, and Google Sheets CRM management.

## Technologies Used
- Python
- FastAPI
- n8n
- Ollama (Llama 3.2)
- Google Sheets
- Docker
- Postman

## Workflow
1. Receive real estate leads through an n8n webhook.
2. Split incoming batches into individual leads.
3. Validate lead information using FastAPI.
4. Classify leads based on their purchase timeline.
5. Use Ollama to generate AI-based property recommendations.
6. Store valid leads in Google Sheets.
7. Route high-priority and other leads into separate sheets.
8. Log rejected leads and AI processing errors.

## Lead Prioritization
- High: Purchase within 2 months.
- Medium: Purchase within 3–6 months.
- Low: Purchase after 6 months.
- Unknown: Missing or unclear purchase timeline.

## Project Structure
```text
AI-Lead-Management/
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
└── ai-lead-management-workflow.json
```

## Running the FastAPI Application

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the API:

```bash
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API endpoint:

```text
POST /process-lead
```

## Notes
- n8n and Ollama must be running for the complete workflow.
- Configure your own Google Sheets OAuth2 credentials in n8n.
- Update local service URLs to match your environment.
- Do not publish credentials, access tokens, or private customer information.