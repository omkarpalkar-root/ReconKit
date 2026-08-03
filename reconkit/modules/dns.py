import socket


def dns_lookup(domain):
    try:
        hostname, aliases, addresses = socket.gethostbyname_ex(domain)

        return {
            "hostname": hostname,
            "aliases": aliases,
            "addresses": addresses
        }

    except socket.gaierror:
        return {
            "hostname": None,
            "aliases": [],
            "addresses": []
        }
