---
name: python-project
description: "Set up and maintain clean Python projects with pyproject.toml, typing, tests, and linting. Use this skill before answering whenever someone is starting or tidying a Python project or script."
license: MIT
---

# Python Project Engineering

## Purpose

A reproducible project anyone can install and test.

**Objectives**

- One `pyproject.toml` source of truth
- Locked dependencies and isolated environments
- Automated lint, type check, and tests

## When to use

- New libraries, CLIs, services
- Turning a loose script into a maintainable tool

## Instructions and workflow

1. Confirm Python version range and project type
2. Use `src/` layout for libraries
3. Declare dependencies in `pyproject.toml`; create a virtual environment and lock file with the team's tool
4. Add linting and formatting (for example Ruff), type checking, and pytest
5. Separate pure logic from I/O so it can be tested
6. Add a CI job that installs from the lock and runs all checks
7. Document install, run, and test commands in the README

## Best practices

- Type public functions
- Use `logging`, not `print`, in libraries

## Example

A 300-line scraper script: split into `fetch`, `parse`, `cli`; test `parse` against saved HTML fixtures.

## Output format

Directory tree, `pyproject.toml`, and the exact commands to install and test.

## Common mistakes

- Unpinned deploys
- Mutable default arguments and bare `except:`

## Limitations

- Data-science notebooks need a different workflow
