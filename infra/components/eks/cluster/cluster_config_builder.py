import pulumi_aws as aws

from .constants import (
    DEFAULT_ENDPOINT_PRIVATE_ACCESS,
    DEFAULT_ENDPOINT_PUBLIC_ACCESS,
)


def create_vpc_config(
    subnet_ids: list,
    cluster_security_group_id,
    endpoint_public_access: bool = DEFAULT_ENDPOINT_PUBLIC_ACCESS,
    endpoint_private_access: bool = DEFAULT_ENDPOINT_PRIVATE_ACCESS,
):
    """
    Create the VPC configuration for the EKS Cluster.

    Args:
        subnet_ids: List of private subnet IDs.
        cluster_security_group_id: Security Group attached to the EKS Control Plane.
        endpoint_public_access: Enable Public API Endpoint.
        endpoint_private_access: Enable Private API Endpoint.

    Returns:
        aws.eks.ClusterVpcConfigArgs
    """

    return aws.eks.ClusterVpcConfigArgs(
        subnet_ids=subnet_ids,
        security_group_ids=[
            cluster_security_group_id,
        ],
        endpoint_public_access=endpoint_public_access,
        endpoint_private_access=endpoint_private_access,
    )
