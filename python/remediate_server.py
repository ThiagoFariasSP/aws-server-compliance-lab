import json
from datetime import datetime

with open("reports/compliance_report.json", "r") as file:
    data = json.load(file)

remediation_report = {
    "timestamp": datetime.now().isoformat(),
    "remediated_servers": []
}

for server in data["servers"]:

    if server["compliant"]:
        continue

    actions = []

    if not server["nginx"]:
        server["nginx"] = True
        actions.append("Installed nginx")

    if not server["ntp"]:
        server["ntp"] = True
        actions.append("Configured NTP")

    if not server["sre_admin"]:
        server["sre_admin"] = True
        actions.append("Created sre-admin user")

    if not server["logs_directory"]:
        server["logs_directory"] = True
        actions.append("Created /app/logs directory")

    if server["app_version"] < "2.5.0":
        server["app_version"] = "2.5.0"
        actions.append("Upgraded application version")

    server["compliant"] = True

    remediation_report["remediated_servers"].append({
        "server": server["server"],
        "actions": actions
    })

with open("reports/remediation_report.json", "w") as file:
    json.dump(remediation_report, file, indent=4)

print("Remediation report generated successfully.")