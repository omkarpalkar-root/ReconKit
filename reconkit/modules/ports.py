import socket


COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    5432: "PostgreSQL",
    8080: "HTTP"
}


def check_ports(ip):
    results = []

    for port, service in COMMON_PORTS.items():

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(0.5)

        try:
            result = sock.connect_ex(
                (ip, port)
            )

            if result == 0:
                results.append({
                    "port": port,
                    "service": service,
                    "state": "open"
                })

        finally:
            sock.close()

    return results
