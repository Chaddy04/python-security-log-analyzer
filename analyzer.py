import re

log_file = "sample.log"

failed_logins = {}

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            ip = re.search(r'\d+\.\d+\.\d+\.\d+', line)
            if ip:
                ip = ip.group()
                failed_logins[ip] = failed_logins.get(ip, 0) + 1

print("Suspicious IP addresses:\n")

for ip, attempts in failed_logins.items():
    if attempts > 3:
        print(f"{ip} -> {attempts} failed login attempts")