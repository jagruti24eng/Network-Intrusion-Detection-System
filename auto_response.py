import json

with open("logs/eve.json") as f:
    events = [json.loads(line) for line in f if line.strip()]

alerts = [e for e in events if e.get("event_type") == "alert"]

ips = sorted(set(
    e.get("src_ip") for e in alerts if e.get("src_ip")
))

with open("auto-response-report.txt", "w") as f:
    f.write("NIDS AUTOMATIC RESPONSE SIMULATION\n")
    f.write("==================================\n\n")
    f.write(f"Total Alerts: {len(alerts)}\n")
    f.write(f"Unique Source IPs: {len(ips)}\n\n")

    for ip in ips:
        f.write(f"BLOCK CANDIDATE: {ip}\n")
        f.write("ACTION: SIMULATED BLOCK\n")
        f.write("STATUS: No actual network blocking performed\n\n")

print("Automatic Response Simulation Completed.")
print("Total Alerts:", len(alerts))
print("Block Candidates:", len(ips))
