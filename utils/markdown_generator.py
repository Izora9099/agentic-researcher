import os
import re
from datetime import datetime


def generate_srs_markdown(srs_data, output_dir="outputs"):
    """
    Converts SRS JSON into a timestamped Markdown file.

    Args:
        srs_data (dict): The SRS JSON object
        output_dir (str): Directory to save the markdown file

    Returns:
        str: Path to the saved Markdown file
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    raw_title = srs_data.get("title", "SRS")
    slug = re.sub(r"[^\w\s-]", "", raw_title)
    slug = re.sub(r"[\s-]+", "_", slug).strip("_")
    filename = f"{slug}_SRS_{timestamp}.md"
    filepath = os.path.join(output_dir, filename)

    md = f"# {srs_data.get('title', 'SRS Document')}\n\n"
    md += f"## Introduction\n{srs_data.get('introduction', '')}\n\n"

    md += "## Functional Requirements\n"
    for idx, fr in enumerate(srs_data.get("functional_requirements", []), start=1):
        desc = fr.get("description", "") if isinstance(fr, dict) else str(fr)
        md += f"{idx}. {desc}\n"

    md += "\n## Non-Functional Requirements\n"
    for idx, nfr in enumerate(srs_data.get("non_functional_requirements", []), start=1):
        desc = nfr.get("description", "") if isinstance(nfr, dict) else str(nfr)
        md += f"{idx}. {desc}\n"

    md += "\n## Assumptions\n"
    for assumption in srs_data.get("assumptions", []):
        md += f"- {assumption}\n"

    md += "\n## Constraints\n"
    for constraint in srs_data.get("constraints", []):
        md += f"- {constraint}\n"

    md += "\n## References\n"
    for ref in srs_data.get("references", []):
        md += f"- {ref}\n"

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(md)

    return filepath
