EXEC = docker exec -it 
LOGS = docker logs
ENV = --env-file .env
APP_FILE = docker_compose/app.yml
APP_CONTAINER = app-backend

.PHONY: build
build:
	docker compose -f ${APP_FILE} ${ENV} up --build -d

.PHONY: down
down:
	docker compose -f ${APP_FILE} ${ENV} down

.PHONY: shell
shell:
	${EXEC} ${APP_CONTAINER} bash

.PHONY: logs
logs:
	docker logs ${APP_CONTAINER} -f
