import re


def validate_domain(domain):
    domain = domain.strip().lower()

    if domain.startswith("http://"):
        domain = domain[7:]

    if domain.startswith("https://"):
        domain = domain[8:]

    domain = domain.split("/")[0]

    pattern = r"^(?=.{1,253}$)([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,63}$"

    if re.match(pattern, domain):
        return domain

    return None
