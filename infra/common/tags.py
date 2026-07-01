def get_common_tags(config: dict) -> dict:
    """
    Generate common AWS tags for all resources.
    """

    return {
        "Environment": config["env"],
        "Project": config["project"],
        "ManagedBy": "Pulumi",
    }