#!/usr/bin/env python3
import json
import subprocess
import time

LOG_FILE = "/var/log/suricata/eve.json"
blocked_ips = set()

def block_ip(ip):
    if ip not in blocked_ips:
        print(f"[+] Blocage de l'IP suspecte: {ip}")
        subprocess.run(["iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"])
        blocked_ips.add(ip)

def monitor():
    with open(LOG_FILE, "r") as f:
        f.seek(0, 2)  # aller à la fin du fichier
        while True:
            line = f.readline()
            if not line:
                time.sleep(0.5)
                continue
            try:
                event = json.loads(line)
                if event.get("event_type") == "alert":
                    src_ip = event.get("src_ip")
                    signature = event.get("alert", {}).get("signature", "")
                    print(f"[ALERTE] {signature} | Source: {src_ip}")
                    block_ip(src_ip)
            except json.JSONDecodeError:
                continue

if __name__ == "__main__":
    print("[*] Surveillance des alertes Suricata démarrée...")
    monitor()
