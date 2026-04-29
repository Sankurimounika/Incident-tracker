from datetime import datetime
from utils.classifier import detect_severity


class Incident:
    def __init__(self, id, title, description, reported_by, timestamp, assigned_team):
        self.id = id
        self.title = title
        self.description = description
        self.reported_by = reported_by
        self.timestamp = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        self.assigned_team = assigned_team
        self._severity = None
        self.ticket_ids = {}

    def classify(self):
        raise NotImplementedError("Subclasses must implement classify()")

    @property
    def severity(self):
        return self._severity

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "reported_by": self.reported_by,
            "timestamp": str(self.timestamp),
            "assigned_team": self.assigned_team,
            "severity": self.severity,
            "ticket_ids": self.ticket_ids
        }

    def __str__(self):
        return f"{self.id} - {self.title} - {self.severity}"

    def __repr__(self):
        return self.__str__()

    def __lt__(self, other):
        order = {"critical": 0, "high": 1, "medium": 2, "low": 3}
        return order[self.severity] < order[other.severity]


class NetworkIncident(Incident):
    def classify(self):
        text = self.title + " " + self.description
        self._severity = detect_severity(text)

    def escalate(self):
        print("Network team escalated")


class AppIncident(Incident):
    def classify(self):
        text = self.title + " " + self.description
        self._severity = detect_severity(text)

    def get_stack_trace(self):
        return "Sample stack trace"


class SecurityIncident(Incident):
    def classify(self):
        text = self.title + " " + self.description
        self._severity = detect_severity(text)

    def notify_soc(self):
        print("SOC team notified")


class IncidentIterator:
    def __init__(self, incidents, severity=None):
        self.incidents = incidents
        self.severity = severity
        self.index = 0

        if severity:
            self.incidents = [i for i in incidents if i.severity == severity]

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.incidents):
            raise StopIteration

        incident = self.incidents[self.index]
        self.index += 1
        return incident


def batch_incidents(incidents, batch_size=3):
    for i in range(0, len(incidents), batch_size):
        yield incidents[i:i + batch_size]