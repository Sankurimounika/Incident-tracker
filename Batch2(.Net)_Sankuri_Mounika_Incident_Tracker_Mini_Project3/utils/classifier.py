import re

network_pattern = re.compile(r"\b(TCP|UDP|ICMP|VLAN|switch|firewall|\d{1,3}(\.\d{1,3}){3})\b", re.IGNORECASE)
security_pattern = re.compile(r"\b(breach|ransomware|brute-force|malware|phishing|unauthorized|suspicious)\b", re.IGNORECASE)
app_pattern = re.compile(r"\b(error|exception|NullPointerException|HTTP-503|503|stack trace|API)\b", re.IGNORECASE)

critical_pattern = re.compile(r"\b(outage|down|breach|ransomware|production|prod)\b", re.IGNORECASE)
high_pattern = re.compile(r"\b(timeout|failing|unavailable|unreachable|suspicious)\b", re.IGNORECASE)
medium_pattern = re.compile(r"\b(slow|degraded|warning|intermittent|phishing)\b", re.IGNORECASE)


def detect_type(text):
    if network_pattern.search(text):
        return "network"
    elif security_pattern.search(text):
        return "security"
    elif app_pattern.search(text):
        return "app"
    else:
        return "app"


def detect_severity(text):
    if critical_pattern.search(text):
        return "critical"
    elif high_pattern.search(text):
        return "high"
    elif medium_pattern.search(text):
        return "medium"
    else:
        return "low"