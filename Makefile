.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara172 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara172 demo

grafico:
	./bin/ara172 grafico assets/grafico.svg

serve:
	./bin/ara172 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara172 grafico /tmp/ara172-grafico-check.svg
	diff assets/grafico.svg /tmp/ara172-grafico-check.svg
	./bin/ara172 demo > /dev/null
	./bin/ara172 analisar exemplo/vendas-exemplo.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
