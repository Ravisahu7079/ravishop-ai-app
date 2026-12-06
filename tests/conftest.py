import os
import sys

# Dummy key so the OpenAI client can be created without real credentials
os.environ.setdefault("BEDROCK_API_KEY", "test-key")

# Make the repo root importable (app.py lives there)
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
