import json

from utils.classifier import detect_type
from models.incident import NetworkIncident, AppIncident, SecurityIncident, Incident
from services import jira, azure_boards
from services.servicenow import create_incident
from models.report import ReportGenerator


def load_incidents():
    with open("data/incidents.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    incidents = []

    for item in data:
        text = item["title"] + " " + item["description"]
        incident_type = detect_type(text)

        if incident_type == "network":
            incident = NetworkIncident(**item)
        elif incident_type == "security":
            incident = SecurityIncident(**item)
        elif incident_type == "app":
            incident = AppIncident(**item)
        else:
            incident = AppIncident(**item)

        incident.classify()
        incidents.append(incident)

    return incidents


def main():
    incidents = load_incidents()

    for incident in incidents:
        # Jira
        jira_result = jira.create_issue(incident)
        if isinstance(jira_result, dict):
            incident.ticket_ids["jira"] = jira_result.get("key")
        else:
            incident.ticket_ids["jira"] = jira_result

        # Azure Boards
        incident.ticket_ids["azure"] = azure_boards.create_work_item(incident)

        # ServiceNow
        snow_number = create_incident(incident.title, incident.description)
        incident.ticket_ids["snow"] = snow_number

    incidents.sort()

    report = ReportGenerator(incidents)
    report.generate_html()
    report.export_json()

    print("Project executed successfully.")
    print("Report generated inside output/report.html")


if __name__ == "__main__":
    main()