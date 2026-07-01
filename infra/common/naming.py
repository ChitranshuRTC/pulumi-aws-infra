def generate_name(
    env: str,
    resource_type: str,
    resource_name: str,
):
    return f"{env}-{resource_type}-{resource_name}"