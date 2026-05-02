# Code Standards and Documentation Format

## Python Style

- Follow PEP 8.
- Maximum line length: 88.
- Use type hints for public functions and class methods.
- Keep functions focused and small.
- Use descriptive names for modules, classes, and variables.

## Linting and Formatting

- Formatter: Black.
- Linter: Ruff.
- Import order: stdlib, third-party, local.

## Logging Rules

- Use module-level loggers: `logging.getLogger(__name__)`.
- Do not log secrets or personal sensitive data.
- Use structured messages with context when possible.

## Testing Rules

- Framework: Pytest.
- Add tests for all new business logic.
- Keep tests deterministic and isolated.
- Name tests as `test_<behavior>.py` and functions as `test_<expected_result>`.

## Documentation Format

- Use Google-style docstrings.
- Every public function should include:
  - Summary line.
  - Args section.
  - Returns section.
  - Raises section when relevant.

Example:

```python
def rank_candidate(score: float) -> str:
    """Return candidate rank bucket.

    Args:
        score: Final candidate score in range [0, 1].

    Returns:
        Rank bucket label.

    Raises:
        ValueError: If score is outside [0, 1].
    """
```
