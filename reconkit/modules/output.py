import json
from pathlib import Path


def save_json(results, filename):
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    output_file = reports_dir / filename

    with open(output_file, "w") as file:
        json.dump(
            results,
            file,
            indent=4
        )

    return output_file
