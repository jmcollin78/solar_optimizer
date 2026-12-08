FROM python:3.14-bookworm

USER root
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg libturbojpeg0-dev git curl jq vim && rm -rf /var/lib/apt/lists/*

# Install project and test dependencies in a separate cached layer. Rebuild the
# image when either requirements file changes; source-code edits reuse this layer.
WORKDIR /tmp/requirements
COPY requirements_dev.txt requirements_test.txt ./
RUN python -m pip install --no-cache-dir -r requirements_test.txt

RUN useradd -ms /bin/bash vscode
USER vscode

ENV PATH=/home/vscode/.local/bin:$PATH

WORKDIR /workspace
