import pulumi
import pulumi_aws as aws

state_bucket = aws.s3.Bucket(
    "pulumi-state",
    bucket="rtc-pulumi-state-chitranshu-2026"
)

pulumi.export(
    "bucket_name",
    state_bucket.bucket
)
