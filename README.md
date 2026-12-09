# dsa-playground

DSA practice in more than one language. Each language is its own application in its own folder; notes are shared.

| Folder | What | Run |
|---|---|---|
| `csharp/` | .NET 6 console app (`Learning.sln`) | `cd csharp; dotnet run` |
| `python/` | Python 3.13 package `dsa` + pytest tests | see below |
| `Notes/` | Language-agnostic notes and problem lists | |

Both apps use the same folder names (snake_case in Python): `algorithms`, `data_structures`, `leetcode`, `my_samples`, `utils`.

## Python setup (once)

```powershell
cd python
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

Then `python main.py` to run scratch code, `pytest` to run tests.

## Adding another language

Add a new top-level folder (for example `java/`), mirror the same subfolders, and add a row to the table above.
