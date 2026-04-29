import os
import re
from datetime import datetime

def generate_srs_markdown(srs_data, output_dir="outputs"):
    """
    Converts SRS JSON into a Markdown file with enhancements:
    - Adds timestamp to avoid overwriting
    - Dynamically formats functional and non-functional requirements
    - Produces clean, professional Markdown
    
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

    md_content = f"# {srs_data.get('title', 'SRS Document')}\n\n"
    md_content += f"## Introduction\n{srs_data.get('introduction', '')}\n\n"

    # Functional Requirements
    md_content += "## Functional Requirements\n"
    fr_list = srs_data.get("functional_requirements", [])
    if fr_list:
        for idx, fr in enumerate(fr_list, start=1):
            desc = fr.get('description', '') if isinstance(fr, dict) else str(fr)
            md_content += f"{idx}. {desc}\n"
    else:
        # fallback to string section if array not present
        md_content += srs_data.get("functional_requirements_section", "") + "\n"

    # Non-Functional Requirements
    md_content += "\n## Non-Functional Requirements\n"
    nfr_list = srs_data.get("non_functional_requirements", [])
    if nfr_list:
        for idx, nfr in enumerate(nfr_list, start=1):
            desc = nfr.get('description', '') if isinstance(nfr, dict) else str(nfr)
            md_content += f"{idx}. {desc}\n"
    else:
        md_content += srs_data.get("non_functional_requirements_section", "") + "\n"

    # Assumptions
    md_content += "\n## Assumptions\n"
    assumptions_list = srs_data.get("assumptions", [])
    if assumptions_list:
        for assumption in assumptions_list:
            md_content += f"- {assumption}\n"
    else:
        md_content += srs_data.get("assumptions_section", "") + "\n"

    # Constraints
    md_content += "\n## Constraints\n"
    constraints_list = srs_data.get("constraints", [])
    if constraints_list:
        for constraint in constraints_list:
            md_content += f"- {constraint}\n"
    else:
        md_content += srs_data.get("constraints_section", "") + "\n"

    # References
    md_content += "\n## References\n"
    md_content += srs_data.get("references_section", "") + "\n"

    # Write to file
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(md_content)

    return filepath
