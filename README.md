# Study Assistant Core (`assistant_core`)

A modular, robust, and tested Python package refactored from a legacy study assistant monolith. It answers student queries regarding university offices, tuition fees, and student handbook regulations.

---

## Architecture & Features

The monolithic codebase (`monolith/assistant_monolith.py`) was decomposed into cohesive, single-responsibility modules:

- **`config.py`**: Immutable dataclass configuration (`Settings`) loaded from environment variables (`ASSISTANT_*`), securing secrets and replacing magic numbers.
- **`data_loader.py`**: Robust data parsing for `offices.csv` and `handbook.json` with strict error handling (`DataLoadError`), safe resource management (`with` statements), and dataclasses (`Office`, `Rule`).
- **`fees.py`**: Pure functions for fee queries parsing (`parse_fee_query`) and tuition calculation (`compute_tuition`), handling retake multipliers and credit limits.
- **`offices.py`**: Pure office lookup and fuzzy keyword matching.
- **`handbook.py`**: Handbook rule retrieval based on token overlap and keyword scoring, including an AI-extended feature for exam absence deadlines.
- **`llm.py`**: Decoupled LLM client protocol (`LLMClient`) with deterministic `FakeLLM` for testing and `DemoLLM` for demonstration.
- **`service.py`**: Central coordinator (`AssistantService`) orchestrating intent routing, query history, session statistics, and secure history export without path traversal.
- **`cli.py`**: CLI entry point supporting both one-shot queries and interactive REPL mode with configurable structured logging.

---

## Requirements

- Python 3.10 or higher

---

## Installation

1. **Clone the repository and navigate to the project directory:**
   ```bash
   git clone <repository-url>
   cd lab03_assistant_core
   ```

2. **Create and activate a virtual environment:**
   - **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
   - **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```

3. **Install the package and dependencies:**
   ```bash
   pip install -e .
   ```
   Or install development dependencies from `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

---

## Configuration

Configuration settings are read through `assistant_core.config.load_settings()`. You can customize settings via environment variables or a `.env` file.

Copy the example file:
```bash
cp .env.example .env
```

Available environment variables:
| Variable | Default | Description |
|---|---|---|
| `ASSISTANT_API_KEY` | `None` | API key for LLM services (never hard-coded or logged) |
| `ASSISTANT_MODEL` | `gpt-small` | Model name |
| `ASSISTANT_DEBUG` | `false` | Enable verbose debug logging |
| `ASSISTANT_CREDIT_RATE` | `450000` | Tuition rate per credit (VND) |
| `ASSISTANT_RETAKE_MULTIPLIER` | `1.5` | Multiplier for retake credits |
| `ASSISTANT_MAX_CREDITS` | `30` | Maximum allowed credits per semester |
| `ASSISTANT_DATA_DIR` | `assistant_core/data` | Path to office and handbook data |
| `ASSISTANT_HISTORY_DIR` | Current working directory | Directory to save session logs |
| `ASSISTANT_API_ADMIN_KEY` | `None` | Key for the admin-only `GET /v1/feedback` (header `X-API-Key`); never logged or in `repr()` |
| `ASSISTANT_WEATHER_URL` | `https://api.open-meteo.com/v1/forecast` | Weather service used by `GET /v1/weather` |
| `ASSISTANT_WEATHER_TIMEOUT_S` | `3` | Seconds to wait for the weather service |
| `ASSISTANT_CAMPUS_LAT` / `ASSISTANT_CAMPUS_LON` | `10.7626` / `106.6822` | Campus coordinates for the weather request |
| `ASSISTANT_RATE_LIMIT_PER_MIN` | `30` | Max `POST /v1/chat` requests per client per minute |
| `ASSISTANT_DB_URL` | `sqlite:///assistant.db` | Database URL (SQLite file, relative to the working directory) |
| `ASSISTANT_HASH_SALT` | `None` | Secret salt for hashing session ids (min 8 chars); required when the database is used; never logged or in `repr()` |

---

## Usage

You can use the assistant via the command line with either `assistant` (after `pip install -e .`) or `python -m assistant_core`.

### 1. One-Shot Mode
Provide your question as an argument to get an immediate answer:
```bash
python -m assistant_core "where is the library"
# Output: Library: room B.201, open Mon-Sat 07:00-20:00

python -m assistant_core "tuition 18 credits 2 retakes"
# Output: Your tuition is 9450000 VND (18 credits, 2 retakes)
```

