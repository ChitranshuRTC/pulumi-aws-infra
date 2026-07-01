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
from components.ec2 import Ec2Component
from components.eks.iam.component import EksIamComponent
from components.eks.kms.component import EksKmsComponent
from components.eks.security_group.component import EksSecurityGroupComponent
from common.tags import get_common_tags


# --------------------------------------------------
# Environment
# --------------------------------------------------

environment = os.getenv("ENV", "dev")

# --------------------------------------------------
# Load Configuration
# --------------------------------------------------

config = load_config(environment)

# --------------------------------------------------
# VPC
# --------------------------------------------------

vpc = VpcComponent(
    config["env"],
    cidr_block=config["vpc"]["cidr"],
)

#------------------------------------------------------
# VPC Outputs
#------------------------------------------------------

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
    config["env"],
    vpc_id=vpc.vpc_id,
)

# --------------------------------------------------
# Public Route Table
# --------------------------------------------------

public_route_table = RouteTableComponent(
    config["env"],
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

eip = EipComponent(config["env"])

# --------------------------------------------------
# NAT Gateway
# --------------------------------------------------

nat_gateway = NatGatewayComponent(
    config["env"],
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
    config["env"],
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
    config["env"],
    service=config["iam"]["role"]["service"],
    managed_policies=config["iam"]["managed_policies"],
)

pulumi.export("iam_role_name", iam_role.role_name)
pulumi.export("iam_role_arn", iam_role.role_arn)

#------------------------------------------------------
# IAM Instance Profile
#------------------------------------------------------
instance_profile = InstanceProfileComponent(
    config["env"],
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
    config["env"],
    vpc_id=vpc.vpc_id,
    egress_rules=config["security_group"]["egress_rules"],
)   

pulumi.export(
    "security_group_id",
    security_group.security_group_id,
)

# --------------------------------------------------
# Ec2 Instance
# --------------------------------------------------

ec2 = Ec2Component(
    config["env"],

    subnet_id=
        private_subnets[
            config["ec2"]["subnet_index"]
        ].subnet_id,

    security_group_id=
        security_group.security_group_id,

    instance_profile_name=
        instance_profile.instance_profile_name,

    instance_type=
        config["ec2"]["instance_type"],

    root_volume_size=
        config["ec2"]["root_volume_size"],

    ami_owner=
        config["ec2"]["ami"]["owners"][0],

    ami_name_filter=
        config["ec2"]["ami"]["name_filter"],

    associate_public_ip=
        config["ec2"]["associate_public_ip"],
)

# --------------------------------------------------
# Ec2 Outputs
# --------------------------------------------------

pulumi.export(
    "instance_id",
    ec2.instance_id,
)

pulumi.export(
    "private_ip",
    ec2.private_ip,
)

pulumi.export(
    "ami_id",
    ec2.ami_id,
)

#--------------------------------------------------
# eks-iam 
#-------------------------------------------------

eks_iam = EksIamComponent(
    "eks-iam",
    env=config["env"],
    project=config["project"]["name"],
)

#--------------------------------------------------
# kms   
#-------------------------------------------------
eks_kms = EksKmsComponent(
    "eks-kms",
    env=config["env"],
    project=config["project"]["name"],
    deletion_window_in_days=config["eks"]["kms"]["deletion_window_in_days"],
)

#--------------------------------------------------
# Kms Outputs
#-------------------------------------------------

pulumi.export(
    "eks_kms_key_arn",
    eks_kms.kms_key_arn
)

#--------------------------------------------------
# eks security group
#-------------------------------------------------

eks_security_group = EksSecurityGroupComponent(
    "eks-security-group",
    env=config["env"],
    project=config["project"]["name"],
    vpc_id=vpc.vpc_id,
)


pulumi.export(
    "eks_cluster_security_group_id",
    eks_security_group.cluster_security_group_id,
)

pulumi.export(
    "eks_node_security_group_id",
    eks_security_group.node_security_group_id,
)