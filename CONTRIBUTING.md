# Contributing

1. Open an issue that describes the change first.
2. Create a branch, keep each pull request to one topic.
3. Add or update a test in `tests/` for every function you change.
4. Run the checks before pushing:

```bash
pip install -r requirements-dev.txt
ruff check .
pytest -q
```

Use only made-up or clearly public, openly licensed example data, and say where it came from.
