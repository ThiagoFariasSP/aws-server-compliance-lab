import json

with open("reports/compliance_report.json", "r") as file:
    data = json.load(file)

print("=" * 60)
print("AWS SERVER COMPLIANCE REMEDIATION PLAN")
print("=" * 60)

for server in data["servers"]:

    if server["compliant"]:
        continue

    print(f"\nServer: {server['server']}")

    if not server["nginx"]:
        print("- Install nginx")

    if not server["ntp"]:
        print("- Configure NTP")

    if not server["sre_admin"]:
        print("- Create sre-admin user")

    if not server["logs_directory"]:
        print("- Create /app/logs directory")

    if server["app_version"] < "2.5.0":
        print("- Upgrade application to version 2.5.0 or later")