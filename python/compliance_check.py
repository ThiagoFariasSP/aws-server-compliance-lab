import json
import random
from datetime import datetime


servers = ["app01", "app02", "app03"]

report = {
    "timestamp": datetime.now().isoformat(),
    "servers": []
}

for server in servers:
    nginx = random.choice([True, True, True, False])
    ntp = random.choice([True, True, True, False])
    sre_admin = random.choice([True, True, True, False])
    logs_directory = random.choice([True, True, True, False])
    app_version = random.choice(["2.5.0", "2.5.1", "2.4.0"])

    compliant = (
        nginx and
        ntp and
        sre_admin and
        logs_directory and
        app_version >= "2.5.0"
    )

    report["servers"].append({
        "server": server,
        "nginx": nginx,
        "ntp": ntp,
        "sre_admin": sre_admin,
        "logs_directory": logs_directory,
        "app_version": app_version,
        "compliant": compliant
    })

with open("reports/compliance_report.json", "w") as file:
    json.dump(report, file, indent=4)

print("Compliance report generated successfully.")