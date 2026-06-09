import pulumi
import pulumi_aws as aws
import pulumi

from common.config_loader import load_config
from components.vpc import VpcComponent
from components.subnet import SubnetComponent

config = load_config("dev")

aws_provider = aws.Provider(
    "aws-provider",
    region=config["aws"]["region"],
    profile=config["aws"]["profile"]
)

vpc = VpcComponent(
    "dev",
    cidr_block=config["vpc"]["cidr"]
)

pulumi.export("vpc_id", vpc.vpc_id)


public_subnets = []

for index, cidr in enumerate(config["vpc"]["public_subnets"]):

    subnet = SubnetComponent(
        f"public-{index}",
        vpc_id=vpc.vpc_id,
        cidr_block=cidr,
        availability_zone=config["vpc"]["availability_zones"][index],
        public=True
    )

    public_subnets.append(subnet)

    private_subnets = []

for index, cidr in enumerate(config["vpc"]["private_subnets"]):

    subnet = SubnetComponent(
        f"private-{index}",
        vpc_id=vpc.vpc_id,
        cidr_block=cidr,
        availability_zone=config["vpc"]["availability_zones"][index],
        public=False
    )

    private_subnets.append(subnet)












#from pathlib import Path
#import sys
#import importlib
#from typing import Callable


#def _load_config_loader() -> Callable[[str], dict]:
#	"""Return the `load_config` callable from `common.config_loader`.

#	Strategy:
#	1. Try importing `common.config_loader` (works when `pulumi` is on sys.path).
#	2. If that fails, add the local `pulumi/` package folder to `sys.path` and retry.
#	"""
##	try:
#		module = importlib.import_module("pulumi.common.config_loader")
##	except Exception:
#		# Fallback: try to import using a local package path by adding infra/pulumi to sys.path
#		pulumi_pkg = Path(__file__).resolve().parent / "pulumi"
#		if not pulumi_pkg.exists():
##				f"Could not import pulumi.common.config_loader and local pulumi package not found at {pulumi_pkg}"
#			)
#		sys.path.insert(0, str(pulumi_pkg))
#		try:
#			module = importlib.import_module("common.config_loader")
#			return module.load_config
#		except Exception as e:
####
#
#def main() -> None:
#	load_config = _load_config_loader()
#	config = load_config("dev")
#	print(config)


#if __name__ == "__main__":
#	main()