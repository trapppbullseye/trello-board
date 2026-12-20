run:
	python3 trello_board.py

test:
	python3 tests/test_smoke.py

lint:
	python3 -m py_compile trello_board.py

.PHONY: run test lint
