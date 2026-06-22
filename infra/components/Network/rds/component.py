import pulumi
import pulumi_aws as aws    

class RdsComponent(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        db_instance_class: str,
        allocated_storage: int,
        db_name: str,
        username: str,
        password: str,
        subnet_group_name: str,
        vpc_security_group_ids: list,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:RdsComponent",
            name,
            None,
            opts,
        )

        self.rds_instance = aws.rds.Instance(
            f"{name}-rds",
            instance_class=db_instance_class,
            allocated_storage=allocated_storage,                    
            db_name=db_name,
            username=username,
            password=password,
            db_subnet_group_name=subnet_group_name,             
            vpc_security_group_ids=vpc_security_group_ids,
            tags={
                "Name": f"{name}-rds"
            },
            opts=pulumi.ResourceOptions(
                parent=self
            ),

        )   