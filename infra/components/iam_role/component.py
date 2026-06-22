import json

import pulumi
import pulumi_aws as aws


class IamRoleComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        service: str,
        managed_policies: list,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:IamRoleComponent",
            name,
            None,
            opts,
        )

        # --------------------------------------------------
        # IAM Role
        # --------------------------------------------------

        self.role = aws.iam.Role(
            f"{name}-role",

            assume_role_policy=json.dumps(
                {
                    "Version": "2012-10-17",
                    "Statement": [
                        {
                            "Effect": "Allow",
                            "Principal": {
                                "Service": service
                            },
                            "Action": "sts:AssumeRole",
                        }
                    ],
                }
            ),

            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        # --------------------------------------------------
        # Policy Attachments
        # --------------------------------------------------

        self.policy_attachments = []

        for index, policy_arn in enumerate(managed_policies):

            attachment = aws.iam.RolePolicyAttachment(
                f"{name}-policy-{index}",

                role=self.role.name,

                policy_arn=policy_arn,

                opts=pulumi.ResourceOptions(
                    parent=self
                ),
            )

            self.policy_attachments.append(
                attachment
            )

        # --------------------------------------------------
        # Outputs
        # --------------------------------------------------

        self.role_name = self.role.name

        self.role_arn = self.role.arn

        self.register_outputs(
            {
                "role_name": self.role_name,
                "role_arn": self.role_arn,
            }
        )