#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
engine="${CONTAINER_ENGINE:-podman}"
image="${DEV_CONTAINER_IMAGE:-solar-optimizer-dev}"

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

selinux_suffix=""
if [[ -e /sys/fs/selinux ]]; then
    selinux_suffix=":Z"
fi

pytest_args=(tests)
if (($# > 0)); then
    pytest_args=("$@")
fi

echo "Building $image from the repository (cached requirements layer)..."
"$engine" build \
    --file "$repo_root/.devcontainer/Dockerfile" \
    --tag "$image" \
    "$repo_root"

run_args=(
    run --rm
    --volume "${repo_root}:/workspace${selinux_suffix}"
    --workdir /workspace
)

if [[ "$engine" == podman ]]; then
    run_args+=(--userns=keep-id:uid=1000,gid=1000)
fi

echo "Running pytest in $image..."
"$engine" "${run_args[@]}" "$image" \
    python -m pytest \
    -qq \
    --timeout=9 \
    --durations=10 \
    -n auto \
    -o console_output_style=count \
    -p no:sugar \
    "${pytest_args[@]}"
