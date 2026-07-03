import os

import pulumi
import pulumi_aws as aws

from common.config_loader import load_config

from components.Network.vpc import VpcComponent
from components.Network.subnet import SubnetComponent
from components.Network.Igw import IgwComponent
from components.Network.route_table import RouteTableComponent
from components.Network.route_table_association import RouteTableAssociationComponent
from components.Network.private_route_table import PrivateRouteTableComponent
from components.Network.Eip import EipComponent
from components.Network.nat import NatGatewayComponent
from components.iam_role import IamRoleComponent
from components.iam_instance_profile import InstanceProfileComponent
from components.security_group import SecurityGroupComponent
from components.storage.s3 import S3Component
from common.tags import get_common_tags






# --------------------------------------------------
# Load Configuration
# --------------------------------------------------

environment = os.getenv("ENV") or pulumi.get_stack()
config = load_config(environment)
project_name = config.get("project", {}).get("name", environment)
common_tags = get_common_tags(config)

aws_provider = aws.Provider(
    "aws-provider",
    region=config["aws"]["region"],
    profile=config["aws"]["profile"],
)

# --------------------------------------------------
# VPC
# --------------------------------------------------

vpc = VpcComponent(
    project_name,
    cidr_block=config["vpc"]["cidr"],
)

pulumi.export("vpc_id", vpc.vpc_id)

# --------------------------------------------------
# Public Subnets
# --------------------------------------------------

public_subnets = []

for index, cidr in enumerate(config["vpc"]["public_subnets"]):

    subnet = SubnetComponent(
        f"{project_name}-public-{index}",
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
        f"{project_name}-private-{index}",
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
    project_name,
    vpc_id=vpc.vpc_id,
)

# --------------------------------------------------
# Public Route Table
# --------------------------------------------------

public_route_table = RouteTableComponent(
    project_name,
    vpc_id=vpc.vpc_id,
    igw_id=igw.igw_id,
    cidr_block=config["vpc"]["internet_route"]["cidr"],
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

eip = EipComponent(project_name)

# --------------------------------------------------
# NAT Gateway
# --------------------------------------------------

nat_gateway = NatGatewayComponent(
    project_name,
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
    project_name,
    vpc_id=vpc.vpc_id,
    nat_gateway_id=nat_gateway.nat_gateway_id,
    cidr_block=config["vpc"]["internet_route"]["cidr"],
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
    project_name,
    service=config["iam"]["role"]["service"],
    managed_policies=config["iam"]["managed_policies"],
)

pulumi.export("iam_role_name", iam_role.role_name)
pulumi.export("iam_role_arn", iam_role.role_arn)

#------------------------------------------------------
# IAM Instance Profile
#------------------------------------------------------
instance_profile = InstanceProfileComponent(
    project_name,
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
    project_name,
    vpc_id=vpc.vpc_id,
    egress_rules=config["security_group"]["egress_rules"],
)   

pulumi.export(
    "security_group_id",
    security_group.security_group_id,
)

#--------------------------------------------------
#storagre s3
#--------------------------------------------------
s3_config = config.get("s3", {})

s3 = S3Component(
    name=f"{project_name}-storage",
    bucket_name=s3_config.get("bucket_name", f"{project_name}-storage-bucket"),
    versioning=s3_config.get("versioning", False),
    encryption=s3_config.get("encryption", "AES256"),
    force_destroy=s3_config.get("force_destroy", False),
    block_public_access=s3_config.get("block_public_access", True),
    tags=s3_config.get("tags", get_common_tags(config)),
)