# Project Brain

## Project Goal

Build an agentic browser automation system using Python, Selenium, and an LLM.

## Architecture Decisions

### Decision 001

LLM outputs structured actions instead of raw Selenium code.

Reason:
- safer
- easier to validate
- easier to debug
- separates reasoning from execution

### Decision 002

Keep clear module boundaries:
- Agentic development = decision making (brain)
- Automation = Selenium execution (hands)

Reason:
- easier debugging
- easier testing
- easier learning path

## Changes

### 2026-08-22 - Added class docstrings to action models

What changed:
- Added missing docstrings to action classes in `Agentic development/models/action.py`:
	- `NavigateAction`, `ClickAction`, `TypeAction`, `ScrollAction`, `WaitAction`,
		`BackAction`, `ForwardAction`, `SelectAction`, `PressKeyAction`, `DoneAction`.

Why:
- Improve readability for beginner learning flow.
- Make each structured action intent explicit and self-documented.

### 2026-08-22 - Agent action schema implemented

What changed:
- Implemented structured action models in `Agentic development/models/action.py` using `pydantic`.
- Added action enum and typed models for: `navigate`, `click`, `type`, `scroll`, `wait`, `back`, `forward`, `select`, `press_key`, `done`.
- Enabled strict validation (`extra=forbid`) to reject unexpected fields.

Why:
- Enforce safe, predictable contract between planner output and Selenium execution.
- Prevent malformed LLM outputs from directly reaching action executor.

### 2026-08-22 - Requirements installed in venv

What changed:
- Configured Python environment for the workspace (venv).
- Installed all dependencies from `requirements.txt` into `.venv`.

Why:
- Ensure Selenium and agent dependencies are available in the correct interpreter before feature implementation.

### 2026-08-22 - Groq selected for testing phase

What changed:
- Updated `.env` to mark Groq as active provider:
	- `LLM_PROVIDER=groq`
	- `LLM_MODEL=llama-3.3-70b-versatile`
	- `GROQ_BASE_URL=https://api.groq.com/openai/v1`

Why:
- Keep testing loop fast and cost-efficient during early Selenium and agent integration.

### 2026-08-22 - Initial requirements listed

What changed:
- Replaced placeholder content in `requirements.txt` with grouped dependencies:
	- Selenium foundation: `selenium`, `webdriver-manager`
	- Shared config: `python-dotenv`
	- Agent models: `pydantic`
	- LLM integration: `openai`
	- Reliability: `tenacity`
	- Logging: `rich`

Why:
- Keep dependencies aligned with architecture phases while enabling early Selenium work now.
- Avoid frequent dependency churn as agent features are introduced.

### 2026-08-21 - Initial project scaffold created

What changed:
- Created `Agentic development/agent` skeleton files:
	- `agent.py`, `planner.py`, `state.py`, `prompts.py`
- Created `Agentic development/observation` skeleton files:
	- `observer.py`, `dom.py`, `accessibility.py`, `screenshot.py`
- Created `Agentic development/actions` skeleton files:
	- `executor.py`, `click.py`, `type.py`, `scroll.py`, `navigate.py`, `wait.py`, `keyboard.py`, `select.py`
- Created `Agentic development/models` skeleton files:
	- `action.py`, `observation.py`, `task.py`
- Created `Automation/selenium` skeleton files:
	- `driver.py`, `browser.py`, `waits.py`
- Created `Automation/experiments` skeleton files:
	- `01_open_browser.py` to `08_extract_dom.py`
- Created `Automation/test_sites/movie-demo` placeholders:
	- `index.html`, `style.css`, `script.js`
- Added root placeholders:
	- `requirements.txt`, `.env`
- Updated `.gitignore` with local/private patterns.

Why:
- Set up architecture-first structure before feature implementation.
- Keep phased learning path aligned with the defined architecture.

## Current Progress

### Selenium
- [ ] Open browser
- [ ] Navigation
- [ ] Find elements
- [ ] Click
- [ ] Type
- [ ] Scroll
- [ ] Screenshot
- [ ] Extract DOM

### Agent
- [ ] Observation implementation
- [ ] Structured action models
- [ ] Action executor logic
- [ ] Agent loop

## Next Steps

1. Implement `Automation/experiments/01_open_browser.py`.
2. Add working Chrome driver setup in `Automation/selenium/driver.py`.
3. Validate local browser launch in headed mode.
