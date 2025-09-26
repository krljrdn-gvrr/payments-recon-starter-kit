install:
	pip install -r requirements.txt

run:
	python backend/manage.py runserver

test:
	pytest -v

docker-build:
	docker build -t payments-recon .

docker-up:
	docker-compose up --build
