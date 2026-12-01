.PHONY: all help test

all help test:
	@$(MAKE) --no-print-directory -C examshell $@
