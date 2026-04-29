# IT Incident Auto-Triage & Tracker (Mock API Version)

## 📌 Description
This project is a Python-based system that reads IT incidents from a JSON file, classifies them, and generates tickets.

For safe submission, this version uses **Mock APIs** instead of real integrations.

## 🚀 Features
- Reads incidents from `data/incidents.json`
- Classifies incidents (Network / Security / Application)
- Assigns severity (Critical / High / Medium / Low)
- Generates mock tickets for:
  - Jira
  - Azure DevOps
  - ServiceNow
- Generates reports:
  - HTML (`output/report.html`)
  - JSON (`output/report.json`)

## 🧠 Mock API Mode
This project runs in **mock mode** using:

```python
MOCK_API = True