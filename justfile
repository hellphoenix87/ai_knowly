set shell := ["cmd.exe", "/C"]
dev:
    pipenv run uvicorn app.main:app --reload

start:
    pipenv run uvicorn app.main:app

test:
    echo "No tests configured yet"