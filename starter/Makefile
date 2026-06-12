PYTHON ?= python3
CARGO ?= cargo


.PHONY: bootstrap test nextest cov mutants bacon tracey-web tracey-validate tracey-status ci clean

bootstrap:
	rustup component add llvm-tools-preview
	$(CARGO) install --locked cargo-nextest
	$(CARGO) install --locked cargo-llvm-cov
	$(CARGO) install --locked cargo-mutants
	$(CARGO) install --locked cargo-fuzz
	$(CARGO) install --locked bacon
	curl --proto '=https' --tlsv1.2 -LsSf https://github.com/bearcove/tracey/releases/latest/download/tracey-installer.sh | sh


test:
	$(PYTHON) scripts/dev.py test

nextest:
	$(PYTHON) scripts/dev.py nextest

cov:
	$(PYTHON) scripts/dev.py cov

mutants:
	$(PYTHON) scripts/dev.py mutants

tracey-status:
	tracey query status

tracey-validate:
	tracey query validate --deny warnings

tracey-web:
	tracey web --open

bacon:
	bacon

fuzz-init:
	cargo fuzz init

fuzz:
	cargo fuzz run classify

ci: cov mutants tracey-validate

clean:
	cargo clean
