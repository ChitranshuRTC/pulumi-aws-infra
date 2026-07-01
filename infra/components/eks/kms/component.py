import pulumi
import pulumi_aws as aws

from common.tags import get_common_tags
from common.naming import generate_name


class EksKmsComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        env: str,
        project: str,
        deletion_window_in_days: int = 30,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:EksKmsComponent",
            name,
            None,
            opts,
        )

        kms_name = generate_name(
            env,
            "eks",
            "kms"
        )

        self.kms_key = aws.kms.Key(
            kms_name,
            description="KMS key for EKS secrets encryption",
            deletion_window_in_days=deletion_window_in_days,
            enable_key_rotation=True,
            tags=get_common_tags(
                env,
                project,
                kms_name,
            ),
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        self.kms_alias = aws.kms.Alias(
            f"{kms_name}-alias",
            name=f"alias/{kms_name}",
            target_key_id=self.kms_key.key_id,
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        self.kms_key_arn = self.kms_key.arn

        self.register_outputs(
            {
                "kms_key_arn": self.kms_key_arn,
            }
        )