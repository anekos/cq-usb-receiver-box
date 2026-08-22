.PHONY: interactive
interactive:
	uv run usb-receiver-box -- interactive

.PHONY: build
build:
	axe src/**/*.py -- uv run usb-receiver-box -- build

.PHONY: watch
watch:
	axe src/**/*.py -- uv run usb-receiver-box -- build --show

.PHONY: setup
setup:
	uv sync
	uv run pre-commit install
