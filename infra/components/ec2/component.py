import pulumi
import pulumi_aws as aws


class Ec2Component(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        subnet_id,
        security_group_id,
        instance_profile_name,
        instance_type,
        root_volume_size,
        ami_owner,
        ami_name_filter,
        associate_public_ip_address: bool = False,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:Ec2Component",
            name,
            None,
            opts,
        )

        # ----------------------------------
        # Fetch Latest Ubuntu AMI
        # ----------------------------------

        ubuntu_ami = aws.ec2.get_ami(
            most_recent=True,
            owners=[ami_owner],
            filters=[
                aws.ec2.GetAmiFilterArgs(
                    name="name",
                    values=[ami_name_filter],
                )
            ],
        )

        # ----------------------------------
        # EC2 Instance
        # ----------------------------------

        self.instance = aws.ec2.Instance(
            f"{name}-instance",

            ami=ubuntu_ami.id,

            instance_type=instance_type,

            subnet_id=subnet_id,

            vpc_security_group_ids=[
                security_group_id
            ],

            iam_instance_profile=
                instance_profile_name,

            associate_public_ip_address=associate_public_ip_address,

            root_block_device={
                "volume_size": root_volume_size,
                "volume_type": "gp3",
            },

            tags={
                "Name": f"{name}-instance"
            },

            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        self.instance_id = self.instance.id
        self.private_ip = self.instance.private_ip

        self.register_outputs(
            {
                "instance_id": self.instance_id,
                "private_ip": self.private_ip,
            }
        )