import pulumi
import pulumi_aws as aws


class S3Component(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:S3Component",
            name,
            None,
            opts,
        )

        self.bucket = aws.s3.Bucket(
            f"{name}-bucket",
            bucket=f"{name}-bucket",
            tags={
                "Name": f"{name}-bucket"
            },
            opts=pulumi.ResourceOptions(
                parent=self
            ),
        )

        self.bucket_name = self.bucket.bucket

        self.register_outputs(
            {
                "bucket_name": self.bucket_name
            }
        )       

        