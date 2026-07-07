import pulumi
import pulumi_aws as aws


class PrivateRouteTableComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        vpc_id,
        nat_gateway_id,
        cidr_block: str = "0.0.0.0/0",
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:PrivateRouteTableComponent",
            name,
            None,
            opts,
        )

        self.route_table = aws.ec2.RouteTable(
            f"{name}-private-rt",
            vpc_id=vpc_id,
            routes=[
                aws.ec2.RouteTableRouteArgs(
                    cidr_block=cidr_block,
                    nat_gateway_id=nat_gateway_id,
                )
            ],
            tags={
                "Name": f"{name}-private-rt"
            },
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        self.route_table_id = self.route_table.id

        self.register_outputs(
            {
                "route_table_id": self.route_table_id
            }
        )