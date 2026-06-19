$ErrorActionPreference = "Stop"

python -m pip install -e ".[dev]"
pytest
python -m agentic_ai_masterclass.cli --project all --output-root artifacts

