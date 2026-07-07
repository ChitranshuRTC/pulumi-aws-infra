import json

import pulumi
import pulumi_aws as aws

from common.tags import get_common_tags

# --------------------------------------------------
# Pulumi Configuration
# --------------------------------------------------

config = pulumi.Config()

# --------------------------------------------------
# Common Tags
# --------------------------------------------------

common_tags = get_common_tags(config)

# --------------------------------------------------
# S3 Backend Configuration
# --------------------------------------------------

bucket_name = config.require("bucketName")
create_bucket = config.get_bool("createBucket") or False

if create_bucket:

    bucket = aws.s3.Bucket(
        "pulumi-state",
        bucket=bucket_name,
    )

else:

    bucket = aws.s3.get_bucket(
        bucket=bucket_name,
    )

# --------------------------------------------------
# KMS Configuration
# --------------------------------------------------

create_kms = config.get_bool("createKms") or False

kms_alias_name = config.require("kmsAlias")

kms_description = config.require("kmsDescription")

kms_deletion_window = config.get_int("kmsDeletionWindow") or 7

# --------------------------------------------------
# KMS Resources
# --------------------------------------------------

if create_kms:

    # ----------------------------------------------
    # Get Current AWS Account
    # ----------------------------------------------

    caller_identity = aws.get_caller_identity()

    # ----------------------------------------------
    # KMS Key Policy
    # ----------------------------------------------

    kms_policy = json.dumps(
        {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Sid": "EnableRootPermissions",
                    "Effect": "Allow",
                    "Principal": {
                        "AWS": (
                            f"arn:aws:iam::{caller_identity.account_id}:root"
                        )
                    },
                    "Action": "kms:*",
                    "Resource": "*",
                }
            ],
        }
    )

    # ----------------------------------------------
    # KMS Key
    # ----------------------------------------------

    kms_key = aws.kms.Key(
        "pulumi-secrets-key",

        description=kms_description,

        deletion_window_in_days=kms_deletion_window,

        enable_key_rotation=True,

        policy=kms_policy,

        tags=common_tags,
    )

    # ----------------------------------------------
    # KMS Alias
    # ----------------------------------------------

    kms_alias = aws.kms.Alias(
        "pulumi-secrets-alias",

        target_key_id=kms_key.key_id,

        name=kms_alias_name,
    )

# --------------------------------------------------
# Outputs
# --------------------------------------------------

pulumi.export(
    "bucket_name",
    bucket_name,
)

if create_kms:

    pulumi.export(
        "kms_key_arn",
        kms_key.arn,
    )

    pulumi.export(
        "kms_alias",
        kms_alias.name,
    )