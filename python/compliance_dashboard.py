import json

with open("reports/compliance_report.json", "r") as file:
    data = json.load(file)

total_servers = len(data["servers"])

compliant_servers = len([
    server for server in data["servers"]
    if server["compliant"]
])

non_compliant_servers = total_servers - compliant_servers

compliance_percentage = round(
    (compliant_servers / total_servers) * 100,
    2
)

dashboard = {
    "total_servers": total_servers,
    "compliant_servers": compliant_servers,
    "non_compliant_servers": non_compliant_servers,
    "compliance_percentage": compliance_percentage
}

with open("reports/compliance_dashboard.json", "w") as file:
    json.dump(dashboard, file, indent=4)

print("=" * 50)
print("COMPLIANCE DASHBOARD")
print("=" * 50)

print(f"Total Servers       : {total_servers}")
print(f"Compliant Servers   : {compliant_servers}")
print(f"Non-Compliant       : {non_compliant_servers}")
print(f"Compliance Rate     : {compliance_percentage}%")