import pulumi
import pulumi_aws as aws


class EipComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:EipComponent",
            name,
            None,
            opts,
        )

        self.eip = aws.ec2.Eip(
            f"{name}-eip",
            domain="vpc",
            tags={
                "Name": f"{name}-eip"
            },
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        self.eip_id = self.eip.id
        self.allocation_id = self.eip.allocation_id
        self.public_ip = self.eip.public_ip

        self.register_outputs(
            {
                "eip_id": self.eip_id,
                "allocation_id": self.allocation_id,
                "public_ip": self.public_ip,
            }
        )