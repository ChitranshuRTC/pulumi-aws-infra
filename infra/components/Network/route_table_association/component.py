import pulumi
import pulumi_aws as aws                  

class RouteTableAssociationComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        route_table_id,
        subnet_id,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:RouteTableAssociationComponent",
            name,
            None,
            opts,
        )

        self.association = aws.ec2.RouteTableAssociation(
            f"{name}-association",
            route_table_id=route_table_id,
            subnet_id=subnet_id,
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        self.association_id = self.association.id

        self.register_outputs(
            {
                "association_id": self.association_id
            }
        )   