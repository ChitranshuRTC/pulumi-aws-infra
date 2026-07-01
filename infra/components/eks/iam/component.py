import json

import pulumi
import pulumi_aws as aws

from infra.common.tags import get_common_tags
from common.naming import generate_name

"""
EKS IAM Component

Purpose:
Creates the IAM Roles required for Amazon EKS.

Resources Created:
- EKS Cluster IAM Role
- EKS Worker Node IAM Role

Why?

Amazon EKS uses different IAM Roles for the Control Plane
and the Worker Nodes.

Keeping them separate follows AWS security best practices
and the Principle of Least Privilege.
"""
class EksIamComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        env: str,
        project: str,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:EksIamComponent",
            name,
            None,
            opts,
        )

        # --------------------------
        # Cluster Role
        # --------------------------

        cluster_role_name = generate_name(
            env,
            "eks",
            "cluster-role"
        )

        self.cluster_role = aws.iam.Role(
            cluster_role_name,
            assume_role_policy=json.dumps({
                "Version": "2012-10-17",
                "Statement": [
                    {
                        "Action": "sts:AssumeRole",
                        "Principal": {
                            "Service": "eks.amazonaws.com"
                        },
                        "Effect": "Allow"
                    }
                ]
            }),
            tags=get_common_tags(
                env,
                project,
                cluster_role_name,
            ),
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        aws.iam.RolePolicyAttachment(
            f"{cluster_role_name}-policy",
            role=self.cluster_role.name,
            policy_arn="arn:aws:iam::aws:policy/AmazonEKSClusterPolicy",
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        # --------------------------
        # Node Role
        # --------------------------

        node_role_name = generate_name(
            env,
            "eks",
            "node-role"
        )

        self.node_role = aws.iam.Role(
            node_role_name,
            assume_role_policy=json.dumps({
                "Version": "2012-10-17",
                "Statement": [
                    {
                        "Action": "sts:AssumeRole",
                        "Principal": {
                            "Service": "ec2.amazonaws.com"
                        },
                        "Effect": "Allow"
                    }
                ]
            }),
            tags=get_common_tags(
                env,
                project,
                node_role_name,
            ),
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        node_policies = [
            "arn:aws:iam::aws:policy/AmazonEKSWorkerNodePolicy",
            "arn:aws:iam::aws:policy/AmazonEKS_CNI_Policy",
            "arn:aws:iam::aws:policy/AmazonEC2ContainerRegistryReadOnly",
        ]

        for index, policy in enumerate(node_policies):

            aws.iam.RolePolicyAttachment(
                f"{node_role_name}-{index}",
                role=self.node_role.name,
                policy_arn=policy,
                opts=pulumi.ResourceOptions(
                    parent=self
                ),
            )

        self.cluster_role_arn = self.cluster_role.arn
        self.node_role_arn = self.node_role.arn

        self.register_outputs(
            {
                "cluster_role_arn": self.cluster_role_arn,
                "node_role_arn": self.node_role_arn,
            }
        )
        