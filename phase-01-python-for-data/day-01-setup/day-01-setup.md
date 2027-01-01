# Day 1: Setup

**Phase:** Phase 1: Python for Data (Days 1–10)

- **Learn:** virtual environments, `uv` or `pip`, Jupyter, VS Code notebooks, Git for ML (never commit data or secrets).
- **Practice:** create a project `ml-journey`. Install `numpy pandas matplotlib scikit-learn jupyter`. Push it to GitHub.
- **Test:** (1) Why use a virtual environment? (2) What is a notebook good for? (3) Where do API keys go?
- **Answers:** (1) Separate package versions per project. (2) Exploring data step by step. (3) Environment variables or a secret manager.
- **Real use:** teams explore in notebooks, then move working code into `.py` modules.

---

## Detailed Notes

### 1. Node.js / TypeScript → Python Cheat Sheet

| Node.js / TypeScript | Python (modern `uv`) | What it does |
|---|---|---|
| `nvm` | `uv python` | Installs & switches runtime versions |
| `pnpm` / `npm` | `uv` (older: `pip`) | Installs & manages packages |
| `package.json` | `pyproject.toml` | Project metadata, Python version, dependencies |
| `pnpm-lock.yaml` | `uv.lock` | Exact locked dependency versions (reproducible builds) |
| `node_modules/` | `.venv/` | Isolated per-project packages (never commit) |
| `npx <tool>` | `uv run <tool>` | Runs commands using the project's environment |
| `.nvmrc` | `.python-version` | Pins the Python version for the repo |
| `.env` | `.env` | Local secrets / API keys (never commit) |

---

### 2. Install `uv` and Python

`uv` manages both Python versions and packages, so you don't need Homebrew just to get a modern Python.

```bash
# Install uv (macOS / Linux)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Load uv into your current terminal (or open a new terminal)
source "$HOME/.local/bin/env"

# Verify uv
uv --version

# Optional: pre-install Python 3.12 (uv also downloads it automatically when needed)
uv python install 3.12
uv python list --only-installed
```

---

### 3. Initialize a Project

**Option A — create a brand-new project folder:**

```bash
uv init ml-journey --python 3.12
cd ml-journey
```

**Option B — initialize inside an existing folder/repo (what we did here):**

```bash
cd AI-ML-LEARN
uv init --python 3.12
```

*(By default `uv init` creates a package layout with `src/`. If you only want scripts/notebooks without a package, you can pass `--bare` or `--no-package`.)*

**What gets created:**

- [`.python-version`](../../.python-version) — pins `3.12`
- [`pyproject.toml`](../../pyproject.toml) — project name, `requires-python = ">=3.12"`, `dependencies`, and `[project.scripts]`
- [`src/ai_ml_learn/__init__.py`](../../src/ai_ml_learn/__init__.py) — Python package source code (with a starter `main()` function)
- [`uv.lock`](../../uv.lock) — generated automatically on `uv add` / `uv sync`; commit this file so every machine gets identical versions

---

### 4. Create & Manage the Virtual Environment (`.venv`)

#### With `uv` (recommended)

You usually don't even have to create or activate `.venv` manually:

```bash
# Create .venv explicitly (optional — `uv add` / `uv sync` creates it automatically)
uv venv --python 3.12

# Recreate the exact environment on a new machine from pyproject.toml + uv.lock
uv sync
```

#### Manual activation (optional — works with any shell tool)

```bash
# Activate (macOS / Linux)
source .venv/bin/activate

# Confirm you're inside .venv
which python   # should point to .../.venv/bin/python
python --version

# Exit the virtual environment
deactivate
```

#### Without `uv` (built-in `venv` + `pip`, for reference)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install numpy pandas matplotlib scikit-learn jupyter
pip freeze > requirements.txt

# On another machine:
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> Prefer `uv run <cmd>` over manually activating `.venv` — it always uses the right project environment and prevents accidentally installing packages into global/system Python.

---

### 5. Install, Update, and Remove Dependencies

```bash
# Add core Phase 1 ML packages (updates pyproject.toml, uv.lock, and .venv)
uv add numpy pandas matplotlib scikit-learn jupyter

# Add dev-only tools (won't be required in production)
uv add --dev pytest ruff

# Add a specific version constraint
uv add "pandas>=3.0"

# Remove a package
uv remove matplotlib

# Upgrade one package (or all packages with --upgrade)
uv lock --upgrade-package numpy
uv sync

# Inspect installed packages and dependency tree
uv pip list
uv tree
```

---

### 6. How to Run and Use Code

#### A. Run Python scripts & one-liners

```bash
# Run a script file
uv run python path/to/script.py

# Quick inline check
uv run python -c "import numpy as np; print(np.__version__)"

# Start an interactive Python REPL inside .venv
uv run python

# Run the package script defined under [project.scripts] in pyproject.toml
uv run ai-ml-learn
# -> executes main() in src/ai_ml_learn/__init__.py -> prints "Hello from ai-ml-learn!"
```

#### B. Run JupyterLab (in browser)

```bash
# Open JupyterLab in the current folder
uv run jupyter lab

# Open a specific notebook directly
uv run jupyter lab phase-01-python-for-data/day-01-setup/day01_check.ipynb
```

