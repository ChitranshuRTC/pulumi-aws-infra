SHELL := /bin/bash

# Environment
ENV ?= dev

# Config Path
CONFIG_FILE := $(CURDIR)/config_env/$(ENV)/config.yaml# Validate Environment
#################################################

pulumi/configure:
ifndef ENV
	@echo "ENV not defined"
	@echo "Usage:"
	@echo "make ENV=dev pulumi/preview"
	@exit 1
endif

ifeq (,$(wildcard $(CONFIG_FILE)))
	@echo "Invalid environment: $(ENV)"
	@echo "Config file not found:"
	@echo "$(CONFIG_FILE)"
	@exit 1
endif

	@echo "Environment: $(ENV)"
	@echo "Config File: $(CONFIG_FILE)"

#################################################
# Pulumi Stack
#################################################

pulumi/stack: pulumi/configure
	@pulumi stack select $(ENV) || pulumi stack init $(ENV)

#################################################
# Preview
#################################################

pulumi/preview: pulumi/stack
	pulumi preview

#################################################
# Deploy
#################################################

pulumi/deploy: pulumi/stack
	pulumi up -y

#################################################
# Destroy
#################################################

pulumi/destroy: pulumi/stack
	pulumi destroy -y

#################################################
# Refresh
#################################################

pulumi/refresh: pulumi/stack
	pulumi refresh -y

#################################################
# Outputs
#################################################

pulumi/output: pulumi/stack
	pulumi stack output

#################################################
# Export State
#################################################

pulumi/export-state: pulumi/stack
	pulumi stack export > state-$(ENV).json