import requests


def detect_technology(url):
    try:
        response = requests.get(
            url,
            timeout=5,
            headers={
                "User-Agent": "ReconKit/1.0"
            }
        )

        headers = response.headers

        technologies = []

        server = headers.get("Server")
        powered_by = headers.get("X-Powered-By")

        if server:
            technologies.append(
                f"Server: {server}"
            )

        if powered_by:
            technologies.append(
                f"Powered-By: {powered_by}"
            )

        cookies = response.headers.get("Set-Cookie", "")

        if "PHPSESSID" in cookies:
            technologies.append("PHP")

        if "ASP.NET" in cookies:
            technologies.append("ASP.NET")

        if "JSESSIONID" in cookies:
            technologies.append("Java/JSP")

        return technologies

    except requests.RequestException as error:
        return [f"Error: {error}"]
