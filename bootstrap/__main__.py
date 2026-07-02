import pulumi
import pulumi_aws as aws

config = pulumi.Config()

bucket_name = config.require("bucketName")
create_bucket = config.get_bool("createBucket") or False

if create_bucket:
    bucket = aws.s3.Bucket(
        "pulumi-state",
        bucket=bucket_name,
    )
else:
    bucket = aws.s3.get_bucket(bucket=bucket_name)

pulumi.export("bucket_name", bucket_name)