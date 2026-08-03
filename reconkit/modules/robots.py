import requests


def check_robots(domain):
    url = f"https://{domain}/robots.txt"

    try:
        response = requests.get(
            url,
            timeout=5,
            headers={
                "User-Agent": "ReconKit/1.0"
            }
        )

        return {
            "url": url,
            "status_code": response.status_code,
            "exists": response.status_code == 200,
            "content": response.text[:5000]
        }

    except requests.RequestException as error:
        return {
            "error": str(error)
        }
