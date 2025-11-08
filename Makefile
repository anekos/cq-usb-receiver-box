.PHONY: watch
watch:
	axe src/**/*.py -- uv run usb-receiver-box -- build --show

.PHONY: build
build:
	axe src/**/*.py -- uv run usb-receiver-box -- build