Useful Jupyter shortcuts:
- `Shift + Enter` — run current cell and move to the next
- `Cmd/Ctrl + Enter` — run current cell and stay on it
- `A` / `B` (command mode, press `Esc` first) — insert cell above / below
- `M` / `Y` (command mode) — switch cell to Markdown / Code
- **Kernel → Restart Kernel and Run All Cells** — always run this before trusting results (catches out-of-order bugs!)

#### C. Run notebooks in VS Code / IDE

1. Install the **Python** and **Jupyter** extensions (if not already installed).
2. Open [`day01_check.ipynb`](./day01_check.ipynb).
3. Click **Select Kernel** (top right) → **Python Environments…** → choose **`.venv` (`3.12.16`)**.
4. Run cells inline using the play button or `Shift + Enter`.

#### D. Basic usage example (same check as [`day01_check.ipynb`](./day01_check.ipynb))

```python
import sys
import numpy as np
import pandas as pd
import matplotlib
import sklearn

print(f"Python:       {sys.version.split()[0]}")
print(f"NumPy:        {np.__version__}")
print(f"Pandas:       {pd.__version__}")
print(f"Matplotlib:   {matplotlib.__version__}")
print(f"scikit-learn: {sklearn.__version__}")

df = pd.DataFrame({"day": [1, 2, 3], "hours": [2.0, 2.5, 3.0]})
print(df)
print("Mean hours:", np.mean(df["hours"]))
```

#### E. Recommended notebook → `.py` module workflow

1. Explore data, try plots, and prototype models inside a `.ipynb` notebook.
2. Once a function works and you'll reuse it (data loader, feature builder, predictor), move it into a clean `.py` file under `src/ai_ml_learn/`.
3. Import it back into notebooks (`from ai_ml_learn.features import ...`) — and later into FastAPI routes, tests, or batch jobs.

---

### 7. Environment Variables & Secrets

Never hardcode API keys or tokens in `.py` files or notebooks (and be careful not to print secrets into notebook cell outputs).

1. Store real keys in `.env` (already listed in [`.gitignore`](../../.gitignore)):
   ```bash
   OPENAI_API_KEY=your-real-key-here
   ```
2. Commit a safe template `.env.example` with placeholders:
   ```bash
   OPENAI_API_KEY=
   ```
3. Read them from Python:
   ```python
   import os

   api_key = os.environ["OPENAI_API_KEY"]          # raises if missing
   optional_key = os.getenv("OPTIONAL_API_KEY")    # returns None if missing
   ```
   *(When you start using `.env` files in code, run `uv add python-dotenv` and call `load_dotenv()`, or use `uv run --env-file .env python script.py`.)*

---

### 8. Git for ML Checklist

| Commit to Git | Never commit (ignored in [`.gitignore`](../../.gitignore)) |
|---|---|
| Source code (`.py`), clean notebooks (`.ipynb`) | `.venv/`, `venv/`, `__pycache__/`, `.ipynb_checkpoints/` |
| `pyproject.toml`, `uv.lock`, `.python-version` | `.env`, `.env.*`, `*.pem`, `*.key` (secrets) |
| `.gitignore`, `.env.example`, `README.md`, notes | Raw/large datasets: `data/`, `*.csv`, `*.parquet`, `*.db` |
| Small configs & docs | Trained model weights: `models/`, `*.pkl`, `*.joblib`, `*.pt`, `*.safetensors` |

Safe push flow:

```bash
git status            # always check no .venv/, .env, data, or model weights are listed
git add <files>
git commit -m "Describe your change"
git push
```

---

### 9. Common Troubleshooting

- **`uv: command not found`** → Run `source "$HOME/.local/bin/env"` (and check that `~/.local/bin` is added in `~/.zshrc`).
- **`ModuleNotFoundError: No module named 'numpy'`** → You probably ran system `python3` instead of `uv run python`, or your notebook kernel isn't set to `.venv`.
- **Wrong Python version (e.g., `3.9.6`)** → System macOS Python is `/usr/bin/python3`; always verify with `uv run python --version` (should print `3.12.16`).
- **Package changes not reflected in Jupyter** → After `uv add <pkg>`, restart the notebook kernel.

---

### 10. Verified Setup in This Repo

- **Config & lockfile:** [`.python-version`](../../.python-version), [`pyproject.toml`](../../pyproject.toml), [`uv.lock`](../../uv.lock), [`.gitignore`](../../.gitignore)
- **Starter package:** [`src/ai_ml_learn/__init__.py`](../../src/ai_ml_learn/__init__.py) (run with `uv run ai-ml-learn`)
- **Smoke-test notebook:** [`day01_check.ipynb`](./day01_check.ipynb)
- **Installed versions:** Python `3.12.16`, `numpy 2.6.0`, `pandas 3.1.2`, `matplotlib 3.11.2`, `scikit-learn 1.10.0`, `jupyter 1.1.1` / `jupyterlab 4.7.0`

---

[Course Index](../../README.md) · [Day 2: Python for a TypeScript developer →](../day-02-python-for-a-typescript-developer/day-02-python-for-a-typescript-developer.md)
