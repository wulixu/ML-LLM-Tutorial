# Gemini API Python CLI

A simple Python command-line interface to interact with the Google Gemini API. This script demonstrates how to generate text and engage in a continuous chat with the Gemini model.

## Features

-   **Text Generation:** Provide a prompt and receive a generated text response.
-   **Interactive Chat:** Engage in a back-and-forth conversation with the Gemini model.

## Prerequisites

-   Python 3.x
-   A Google Gemini API key.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd <your-repository-name>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For Windows
    python -m venv .venv
    .venv\\Scripts\\activate

    # For macOS/Linux
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up your environment variables:**
    -   Create a file named `.env` in the root of the project.
    -   Add your Gemini API key to the `.env` file as follows:
        ```
        GEMINI_API_KEY=your_api_key_here
        ```

## Usage

To run the script, execute the following command in your terminal:

```bash
python main.py
```

The script will first generate text for a predefined prompt ("Explain how AI works") and then start an interactive chat session.

To exit the chat, type `exit` or `quit`.

## Dependencies

The project dependencies are listed in the `requirements.txt` file and can be installed as described in the setup instructions.

