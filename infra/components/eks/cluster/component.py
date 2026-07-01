"""
EKS Cluster Component

Purpose:
Creates a production-ready Amazon EKS Control Plane.

Responsibilities:
- Create the EKS Cluster
- Configure Networking
- Enable Control Plane Logging
- Enable KMS Encryption
- Configure API Endpoint Access
- Export Cluster Outputs

Note:
This component creates only the EKS Control Plane.

Worker Nodes (Managed Node Groups) are created
using a separate component.
"""

import pulumi
import pulumi_aws as aws

from common.naming import generate_name
from common.tags import get_common_tags

from .encryption import create_encryption_config


class EksClusterComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        env: str,
        project: str,
        version: str,
        cluster_role_arn,
        subnet_ids,
        cluster_security_group_id,
        kms_key_arn,
        endpoint_private_access: bool,
        endpoint_public_access: bool,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:EksClusterComponent",
            name,
            None,
            opts,
        )

        # --------------------------------------------------
        # Generate a standard cluster name.
        #
        # Example:
        # dev-eks-cluster
        # --------------------------------------------------

        cluster_name = generate_name(
            env,
            "eks",
            "cluster",
        )

        # --------------------------------------------------
        # Configure networking for the EKS Control Plane.
        #
        # The Control Plane communicates with worker nodes
        # through these private subnets.
        # --------------------------------------------------

        vpc_config = aws.eks.ClusterVpcConfigArgs(

            subnet_ids=subnet_ids,

            security_group_ids=[
                cluster_security_group_id,
            ],

            endpoint_private_access=endpoint_private_access,

            endpoint_public_access=endpoint_public_access,
        )

        # --------------------------------------------------
        # Configure Kubernetes Secret encryption.
        #
        # Secrets stored inside etcd will be encrypted
        # using the AWS KMS Key.
        # --------------------------------------------------

        encryption_config = create_encryption_config(
            kms_key_arn,
        )

        # --------------------------------------------------
        # Enable Control Plane Logs.
        #
        # These logs are sent to CloudWatch and are useful
        # for auditing, troubleshooting and monitoring.
        # --------------------------------------------------

        enabled_cluster_logs = [
            "api",
            "audit",
            "authenticator",
            "controllerManager",
            "scheduler",
        ]

        # --------------------------------------------------
        # Create the Amazon EKS Control Plane.
        #
        # AWS manages the Control Plane. We only configure
        # its behaviour.
        # --------------------------------------------------

        self.cluster = aws.eks.Cluster(

            cluster_name,

            version=version,

            role_arn=cluster_role_arn,

            vpc_config=vpc_config,

            encryption_config=encryption_config,

            enabled_cluster_log_types=enabled_cluster_logs,

            tags=get_common_tags(
                env,
                project,
                cluster_name,
            ),

            opts=pulumi.ResourceOptions(
                parent=self,
            ),
        )