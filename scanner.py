import socket
from datetime import datetime

try:
    import nmap
    from nmap import PortScannerError
except ImportError:  # nmap python wrapper isn't installed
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
    """Attempt to scan a host or network target.

    * Validates that the target resolves via DNS/IP lookup.
    * Checks that the underlying nmap executable is available.
    * Returns a dictionary containing scan results or an
      ``error`` key describing what went wrong.

    The caller (e.g. ``app.py``) can render the ``error`` message
    directly in the template to inform the user.
    """

    # simple validation/resolution
    try:
        socket.gethostbyname(target)
    except socket.error as exc:
        return {"error": f"Invalid target '{target}': {exc}"}

    if nmap is None:
        return {"error": "python-nmap package is not installed. "
                         "Make sure you have `python-nmap` in your ``requirements.txt``"}

    try:
        nm = nmap.PortScanner()
    except PortScannerError:
        return {"error": "nmap binary was not found on the system PATH. "
                         "Install nmap (e.g. https://nmap.org/download.html)"
                        }

    scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        nm.scan(hosts=target, arguments='-sV -T4')
    except Exception as e:  # catch nmap errors during the scan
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
                        results["vulnerabilities"].append({
                            "port": port,
                            "issue": COMMON_VULNS[port]
                        })

    return results


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Simple nmap-based vulnerability scanner")
    parser.add_argument("target", help="Host or network to scan (IP/domain)")
    args = parser.parse_args()

    out = scan_target(args.target)
    if out.get("error"):
        print(f"Error: {out['error']}")
    else:
        print(f"Scan results for {out['target']} (at {out['scan_time']}):")
        for port in out['open_ports']:
            print(f"  - {port['port']}: {port['service']}")
        if out['vulnerabilities']:
            print("\nPotential issues:")
            for v in out['vulnerabilities']:
                print(f"  * port {v['port']}: {v['issue']}")
        else:
            print("\nNo obvious vulnerabilities detected.")

