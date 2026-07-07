from pulumi import Config


def get_common_tags(config: Config):

    return {
        "Project": config.require("project"),
        "Environment": config.require("environment"),
        "ManagedBy": "Pulumi",
        "Component": "Bootstrap",
    }