import pulumi
import pulumi_aws as aws


class SecurityGroupComponent(
    pulumi.ComponentResource
):

    def __init__(
        self,
        name: str,
        vpc_id,
        egress_rules,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:SecurityGroupComponent",
            name,
            None,
            opts,
        )

        # --------------------------------------------------
        # Security Group
        # --------------------------------------------------

        self.security_group = aws.ec2.SecurityGroup(
            f"{name}-sg",

            vpc_id=vpc_id,

            description=(
                f"{name} security group"
            ),

            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        # --------------------------------------------------
        # Egress Rules
        # --------------------------------------------------

        self.egress_rules = []

        for index, rule in enumerate(
            egress_rules
        ):

            egress_rule = (
                aws.vpc.SecurityGroupEgressRule(
                    f"{name}-egress-{index}",

                    security_group_id=
                        self.security_group.id,

                    cidr_ipv4=
                        rule["cidr_blocks"][0],

                    ip_protocol=
                        rule["protocol"],

                    from_port=
                        rule["from_port"],

                    to_port=
                        rule["to_port"],

                    description=
                        rule["description"],

                    opts=pulumi.ResourceOptions(
                        parent=self
                    ),
                )
            )

            self.egress_rules.append(
                egress_rule
            )

        self.security_group_id = (
            self.security_group.id
        )

        self.register_outputs(
            {
                "security_group_id":
                    self.security_group_id
            }
        )