FROM python:3.13-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

COPY pyproject.toml uv.lock README.md ./
COPY src ./src
COPY tests ./tests
COPY AGENTS.md .pre-commit-config.yaml ./

RUN uv sync --frozen --group dev

CMD ["uv", "run", "--no-sync", "pytest", "-q"]
