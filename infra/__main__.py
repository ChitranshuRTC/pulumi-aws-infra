import pulumi
import pulumi_aws as aws

from common.config_loader import load_config

from infra.components.Network.vpc import VpcComponent
from components.Network.subnet import SubnetComponent
from infra.components.Network.Igw import IgwComponent
from infra.components.Network.route_table import RouteTableComponent
from infra.components.Network.route_table_association import RouteTableAssociationComponent
from infra.components.Network.private_route_table import PrivateRouteTableComponent
from infra.components.Network.Eip import EipComponent
from infra.components.Network.nat import NatGatewayComponent
from infra.components.iam_role import IamRoleComponent
from infra.components.iam_instance_profile import InstanceProfileComponent
from infra.components.security_group import SecurityGroupComponent

# --------------------------------------------------
# Load Configuration
# --------------------------------------------------

config = load_config("dev")

aws_provider = aws.Provider(
    "aws-provider",
    region=config["aws"]["region"],
    profile=config["aws"]["profile"],
)

# --------------------------------------------------
# VPC
# --------------------------------------------------

vpc = VpcComponent(
    "dev",
    cidr_block=config["vpc"]["cidr"],
)

pulumi.export("vpc_id", vpc.vpc_id)

# --------------------------------------------------
# Public Subnets
# --------------------------------------------------

public_subnets = []

for index, cidr in enumerate(config["vpc"]["public_subnets"]):

    subnet = SubnetComponent(
        f"public-{index}",
        vpc_id=vpc.vpc_id,
        cidr_block=cidr,
        availability_zone=config["vpc"]["availability_zones"][index],
        public=True,
    )

    public_subnets.append(subnet)

# --------------------------------------------------
# Private Subnets
# --------------------------------------------------

private_subnets = []

for index, cidr in enumerate(config["vpc"]["private_subnets"]):

    subnet = SubnetComponent(
        f"private-{index}",
        vpc_id=vpc.vpc_id,
        cidr_block=cidr,
        availability_zone=config["vpc"]["availability_zones"][index],
        public=False,
    )

    private_subnets.append(subnet)

# --------------------------------------------------
# Internet Gateway
# --------------------------------------------------

igw = IgwComponent(
    "dev",
    vpc_id=vpc.vpc_id,
)

# --------------------------------------------------
# Public Route Table
# --------------------------------------------------

public_route_table = RouteTableComponent(
    "dev",
    vpc_id=vpc.vpc_id,
    igw_id=igw.igw_id,
)

# --------------------------------------------------
# Route Table Association
# --------------------------------------------------

public_route_associations = []

for index, subnet in enumerate(public_subnets):

    association = RouteTableAssociationComponent(
        f"public-rta-{index}",
        subnet_id=subnet.subnet_id,
        route_table_id=public_route_table.route_table_id,
    )

    public_route_associations.append(association)

# --------------------------------------------------
# Elastic IP
# --------------------------------------------------

eip = EipComponent("dev")

# --------------------------------------------------
# NAT Gateway
# --------------------------------------------------

nat_gateway = NatGatewayComponent(
    "dev",
    subnet_id=public_subnets[0].subnet_id,
    allocation_id=eip.allocation_id,
)

# --------------------------------------------------
# Outputs
# --------------------------------------------------

pulumi.export("igw_id", igw.igw_id)
pulumi.export("public_route_table_id", public_route_table.route_table_id)
pulumi.export("nat_gateway_id", nat_gateway.nat_gateway_id)
pulumi.export("eip_public_ip", eip.public_ip)

#------------------------------------------------------
#private route table 
#------------------------------------------------------


private_route_table = PrivateRouteTableComponent(
    "dev",
    vpc_id=vpc.vpc_id,
    nat_gateway_id=nat_gateway.nat_gateway_id,
)

private_route_associations = []

for index, subnet in enumerate(private_subnets):

    association = RouteTableAssociationComponent(
        f"private-rta-{index}",
        subnet_id=subnet.subnet_id,
        route_table_id=private_route_table.route_table_id,
    )

    private_route_associations.append(association)

pulumi.export(
    "private_route_table_id",
    private_route_table.route_table_id,
)
#------------------------------------------------------
# IAM Role
#------------------------------------------------------


iam_role = IamRoleComponent(
    "dev",
    service=config["iam"]["role"]["service"],
    managed_policies=config["iam"]["managed_policies"],
)

pulumi.export("iam_role_name", iam_role.role_name)
pulumi.export("iam_role_arn", iam_role.role_arn)

#------------------------------------------------------
# IAM Instance Profile
#------------------------------------------------------
instance_profile = InstanceProfileComponent(
    "dev",
    role_name=iam_role.role_name,
)

#-----------------------------------------------------
#outputs
#------------------------------------------------------
pulumi.export(
    "instance_profile_name",
    instance_profile.instance_profile_name,
)

pulumi.export(
    "instance_profile_arn",
    instance_profile.instance_profile_arn,
)

# --------------------------------------------------
# Security Group
# --------------------------------------------------

security_group = SecurityGroupComponent(
    "dev",
    vpc_id=vpc.vpc_id,
    egress_rules=config["security_group"]["egress_rules"],
)   

pulumi.export(
    "security_group_id",
    security_group.security_group_id,
)
