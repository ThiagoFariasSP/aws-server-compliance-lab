import json

with open("reports/compliance_report.json", "r") as file:
    data = json.load(file)

total_servers = len(data["servers"])

compliant_servers = sum(
    1 for server in data["servers"]
    if server["compliant"]
)

non_compliant_servers = total_servers - compliant_servers

print("=" * 50)
print("AWS SERVER COMPLIANCE REPORT")
print("=" * 50)

print(f"Total Servers       : {total_servers}")
print(f"Compliant Servers   : {compliant_servers}")
print(f"Non-Compliant       : {non_compliant_servers}")

print("\nCompliance Details")
print("-" * 50)

for server in data["servers"]:

    if server["compliant"]:
        continue

    print(f"\nServer: {server['server']}")

    if not server["nginx"]:
        print("❌ nginx not installed")

    if not server["ntp"]:
        print("❌ ntp not configured")

    if not server["sre_admin"]:
        print("❌ sre-admin user missing")

    if not server["logs_directory"]:
        print("❌ /app/logs missing")

    if server["app_version"] < "2.5.0":
        print(f"❌ unsupported version ({server['app_version']})")