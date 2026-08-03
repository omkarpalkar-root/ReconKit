import requests


SECURITY_HEADERS = [
    "Content-Security-Policy",
    "Strict-Transport-Security",
    "X-Content-Type-Options",
    "X-Frame-Options",
    "Referrer-Policy",
    "Permissions-Policy"
]


def check_security_headers(url):
    try:
        response = requests.get(
            url,
            timeout=5,
            headers={
                "User-Agent": "ReconKit/1.0"
            }
        )

        results = {}

        for header in SECURITY_HEADERS:
            value = response.headers.get(header)

            results[header] = {
                "present": value is not None,
                "value": value
            }

        return results

    except requests.RequestException as error:
        return {
            "error": str(error)
        }

