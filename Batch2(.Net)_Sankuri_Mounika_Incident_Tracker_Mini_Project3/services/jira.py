import requests
from requests.auth import HTTPBasicAuth

from config import MOCK_API, JIRA_URL, JIRA_EMAIL, JIRA_TOKEN, JIRA_PROJECT_KEY
from utils.decorators import log_call, retry


@log_call
@retry(times=3)
def create_issue(incident):
    if MOCK_API:
        print("Mock Jira ticket created for:", incident.id)
        return "MOCK-JIRA-" + incident.id

    payload = {
        "fields": {
            "project": {
                "key": JIRA_PROJECT_KEY
            },
            "summary": incident.title,
            "description": {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "type": "text",
                                "text": incident.description
                            }
                        ]
                    }
                ]
            },
            "issuetype": {
                "name": "Task"
            },
            "labels": [
                "auto-triage",
                incident.severity
            ]
        }
    }

    url = f"{JIRA_URL}/rest/api/3/issue"

    response = requests.post(
        url,
        json=payload,
        auth=HTTPBasicAuth(JIRA_EMAIL, JIRA_TOKEN),
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json"
        }
    )

    if response.status_code not in [200, 201]:
        raise Exception(f"Jira error: {response.status_code} - {response.text}")

    return response.json()["key"]