SHELL:=/bin/bash

pulumi/%:
ifndef ENV
	@echo "ENV not defined"
	@echo "Try: make ENV=dev pulumi/preview"
	@exit 1
endif

	@make ENV=$(ENV) -C $(CURDIR)/infra $@