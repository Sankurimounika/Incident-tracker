import requests

from config import MOCK_API, SN_INSTANCE_URL, SN_USERNAME, SN_PASSWORD
from utils.decorators import log_call, retry


@log_call
@retry(times=3)
def create_incident(title, description):
    if MOCK_API:
        print("Mock ServiceNow incident created")
        return "MOCK-SNOW"

    url = f"{SN_INSTANCE_URL}/api/now/table/incident"

    payload = {
        "short_description": title,
        "description": description
    }

    response = requests.post(
        url,
        auth=(SN_USERNAME, SN_PASSWORD),
        json=payload
    )

    if response.status_code != 201:
        raise Exception(f"ServiceNow error: {response.status_code} - {response.text}")

    result = response.json()["result"]
    print("ServiceNow Created:", result["number"])
    return result["number"]