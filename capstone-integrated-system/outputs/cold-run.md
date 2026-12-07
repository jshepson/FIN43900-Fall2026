# Cold-run record

**Run date:** 2026-12-06, local repository workspace

Commands run from `capstone-integrated-system`:

```sh
python3 -m unittest -v
python3 app.py
```

Result: all five regression tests passed. The standard-library WSGI server started at `http://127.0.0.1:8000`; an HTTP request returned 200 and the rendered base page contained the committee decision, as-of boundary, corporate DCF output, investment allocation gate, guarded AI output, and visible JSON result.

The final submitter should repeat this from a fresh terminal or clean-machine environment before submission and replace this record with the actual date and first-failure/resolution information, if any.
