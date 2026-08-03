import requests


def get_http_info(domain):
    results = {}

    for scheme in ["https", "http"]:
        url = f"{scheme}://{domain}"

        try:
            response = requests.get(
                url,
                timeout=5,
                allow_redirects=True,
                headers={
                    "User-Agent": "ReconKit/1.0"
                }
            )

            results[scheme] = {
                "status_code": response.status_code,
                "final_url": response.url,
                "server": response.headers.get("Server"),
                "content_type": response.headers.get(
                    "Content-Type"
                )
            }

        except requests.RequestException as error:
            results[scheme] = {
                "error": str(error)
            }

    return results
