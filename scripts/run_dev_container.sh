#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
engine="${CONTAINER_ENGINE:-podman}"
image="${DEV_CONTAINER_IMAGE:-solar-optimizer-dev}"
port="${DEV_CONTAINER_PORT:-9123}"

case "$engine" in
    podman|docker) ;;
    *)
        echo "CONTAINER_ENGINE must be either 'podman' or 'docker'." >&2
        exit 1
        ;;
esac

if ! command -v "$engine" >/dev/null 2>&1; then
    echo "Container engine '$engine' was not found. Install Podman or set CONTAINER_ENGINE=docker." >&2
    exit 1
fi

if [[ ! "$port" =~ ^[0-9]+$ ]]; then
    echo "DEV_CONTAINER_PORT must be a port number." >&2
    exit 1
fi

selinux_suffix=""
if [[ -e /sys/fs/selinux ]]; then
    selinux_suffix=":Z"
fi

echo "Building $image from the repository (cached requirements layer)..."
"$engine" build \
    --file "$repo_root/.devcontainer/Dockerfile" \
    --tag "$image" \
    "$repo_root"

run_args=(
    run --rm -it
    --publish "127.0.0.1:${port}:8123"
    --volume "${repo_root}:/workspace${selinux_suffix}"
    --workdir /workspace
)

if [[ "$engine" == podman ]]; then
    run_args+=(--userns=keep-id:uid=1000,gid=1000)
fi

if [[ -n "${COPILOT_AGENTS_DIR:-}" ]]; then
    if [[ ! -d "$COPILOT_AGENTS_DIR" ]]; then
        echo "COPILOT_AGENTS_DIR must point to an existing directory." >&2
        exit 1
    fi
    agents_dir="$(cd -- "$COPILOT_AGENTS_DIR" && pwd)"
    agents_volume_suffix=":ro"
    if [[ -n "$selinux_suffix" ]]; then
        agents_volume_suffix=":ro,Z"
    fi
    run_args+=(
        --volume "${agents_dir}:/home/vscode/.copilot/agents${agents_volume_suffix}"
    )
    echo "Mounting optional Copilot agents directory read-only: $agents_dir"
fi

echo "Starting Home Assistant at http://localhost:${port} (Ctrl+C to stop)."
"$engine" "${run_args[@]}" "$image" \
    bash -lc 'test -w /workspace || { echo "/workspace is not writable by the container user" >&2; exit 1; }; exec ./container start'
