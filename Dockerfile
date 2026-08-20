FROM python:3.13-slim

WORKDIR /app

# Install uv for reproducible dependency resolution.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Install runtime dependencies first so source-only changes reuse this layer.
COPY pyproject.toml uv.lock ./
RUN apt-get update \
    && apt-get install --yes --no-install-recommends build-essential \
    && uv sync --frozen --no-dev --extra miot --no-install-project \
    && apt-get purge --yes --auto-remove build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY . .

# Keep runtime state outside the image through the Compose bind mount.
RUN mkdir -p data/memory/users/default

EXPOSE 8080

HEALTHCHECK --interval=10s --timeout=5s --start-period=30s --retries=6 \
    CMD ["/app/.venv/bin/python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health', timeout=3)"]

CMD ["/app/.venv/bin/python", "-m", "core.main"]
