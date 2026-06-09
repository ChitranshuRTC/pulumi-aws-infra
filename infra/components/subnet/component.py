import pulumi
import pulumi_aws as aws


class SubnetComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        vpc_id,
        cidr_block: str,
        availability_zone: str,
        public: bool = False,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:SubnetComponent",
            name,
            None,
            opts,
        )

        self.subnet = aws.ec2.Subnet(
            f"{name}-subnet",
            vpc_id=vpc_id,
            cidr_block=cidr_block,
            availability_zone=availability_zone,
            map_public_ip_on_launch=public,
            tags={
                "Name": f"{name}-subnet"
            },
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        self.subnet_id = self.subnet.id

        self.register_outputs(
            {
                "subnet_id": self.subnet_id
            }
        )