"""
This module loads the chatbot settings from environment variables.
It reads the OpenAI API key and model name so the rest of the app
can use them without writing secrets into the Python files.
"""

import os
from pathlib import Path

from dotenv import load_dotenv

# This file lives in src/, so the project folder is one level up.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# load_dotenv copies KEY=VALUE lines from .env into the process environment.
# If a variable is already set in the terminal, that existing value is kept.
load_dotenv(PROJECT_ROOT / ".env")

# The sample file uses this text so learners know it must be replaced.
PLACEHOLDER_URL = "your_ollama_url"
PLACEHOLDER_MODEL = "your_ollama_model"


class ConfigurationError(Exception):
    """
    Raised when a required setting in the .env file is missing.
    The Streamlit page catches it and shows the setup steps.
    """


def get_ollama_url() -> str:
     """
    Returns the Ollama server URL loaded from the environment.
    Input: none. The value comes from OLLAMA_URL in the env/.env file.
    Output: the Ollama URL string. Raises ConfigurationError when it is missing.
    """
     ollama_url = os.getenv("OLLAMA_URL", "").strip()

     if ollama_url == "" or ollama_url == PLACEHOLDER_URL:
        raise ConfigurationError(
            "The Ollama URL is missing.\n\n"
            "The app reads OLLAMA_URL from a file named .env inside the 'env' folder.\n\n"
            "How to set it up:\n\n"
            "1. Create a folder named `env` in the project folder (if not already created).\n\n"
            "2. Inside the `env` folder, create or copy a file named `.env`.\n\n"
            "3. Open `env/.env` in a text editor and add your Ollama URL (e.g., `OLLAMA_URL=http://localhost:11434`).\n\n"
            "4. Save the file.\n\n"
            "5. Stop the app and start it again with: `streamlit run app.py`"
        )

     return ollama_url


def get_ollama_model() -> str:
    """
    Returns the Ollama model name loaded from the environment.
    Input: none. The value comes from OLLAMA_MODEL in the env/.env file.
    Output: the model name. Raises ConfigurationError when it is missing.
    """
    model_name = os.getenv("OLLAMA_MODEL", "").strip()

    if model_name == "" or model_name == PLACEHOLDER_MODEL:
        raise ConfigurationError(
            "The Ollama model name is missing.\n\n"
            "Open the `.env` file inside the `env` folder and add the `OLLAMA_MODEL` line "
            "(e.g., `OLLAMA_MODEL=llama3`). Save the file, then start the app again "
            "with: `streamlit run app.py`"
        )

    return model_name