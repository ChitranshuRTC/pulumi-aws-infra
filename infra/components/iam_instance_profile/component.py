import pulumi
import pulumi_aws as aws


class InstanceProfileComponent(
    pulumi.ComponentResource
):

    def __init__(
        self,
        name: str,
        role_name,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:InstanceProfileComponent",
            name,
            None,
            opts,
        )

        # Create Instance Profile

        self.instance_profile = aws.iam.InstanceProfile(
            f"{name}-instance-profile",

            role=role_name,

            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        # Outputs

        self.instance_profile_name = (
            self.instance_profile.name
        )

        self.instance_profile_arn = (
            self.instance_profile.arn
        )

        self.register_outputs(
            {
                "instance_profile_name":
                    self.instance_profile_name,

                "instance_profile_arn":
                    self.instance_profile_arn,
            }
        )