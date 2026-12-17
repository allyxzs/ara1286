.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara1286 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara1286 demo

grafico:
	./bin/ara1286 grafico assets/grafico.svg

serve:
	./bin/ara1286 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara1286 grafico /tmp/ara1286-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1286-grafico-check.svg
	./bin/ara1286 demo > /dev/null
	./bin/ara1286 diagnose exemplo/projetos.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
