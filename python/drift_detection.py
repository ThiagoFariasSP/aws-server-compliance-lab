import json

with open("reports/expected_baseline.json", "r") as file:
    baseline = json.load(file)

with open("reports/compliance_report.json", "r") as file:
    current_state = json.load(file)

print("=" * 60)
print("AWS CONFIGURATION DRIFT DETECTION")
print("=" * 60)

drift_found = False

for server in current_state["servers"]:

    print(f"\nServer: {server['server']}")

    server_drift = False

    if server["nginx"] != baseline["nginx"]:
        print("- Drift detected: nginx")
        server_drift = True

    if server["ntp"] != baseline["ntp"]:
        print("- Drift detected: ntp")
        server_drift = True

    if server["sre_admin"] != baseline["sre_admin"]:
        print("- Drift detected: sre_admin")
        server_drift = True

    if server["logs_directory"] != baseline["logs_directory"]:
        print("- Drift detected: logs_directory")
        server_drift = True

    if server["app_version"] < baseline["app_version"]:
        print(
            f"- Drift detected: application version "
            f"({server['app_version']})"
        )
        server_drift = True

    if not server_drift:
        print("- No drift detected")

    drift_found = drift_found or server_drift

print("\n" + "=" * 60)

if drift_found:
    print("Configuration drift detected.")
else:
    print("Environment is compliant with baseline.")