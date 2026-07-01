import pulumi
import pulumi_aws as aws

from common.naming import generate_name
from common.tags import get_common_tags


class EksSecurityGroupComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        env: str,
        project: str,
        vpc_id,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:EksSecurityGroupComponent",
            name,
            None,
            opts,
        )

        # --------------------------------------------------
        # Names
        # --------------------------------------------------

        cluster_sg_name = generate_name(
            env,
            "eks",
            "cluster-sg",
        )

        node_sg_name = generate_name(
            env,
            "eks",
            "node-sg",
        )

        # --------------------------------------------------
        # Cluster Security Group
        # --------------------------------------------------

        self.cluster_security_group = aws.ec2.SecurityGroup(
            cluster_sg_name,
            description="Security Group for EKS Control Plane",
            vpc_id=vpc_id,
            tags=get_common_tags(
                env,
                project,
                cluster_sg_name,
            ),
            opts=pulumi.ResourceOptions(
                parent=self,
            ),
        )

        # --------------------------------------------------
        # Node Security Group
        # --------------------------------------------------

        self.node_security_group = aws.ec2.SecurityGroup(
            node_sg_name,
            description="Security Group for EKS Worker Nodes",
            vpc_id=vpc_id,
            tags=get_common_tags(
                env,
                project,
                node_sg_name,
            ),
            opts=pulumi.ResourceOptions(
                parent=self,
            ),
        )

        # --------------------------------------------------
        # Cluster SG Ingress
        # Worker Nodes -> API Server (443)
        # --------------------------------------------------

        aws.vpc.SecurityGroupIngressRule(
            f"{cluster_sg_name}-https",
            security_group_id=self.cluster_security_group.id,
            referenced_security_group_id=self.node_security_group.id,
            ip_protocol="tcp",
            from_port=443,
            to_port=443,
            description="Worker Nodes to EKS API Server",
            opts=pulumi.ResourceOptions(
                parent=self,
            ),
        )

        # --------------------------------------------------
        # Cluster SG Egress
        # --------------------------------------------------

        aws.vpc.SecurityGroupEgressRule(
            f"{cluster_sg_name}-egress",
            security_group_id=self.cluster_security_group.id,
            cidr_ipv4="0.0.0.0/0",
            ip_protocol="-1",
            description="Allow all outbound traffic",
            opts=pulumi.ResourceOptions(
                parent=self,
            ),
        )

        # --------------------------------------------------
        # Node SG Ingress
        # Node <-> Node Communication
        # --------------------------------------------------

        aws.vpc.SecurityGroupIngressRule(
            f"{node_sg_name}-node",
            security_group_id=self.node_security_group.id,
            referenced_security_group_id=self.node_security_group.id,
            ip_protocol="-1",
            description="Node to Node Communication",
            opts=pulumi.ResourceOptions(
                parent=self,
            ),
        )

        # --------------------------------------------------
        # Cluster -> Node (Kubelet)
        # --------------------------------------------------

        aws.vpc.SecurityGroupIngressRule(
            f"{node_sg_name}-kubelet",
            security_group_id=self.node_security_group.id,
            referenced_security_group_id=self.cluster_security_group.id,
            ip_protocol="tcp",
            from_port=10250,
            to_port=10250,
            description="EKS Control Plane to Kubelet",
            opts=pulumi.ResourceOptions(
                parent=self,
            ),
        )

        # --------------------------------------------------
        # Node SG Egress
        # --------------------------------------------------

        aws.vpc.SecurityGroupEgressRule(
            f"{node_sg_name}-egress",
            security_group_id=self.node_security_group.id,
            cidr_ipv4="0.0.0.0/0",
            ip_protocol="-1",
            description="Allow all outbound traffic",
            opts=pulumi.ResourceOptions(
                parent=self,
            ),
        )

        # --------------------------------------------------
        # Outputs
        # --------------------------------------------------

        self.cluster_security_group_id = self.cluster_security_group.id
        self.node_security_group_id = self.node_security_group.id

        self.register_outputs(
            {
                "cluster_security_group_id": self.cluster_security_group_id,
                "node_security_group_id": self.node_security_group_id,
            }
        )
