import socket
from datetime import datetime

try:
    import nmap
    from nmap import PortScannerError
except ImportError:
    nmap = None
    PortScannerError = Exception

COMMON_VULNS = {
    21: "FTP may allow anonymous login.",
    22: "SSH exposed. Check for weak credentials.",
    23: "Telnet is insecure (plaintext protocol).",
    25: "SMTP may be vulnerable to open relay.",
    80: "HTTP service. Check for outdated server.",
    443: "HTTPS service. Verify SSL configuration.",
    3306: "MySQL exposed to network.",
    3389: "RDP exposed. Check for brute-force risk."
}

def scan_target(target):
    try:
        socket.gethostbyname(target)
    except socket.error as exc:
        return {"error": f"Invalid target '{target}': {exc}"}

    if nmap is None:
        return {"error": "python-nmap not installed"}

    try:
        nm = nmap.PortScanner()
    except PortScannerError:
        return {"error": "nmap not installed on system"}

    scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        nm.scan(hosts=target, arguments='-sV -T4')
    except Exception as e:
        return {"error": str(e)}

    results = {
        "target": target,
        "scan_time": scan_time,
        "open_ports": [],
        "vulnerabilities": []
    }

    for host in nm.all_hosts():
        for proto in nm[host].all_protocols():
            ports = nm[host][proto].keys()

            for port in ports:
                state = nm[host][proto][port]['state']
                service = nm[host][proto][port]['name']

                if state == "open":
                    results["open_ports"].append({
                        "port": port,
                        "service": service
                    })

                    if port in COMMON_VULNS:

                        if port in [23, 21, 3389]:
                            severity = "High"
                        elif port in [22, 25, 3306]:
                            severity = "Medium"
                        else:
                            severity = "Low"

                        results["vulnerabilities"].append({
                            "type": f"Port {port} ({service})",
                            "status": "Vulnerable",
                            "severity": severity,
                            "description": COMMON_VULNS[port]
                        })

    if not results["vulnerabilities"]:
        results["vulnerabilities"].append({
            "type": "No major vulnerabilities",
            "status": "Safe",
            "severity": "Low",
            "description": "No known risky ports detected"
        })

    return results
