install:
	pip install -r requirements.txt

run:
	uvicorn app.main:app --reload

test:
	pytest

lint:
	ruff check app tests

security:
	bandit -r app -x tests

coverage:
	coverage run -m pytest && coverage report

docker-up:
	docker compose up --build
