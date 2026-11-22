# Cold-Run Record

**Run date/time:** 2026-11-22 16:35 EST  
**Working directory:** `project-2-submission`  
**Python:** local system `python3` (3.13)

## Fresh-process checks

```text
$ python3 -m unittest -v
test_base_mechanics_candidate_and_weights ... ok
test_cost_reduces_net_but_not_gross_or_weights ... ok
test_driver_bounds_and_base_reset_are_visible ... ok
test_positive_reserve_is_infeasible ... ok

Ran 4 tests in 0.465s
OK
```

The app was then started in a separate fresh process with `python3 app.py`. A local request to `/?window=59&cost=0&haircut=0&reserve=3` returned HTTP 200 and rendered all of the following required markers:

```text
Meridian Investment Management Application
Reset to base
No feasible allocation
```

The base screen therefore loaded with the actual 3.0% reserve rule and correctly displayed the expected infeasibility. This check used only the versioned local CSV and standard-library Python; no package installation or data download occurred.