### 2. Interactive REPL Mode
Run without arguments to enter an interactive conversation loop:
```bash
python -m assistant_core
```
```text
============================================================
Study Assistant Core
Ask me questions about:
  * Offices:   e.g. 'where is the library?', 'health service'
  * Tuition:   e.g. 'tuition 18 credits 2 retakes', 'fees'
  * Handbook:  e.g. 'exam absence', 'thesis rule', 'max credits'
  * Commands:  'stats', 'save <filename>', 'quit'
Type 'quit' or 'exit' to exit.
============================================================
> where is the medical room?
Health Service: room A.105, open Mon-Fri 08:00-16:30
> stats
fee=0 office=1 rule=0 other=0
> quit
Goodbye!
```

### 3. Debug Logging
Enable verbose debug logs via the `--debug` flag:
```bash
python -m assistant_core "hi" --debug
```

### 4. Web API Mode (FastAPI)
Run the study assistant as an HTTP REST service:
```bash
uvicorn assistant_api.main:create_app --factory --reload
```
Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) in your browser for the interactive OpenAPI / Swagger documentation.

To run manual curl tests:
```bash
bash api-tests/curl_tests.sh
```
Or import `api-tests/study-assistant.postman_collection.json` into Postman / Bruno.

---

## Database

The assistant uses SQLite with `SQLModel` to persist metadata for chat sessions, interactions, and user feedback without storing raw personal messages.

1. **Apply schema migrations** (safe to run multiple times):
```bash
python scripts/migrate.py assistant.db
```

2. **Seed synthetic data** for local testing or SQL analysis:
```bash
python scripts/seed.py assistant.db 300
```

> **Note:** Never commit `*.db` files or `.env` (which holds `ASSISTANT_HASH_SALT`) to Git.

---
## Lab 6: AI services (RAG)

The Lab 6 app lives in [`lab06/starter/`](lab06/starter/README.md). It is self-contained (its own `assistant_core`,
knowledge base, tests and eval) and runs offline with a stub model. Give it **its own** virtual environment:

```bash
cd lab06/starter
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install -e .
cp .env.example .env
pytest -q                                            # 42 passed
python -m assistant_core "I lost my student card"    # answer + source S26#3
python eval/compare_paths.py                         # deterministic 7/20 · retrieval 16/20 · llm (stub) 16/20
```

Individual work goes in `submissions/lab06/<member>/`; check it with `python submissions/lab06/check.py <member>`.
Team plan: `docs/team-plan-lab06.md` · baseline: `docs/lab6/path_comparison.md`.

---
## Lab 7: user interface

The Lab 7 app lives in [`lab07/starter/`](lab07/starter/README.md): the Lab 6 backend plus a Streamlit chat UI that talks
to it only over HTTP. Give it **its own** virtual environment:

```bash
cd lab07/starter
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install -e .
cp .env.example .env
pytest -q                                              # 49 passed
uvicorn assistant_api.main:create_app --factory        # terminal 1
streamlit run ui/app.py                                # terminal 2 → http://localhost:8501
```

Individual work: `submissions/lab07/<member>/`, checked with `python submissions/lab07/check.py <member>`.
Team plan: `docs/team-plan-lab07.md`.

---
## Lab 8: testing, debugging & red teaming

The Lab 8 app lives in [`lab08/starter/`](lab08/starter/README.md): the Lab 7 app plus a prompt-injection guard
(`src/assistant_core/guard.py`), a security regression suite and a red-team runner. The warm-up with three seeded bugs is
in `lab08/practice/`. Give the starter **its own** virtual environment:

```bash
cd lab08/starter
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && pip install -e .
cp .env.example .env
pytest -q                                              # 63 passed once G1 is merged
python redteam/run_redteam.py                          # red-team report, 12/12 once G1 is merged
```

Individual work: `submissions/lab08/<member>/`, checked with `python submissions/lab08/check.py <member>`.
Team plan: `docs/team-plan-lab08.md`.

---
## Testing & Code Quality

The test suite includes characterization tests verifying backwards compatibility against the legacy monolith, as well as comprehensive unit tests for each module.

- **Run all tests:**
  ```bash
  pytest
  ```
- **Run tests with verbose output and coverage:**
  ```bash
  pytest -v
  ```
- **Run linter and code formatting check:**
  ```bash
  ruff check .
  ```