import sys

from reconkit.modules.validator import validate_domain
from reconkit.modules.ip import resolve_ip
from reconkit.modules.dns import dns_lookup
from reconkit.modules.http import get_http_info
from reconkit.modules.headers import check_security_headers
from reconkit.modules.robots import check_robots
from reconkit.modules.technology import detect_technology
from reconkit.modules.ports import check_ports
from reconkit.modules.output import save_json
from reconkit.modules.logger import logger


def main():
    # Check command-line argument
    if len(sys.argv) != 2:
        print("ReconKit v1.0")
        print("Usage: python -m reconkit.main <domain>")
        print("Example: python -m reconkit.main example.com")
        return

    # Help
    if sys.argv[1] in ["--help", "-h"]:
        print("ReconKit v1.0")
        print("A lightweight reconnaissance tool.")
        print()
        print("Usage:")
        print("  reconkit <domain>")
        print()
        print("Example:")
        print("  reconkit example.com")
        return

    # Target validation
    target = validate_domain(sys.argv[1])

    if not target:
        print("[-] Invalid domain")
        return

    # Target validation
    target = validate_domain(sys.argv[1])

    if not target:
        print("[-] Invalid domain")
        return

    print("\n===================================")
    print("          ReconKit v1.0")
    print("===================================\n")

    print(f"[+] Target: {target}")
    results = {
        "target": target
    }

    logger.info("Target validated: %s", target)

    # IP Resolution
    print("\n[+] IP Resolution")

    ip = resolve_ip(target)

    if ip:
        print(f"    IP: {ip}")
        logger.info("IP resolved: %s", ip)
    else:
        print("    Failed")
        logger.warning("IP resolution failed for %s", target)

    results["ip"] = ip

    # DNS Lookup
    print("\n[+] DNS Lookup")

    dns_result = dns_lookup(target)

    if dns_result["hostname"]:
        print(f"    Hostname: {dns_result['hostname']}")

        if dns_result["addresses"]:
            print(
                f"    Addresses: "
                f"{', '.join(dns_result['addresses'])}"
            )

        logger.info("DNS lookup successful: %s", dns_result)

    else:
        print("    Failed")
        logger.warning("DNS lookup failed for %s", target)
    results["dns"] = dns_result

        # HTTP / HTTPS Information
    print("\n[+] HTTP/HTTPS Information")

    http_result = get_http_info(target)

    for scheme, info in http_result.items():




        print(f"    {scheme.upper()}:")

        if "error" in info:
            print(f"        Error: {info['error']}")
            logger.warning(
                "%s request failed: %s",
                scheme.upper(),
                info["error"]
            )

        else:
            print(f"        Status: {info['status_code']}")
            print(f"        Final URL: {info['final_url']}")
            print(f"        Server: {info['server']}")
            print(f"        Content-Type: {info['content_type']}")

            logger.info(
                "%s request successful: %s",
                scheme.upper(),
                info["status_code"]
            )

    results["http"] = http_result

    # HTTP Security Headers
    print("\n[+] HTTP Security Headers")

    security_url = f"https://{target}"

    header_result = check_security_headers(security_url)

    if "error" in header_result:
        print(f"    Error: {header_result['error']}")

        logger.warning(
            "Security header check failed: %s",
            header_result["error"]
        )

    else:
        for header, info in header_result.items():

            if info["present"]:
                print(f"    [+] {header}: Present")
                print(f"        Value: {info['value']}")

            else:
                print(f"    [-] {header}: Missing")
    results["security_headers"] = header_result
 
    # robots.txt
    print("\n[+] robots.txt")

    robots_result = check_robots(target)

    if "error" in robots_result:
        print(f"    Error: {robots_result['error']}")
        logger.warning(
            "robots.txt check failed: %s",
            robots_result["error"]
        )

    else:
        print(f"    URL: {robots_result['url']}")
        print(f"    Status: {robots_result['status_code']}")

        if robots_result["exists"]:
            print("    Found: Yes")
            print("    Content:")
            print(robots_result["content"])
        else:
            print("    Found: No")

    results["robots"] = robots_result

    # Technology Detection
    print("\n[+] Technology Detection")

    technology_url = f"https://{target}"

    technologies = detect_technology(technology_url)

    if technologies:
        for technology in technologies:
            print(f"    [+] {technology}")
    else:
        print("    No technology detected")

    results["technology"] = technologies

     # Port Checking
    print("\n[+] Port Checking")

    if ip:
        port_results = check_ports(ip)

        if port_results:
            for result in port_results:
                print(
                    f"    [+] Port {result['port']} "
                    f"({result['service']}): "
                    f"{result['state']}"
                )
        else:
            print("    No common open ports found")

        results["ports"] = port_results

    else:
        print("    Skipped: IP resolution failed")
        results["ports"] = []

    # Save JSON report
    print("\n[+] Saving Results")

    report_file = save_json(
        results,
        f"{target.replace('.', '_')}_report.json"
    )

    print(f"    Report saved: {report_file}")



if __name__ == "__main__":
    main()


