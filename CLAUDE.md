# textkit

Python 3.11 or later with no dependencies; tests use pytest (`python -m pip install pytest`).

- Code lives in `textkit/`, tests in `tests/`, one test file per module.
- Run `python -m pytest -q` before every commit; CI runs the same.
- Every public function has a type-annotated signature and a test.
- Never merge a PR, never force-push, never push to `main`: the owner merges.
