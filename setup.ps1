if (Test-Path ".venv") {
} else {
    mkdir -p .venv
    python -m venv .venv
}

.venv\Scripts\activate
pip install -r requirements.txt

# Hallo
