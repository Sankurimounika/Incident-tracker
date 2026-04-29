import os
import json
from collections import Counter


class ReportGenerator:
    def __init__(self, incidents):
        self.incidents = incidents

    def generate_html(self):
        os.makedirs("output", exist_ok=True)

        total = len(self.incidents)
        critical = len([i for i in self.incidents if i.severity == "critical"])
        high = len([i for i in self.incidents if i.severity == "high"])
        security = len([i for i in self.incidents if "Security" in i.__class__.__name__])

        type_count = Counter([i.__class__.__name__.replace("Incident", "").lower() for i in self.incidents])
        severity_count = Counter([i.severity for i in self.incidents])
        team_count = Counter([i.assigned_team for i in self.incidents])

        def badges(counter):
            result = ""
            colors = ["blue", "red", "orange", "green", "purple"]
            index = 0

            for key, value in counter.items():
                color_class = colors[index % len(colors)]
                result += f'<span class="small-badge {color_class}">{key}: {value}</span>'
                index += 1

            return result

        html = f"""
<html>
<head>
<title>IT Incident Auto-Triage Report</title>

<style>
body {{
    font-family: Arial, sans-serif;
    background: #eef3f8;
    margin: 0;
    color: #111;
}}

.header {{
    background: #183b66;
    color: white;
    padding: 18px 25px;
}}

.header h2 {{
    margin: 0;
}}

.header p {{
    margin: 8px 0 0;
}}

.container {{
    padding: 22px;
}}

.card {{
    background: white;
    padding: 18px 22px;
    margin-bottom: 20px;
    border-radius: 8px;
}}

.card h3 {{
    margin-top: 0;
    border-bottom: 1px solid #ddd;
    padding-bottom: 8px;
}}

.summary-row {{
    display: flex;
    gap: 15px;
}}

.summary-box {{
    width: 130px;
    padding: 14px;
    border-radius: 8px;
    text-align: center;
    border: 1px solid #ddd;
}}

.summary-box h2 {{
    margin: 0;
}}

.summary-box:nth-child(1) {{
    background: #eef5ff;
    color: #183b66;
}}

.summary-box:nth-child(2) {{
    background: #ffe5e5;
    color: #b30000;
}}

.summary-box:nth-child(3) {{
    background: #fff0d6;
    color: #cc6600;
}}

.summary-box:nth-child(4) {{
    background: #f0e9ff;
    color: #5a2ca0;
}}

.breakdown-section {{
    margin-bottom: 15px;
}}

.small-badge {{
    display: inline-block;
    padding: 7px 14px;
    border-radius: 15px;
    margin: 5px;
    font-size: 13px;
    font-weight: bold;
}}

.blue {{
    background: #e8f1ff;
    color: #183b66;
}}

.red {{
    background: #ffe5e5;
    color: #b30000;
}}

.orange {{
    background: #fff0d6;
    color: #cc6600;
}}

.green {{
    background: #e7f7ee;
    color: #008040;
}}

.purple {{
    background: #f0e9ff;
    color: #5a2ca0;
}}

.badge {{
    padding: 5px 12px;
    border-radius: 15px;
    font-size: 12px;
    font-weight: bold;
}}

.critical {{
    background: #ffcccc;
    color: #b30000;
}}

.high {{
    background: #ffe0b3;
    color: #cc6600;
}}

.medium {{
    background: #fff3b0;
    color: #8a6d00;
}}

.low {{
    background: #ccffd8;
    color: #00802b;
}}

table {{
    width: 100%;
    border-collapse: collapse;
}}

th {{
    background: #183b66;
    color: white;
    padding: 10px;
}}

td {{
    padding: 9px;
    border-bottom: 1px solid #ddd;
    font-size: 14px;
}}

.ticket {{
    display: inline-block;
    background: #e7f7ee;
    color: #008040;
    padding: 4px 8px;
    border-radius: 12px;
    font-size: 12px;
    margin: 2px;
}}

.footer {{
    text-align: center;
    color: gray;
    padding: 20px;
}}
</style>
</head>

<body>

<div class="header">
    <h2>IT Incident Auto-Triage Report</h2>
    <p>Total Incidents: {total}</p>
</div>

<div class="container">

<div class="card">
    <h3>Summary</h3>
    <div class="summary-row">
        <div class="summary-box">
            <h2>{total}</h2>
            <p>Total Incidents</p>
        </div>

        <div class="summary-box">
            <h2>{critical}</h2>
            <p>Critical</p>
        </div>

        <div class="summary-box">
            <h2>{high}</h2>
            <p>High</p>
        </div>

        <div class="summary-box">
            <h2>{security}</h2>
            <p>Security Threats</p>
        </div>
    </div>
</div>

<div class="card">
    <div class="breakdown-section">
        <h3>Breakdown by Type</h3>
        {badges(type_count)}
    </div>

    <div class="breakdown-section">
        <h3>Breakdown by Severity</h3>
        {badges(severity_count)}
    </div>

    <div class="breakdown-section">
        <h3>Breakdown by Team</h3>
        {badges(team_count)}
    </div>
</div>

<div class="card">
    <h3>Incident Detail</h3>

    <table>
        <tr>
            <th>ID</th>
            <th>Title</th>
            <th>Severity</th>
            <th>Type</th>
            <th>Team</th>
            <th>Timestamp</th>
            <th>Tickets</th>
        </tr>
"""

        for i in self.incidents:
            incident_type = i.__class__.__name__.replace("Incident", "").lower()

            html += f"""
        <tr>
            <td>{i.id}</td>
            <td>{i.title}</td>
            <td><span class="badge {i.severity}">{i.severity.upper()}</span></td>
            <td>{incident_type}</td>
            <td>{i.assigned_team}</td>
            <td>{i.timestamp}</td>
            <td>
                <span class="ticket">SNOW: {i.ticket_ids.get('snow')}</span>
                <span class="ticket">JIRA: {i.ticket_ids.get('jira')}</span>
                <span class="ticket">AZURE: {i.ticket_ids.get('azure')}</span>
            </td>
        </tr>
"""

        html += """
    </table>
</div>

<div class="footer">
    IT Incident Auto-Triage & Tracker — Mini Project 3
</div>

</div>
</body>
</html>
"""

        with open("output/report.html", "w", encoding="utf-8") as file:
            file.write(html)
    def export_json(self):
        report_data = {
            "servicenow_incidents": [
                i.ticket_ids.get("snow") for i in self.incidents
            ],
            "jira_issues": [
                i.ticket_ids.get("jira") for i in self.incidents
            ],
            "azure_work_items": [
                i.ticket_ids.get("azure") for i in self.incidents
            ],
            "incidents": [
                i.to_dict() for i in self.incidents
            ]
        }

        with open("output/report.json", "w", encoding="utf-8") as file:
            json.dump(report_data, file, indent=4)