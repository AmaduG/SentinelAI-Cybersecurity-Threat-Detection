
import re
from datetime import datetime

# SentinelAI - Cybersecurity Threat Detection System

def analyze_log(log_entry):
    suspicious_patterns = {
        "Failed Login": r"failed login",
        "Unauthorized Access": r"unauthorized",
        "SQL Injection Attempt": r"SELECT.*FROM|DROP TABLE",
        "Suspicious IP Activity": r"192\.168\.1\.999"
    }

    detected_threats = []

    for threat, pattern in suspicious_patterns.items():
        if re.search(pattern, log_entry, re.IGNORECASE):
            detected_threats.append(threat)

    return detected_threats


def main():
    print("=" * 50)
    print("       SENTINELAI THREAT DETECTION SYSTEM")
    print("=" * 50)

    sample_logs = [
        "User successfully logged in",
        "Failed login attempt from unknown user",
        "Unauthorized access detected",
        "SELECT * FROM users WHERE id=1",
        "Normal system activity"
    ]

    for log in sample_logs:
        threats = analyze_log(log)

        print(f"\nLog: {log}")

        if threats:
            print("ALERT! Potential threat detected:")
            for threat in threats:
                print(f" - {threat}")
        else:
            print("Status: Normal")

    print("\nScan completed:", datetime.now())


if __name__ == "__main__":
    main()
