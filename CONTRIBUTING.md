# Contributing to Random Decision Maker

Thank you for your interest in this project!

## Current Project Status

This is a **personal project** actively maintained by [PerryLink](https://github.com/PerryLink).
At this time, it is primarily developed and maintained by a single contributor (the author).

While external contributions are welcome, please note that response times may vary.

## Reporting Issues

If you find a bug or have a feature request:

1. Check the [existing issues](https://github.com/PerryLink/random-decision-maker/issues) to avoid duplicates.
2. Open a new issue with:
   - A clear, descriptive title
   - Steps to reproduce the problem (for bugs)
   - Expected vs. actual behavior
   - Your Python version and OS
   - Relevant error messages or logs

## Development Setup

### Prerequisites

- Python 3.10+
- [Poetry](https://python-poetry.org/docs/#installation)

### Steps

```bash
# 1. Fork and clone the repository
git clone https://github.com/PerryLink/random-decision-maker.git
cd random-decision-maker

# 2. Install dependencies (including dev dependencies)
poetry install

# 3. Activate the virtual environment
poetry shell

# 4. Verify your setup
poetry run pytest
```

## Code Standards

This project follows [PEP 8](https://peps.python.org/pep-0008/) Python style guidelines, enforced by:

- **Black** for code formatting (line length: 88)
- **Ruff** for linting

Before submitting code, run:

```bash
# Format code
poetry run black .

# Check for lint issues
poetry run ruff check .

# Run tests
poetry run pytest
```

Your code must pass all checks without errors.

## Submitting a Pull Request

1. Fork the repository and create a new branch from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes, following the code standards above.

3. Add or update tests as needed.

4. Commit your changes with a clear message:
   ```bash
   git commit -m "feat: add your feature description"
   ```

5. Push to your fork and open a Pull Request against the `main` branch.

6. In your PR description, explain:
   - What the change does
   - Why it's needed
   - How it was tested

## Questions

Feel free to reach out at [novelnexusai@outlook.com](mailto:novelnexusai@outlook.com) if you have any questions.
