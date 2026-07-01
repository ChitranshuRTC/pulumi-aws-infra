import pulumi_aws as aws


def create_encryption_config(
    kms_key_arn,
):
    """
    Create the encryption configuration for the EKS Cluster.

    Why do we need this?

    By default, Kubernetes stores Secrets inside etcd.
    Using AWS KMS ensures these Secrets are encrypted before
    they are stored.

    This is a recommended security practice for production EKS clusters.

    Args:
        kms_key_arn:
            ARN of the AWS KMS Key used for encryption.

    Returns:
        List of ClusterEncryptionConfigArgs
        which will be passed to aws.eks.Cluster().
    """

    return [

        # Encrypt Kubernetes Secrets using AWS KMS.
        # Only "secrets" resource type is currently supported by EKS.
        aws.eks.ClusterEncryptionConfigArgs(

            provider=aws.eks.ClusterEncryptionConfigProviderArgs(

                # KMS Key that will encrypt Kubernetes Secrets.
                key_arn=kms_key_arn,

            ),

            # Resources that should be encrypted.
            resources=[
                "secrets",
            ],
        )

    ]