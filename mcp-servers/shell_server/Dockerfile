FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV UV_DEFAULT_INDEX=https://pypi.org/simple

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

COPY pyproject.toml ./pyproject.toml
COPY uv.lock ./uv.lock
RUN uv sync --frozen --no-install-project

COPY server.py ./server.py
COPY mcp_sdk_readme.md ./mcp_sdk_readme.md

RUN uv sync --frozen

CMD ["uv", "run", "server.py"]
