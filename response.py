import json

with open("logs/eve.json") as f:
    events = [json.loads(line) for line in f if line.strip()]

alerts = [e for e in events if e.get("event_type") == "alert"]

with open("response-report.txt", "w") as f:
    f.write("NIDS INCIDENT RESPONSE REPORT\n")
    f.write("=============================\n\n")

    for event in alerts:
        alert = event.get("alert", {})
        message = alert.get("signature", "Unknown Alert")

        f.write(f"DETECTED: {message}\n")
        f.write(f"SOURCE: {event.get('src_ip', '-')}\n")
        f.write(f"DESTINATION: {event.get('dest_ip', '-')}\n")
        f.write("RESPONSE: Alert recorded for manual investigation.\n\n")

print("Response report generated.")
print("Total alerts processed:", len(alerts))
