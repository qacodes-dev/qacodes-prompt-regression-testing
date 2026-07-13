# Troubleshooting

| Symptom | Fix |
|---|---|
| `ModuleNotFoundError: app` | Run from the repo root (`pyproject.toml` sets `pythonpath = ["."]`). |
| `No module named pytest` | `pip install pytest` (or `pip install -e ".[dev]"`). |
| `compare` exits non-zero | That's correct when the candidate regressed — read the `REGRESSED: ...` note. Use it to gate a model upgrade. |
| A real model's output fails `json_array` | The model wrapped JSON in prose/markdown; strip code fences before returning, or relax the check. |
| `no_invented_paths` false positive | Add the legitimate paths to the case's `allowed` list. |
