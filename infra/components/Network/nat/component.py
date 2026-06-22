import pulumi
import pulumi_aws as aws


class NatGatewayComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        subnet_id,
        allocation_id,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:NatGatewayComponent",
            name,
            None,
            opts,
        )

        self.nat_gateway = aws.ec2.NatGateway(
            f"{name}-nat",
            subnet_id=subnet_id,
            allocation_id=allocation_id,
            tags={
                "Name": f"{name}-nat"
            },
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        self.nat_gateway_id = self.nat_gateway.id

        self.register_outputs(
            {
                "nat_gateway_id": self.nat_gateway_id
            }
        )