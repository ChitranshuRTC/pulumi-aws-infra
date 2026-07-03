from typing import Dict


def get_common_tags(config: dict) -> Dict[str, str]:
    """
    Returns a common set of tags that will be applied
    to every AWS resource.
    """

    return {
        "Project": config["project"]["name"],
        "Environment": config["env"],
        "ManagedBy": "Pulumi",
    }
