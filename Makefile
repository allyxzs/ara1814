.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1814 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1814 demo
grafico:
	./bin/ara1814 grafico assets/grafico.svg
serve:
	./bin/ara1814 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1814 grafico /tmp/ara1814-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1814-grafico-check.svg
	./bin/ara1814 demo > /dev/null
	./bin/ara1814 convert exemplo/cambio.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
