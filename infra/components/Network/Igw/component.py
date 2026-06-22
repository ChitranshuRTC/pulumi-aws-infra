import pulumi
import pulumi_aws as aws

class IgwComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        vpc_id,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:IgwComponent",
            name,
            None,
            opts,
        )

        self.igw = aws.ec2.InternetGateway(
            f"{name}-igw",
            vpc_id=vpc_id,
            tags={
                "Name": f"{name}-igw"
            },
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        self.igw_id = self.igw.id

        self.register_outputs(
            {
                "igw_id": self.igw_id
            }
        )