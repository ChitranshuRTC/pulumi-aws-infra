#################################################
# Shell
#################################################

SHELL := /bin/bash

#################################################
# Environment
#################################################

ENV ?= dev

#################################################
# Configuration
#################################################

CONFIG_FILE := $(CURDIR)/config_env/$(ENV)/config.yaml

#################################################
# Bootstrap Outputs
#################################################

KMS_ALIAS := $(shell cd ../bootstrap && pulumi stack output kms_alias)
AWS_REGION := $(shell cd ../bootstrap && pulumi config get aws:region)

#################################################
# Validate
#################################################

pulumi/configure:

ifndef ENV
	@echo "ERROR: ENV not defined"
	@echo "Usage: make ENV=dev pulumi/preview"
	@exit 1
endif

ifeq (,$(wildcard $(CONFIG_FILE)))
	@echo "ERROR: Config file not found"
	@echo "$(CONFIG_FILE)"
	@exit 1
endif

ifeq ($(strip $(KMS_ALIAS)),)
	@echo "ERROR: Unable to read KMS Alias from bootstrap stack"
	@exit 1
endif

ifeq ($(strip $(AWS_REGION)),)
	@echo "ERROR: Unable to read AWS Region"
	@exit 1
endif

	@echo "Environment : $(ENV)"
	@echo "Config File : $(CONFIG_FILE)"
	@echo "AWS Region  : $(AWS_REGION)"
	@echo "KMS Alias   : $(KMS_ALIAS)"

#################################################
# Stack
#################################################

pulumi/stack: pulumi/configure
	@if pulumi stack select $(ENV) >/dev/null 2>&1; then \
		echo "Using existing stack: $(ENV)"; \
	else \
		echo "Creating new stack: $(ENV)"; \
		pulumi stack init $(ENV) \
			--secrets-provider="awskms://$(KMS_ALIAS)?region=$(AWS_REGION)"; \
	fi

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