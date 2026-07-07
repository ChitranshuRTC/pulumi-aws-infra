import pulumi
import pulumi_aws as aws


class S3Component(pulumi.ComponentResource):

    def __init__(
        self,
        name: str,
        bucket_name: str,
        versioning: bool,
        encryption: str,
        force_destroy: bool,
        block_public_access: bool,
        tags: dict,
        opts: pulumi.ResourceOptions = None,
    ):

        super().__init__(
            "custom:components:S3Component",
            name,
            None,
            opts,
        )

        # --------------------------------------------------
        # S3 Bucket
        # --------------------------------------------------

        self.bucket = aws.s3.Bucket(
            f"{name}-bucket",

            bucket=bucket_name,

            force_destroy=force_destroy,

            tags=tags,

            opts=pulumi.ResourceOptions(
                parent=self,
            ),
        )

        # --------------------------------------------------
        # Outputs
        # --------------------------------------------------

        self.bucket_id = self.bucket.id

        self.bucket_name = self.bucket.bucket

        self.bucket_arn = self.bucket.arn

        self.register_outputs(
            {
                "bucket_id": self.bucket_id,
                "bucket_name": self.bucket_name,
                "bucket_arn": self.bucket_arn,
            }
        )