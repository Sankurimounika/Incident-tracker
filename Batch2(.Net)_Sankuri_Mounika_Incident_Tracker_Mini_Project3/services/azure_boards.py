import requests
from requests.auth import HTTPBasicAuth

from config import MOCK_API, AZURE_ORG_URL, AZURE_PROJECT, AZURE_PAT
from utils.decorators import log_call, retry


@log_call
@retry(times=3)
def create_work_item(incident):
    if MOCK_API:
        print("Mock Azure work item created for:", incident.id)
        return "MOCK-AZURE-" + incident.id

    url = f"{AZURE_ORG_URL}/{AZURE_PROJECT}/_apis/wit/workitems/$Task?api-version=7.0"

    headers = {
        "Content-Type": "application/json-patch+json"
    }

    data = [
        {
            "op": "add",
            "path": "/fields/System.Title",
            "value": incident.title
        },
        {
            "op": "add",
            "path": "/fields/System.Description",
            "value": incident.description
        }
    ]

    response = requests.post(
        url,
        json=data,
        headers=headers,
        auth=HTTPBasicAuth("", AZURE_PAT)
    )

    if response.status_code not in [200, 201]:
        raise Exception(f"Azure Boards error: {response.status_code} - {response.text}")

    return str(response.json()["id"])