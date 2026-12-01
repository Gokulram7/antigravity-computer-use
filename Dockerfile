# Build/introspection image for directories such as Glama.
# The server drives Windows apps (Win32, UI Automation), so it only SERVES on Windows 10/11.
# In this Linux image the CLI starts and answers --version/--help; real use needs Windows
# (see README: Install). A non-Windows `serve` exits with a clear message instead of crashing.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PIP_NO_CACHE_DIR=1
WORKDIR /app
COPY pyproject.toml README.md LICENSE ./
COPY src ./src
RUN pip install .

ENTRYPOINT ["windows-computer-use-mcp"]
CMD ["--version"]
