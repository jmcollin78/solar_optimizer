# Contribution guidelines

Contributing to this project should be as easy and transparent as possible, whether it's:

- Reporting a bug
- Discussing the current state of the code
- Submitting a fix
- Proposing new features

## Github is used for everything

Github is used to host code, to track issues and feature requests, as well as accept pull requests.

Pull requests are the best way to propose changes to the codebase.

1. Fork the repo and create your branch from `master`.
2. If you've changed something, update the documentation.
3. Make sure your code lints (using black).
4. Test you contribution.
5. Issue that pull request!

## Any contributions you make will be under the MIT Software License

In short, when you submit code changes, your submissions are understood to be under the same [MIT License](http://choosealicense.com/licenses/mit/) that covers the project. Feel free to contact the maintainers if that's a concern.

## Report bugs using Github's [issues](../../issues)

GitHub issues are used to track public bugs.
Report a bug by [opening a new issue](../../issues/new/choose); it's that easy!

## Write bug reports with detail, background, and sample code

**Great Bug Reports** tend to have:

- A quick summary and/or background
- Steps to reproduce
  - Be specific!
  - Give sample code if you can.
- What you expected would happen
- What actually happens
- Notes (possibly including why you think this might be happening, or stuff you tried that didn't work)

People *love* thorough bug reports. I'm not even kidding.

## Use a Consistent Coding Style

Use [black](https://github.com/ambv/black) to make sure the code follows the style.

## Test your code modification

This custom component is based on best practices described here [integration_blueprint template](https://github.com/custom-components/integration_blueprint).

It comes with development environment in a container, easy to launch
if you use Visual Studio Code. With this container you will have a stand alone
Home Assistant instance running and already configured with the included
[`.devcontainer/configuration.yaml`](./.devcontainer/configuration.yaml)
file.

### Run the development container without VS Code

You need Podman (recommended on Rocky Linux) or Docker. From the repository root, build and start the development container with:

```bash
bash scripts/run_dev_container.sh
```

The script builds the image and starts Home Assistant at <http://localhost:9123>. Project and test dependencies are installed during the image build from `requirements_test.txt` (which includes `requirements_dev.txt`); Docker/Podman caches this layer, and rebuilds it if either requirements file changes. Press `Ctrl+C` to stop Home Assistant and the container. The script uses Podman by default; select Docker with `CONTAINER_ENGINE=docker bash scripts/run_dev_container.sh`.

The standalone script does not use `.devcontainer/devcontainer.json`. Its `/Users/jmcollin/.copilot/agents` mount is therefore not applied. To mount your own existing agents directory read-only, set `COPILOT_AGENTS_DIR`, for example:

```bash
COPILOT_AGENTS_DIR="$HOME/.copilot/agents" bash scripts/run_dev_container.sh
```

### Run the Python tests in a container

From the repository root, run:

```bash
bash scripts/run_tests_in_container.sh
```

This builds the same `solar-optimizer-dev` image used by the development container, then runs pytest in a separate temporary container without starting Home Assistant. Podman/Docker reuses the cached image layers; the requirements layer is rebuilt when either requirements file changes. To run a specific test file, pass it as an argument, for example `bash scripts/run_tests_in_container.sh tests/test_battery.py`. Podman is used by default; select Docker with `CONTAINER_ENGINE=docker bash scripts/run_tests_in_container.sh`.

Starting Home Assistant creates or updates the local `config/` directory. The startup script also synchronizes the development dashboards, so review `git status` after stopping the container.

## License

By contributing, you agree that your contributions will be licensed under its MIT License.
