# Multi-Model Chat Arena 🤖

A parallel chat interface that allows you to query multiple AI models simultaneously and compare their responses side-by-side. Built with Streamlit and Python.

## Features

- **Parallel Querying**: Send one prompt to multiple LLMs at once.
- **Side-by-Side Comparison**: View responses in a columnar layout.
- **Secure Key Handling**: API keys are input via the UI and not stored.

## Website Preview

A simple website layout has been added under `static/`.

- Open `static/index.html` in your browser to view the layout.

On Windows PowerShell you can run:

```powershell
start static\index.html
```

# Multi-Model Chat Arena 🤖

A parallel chat interface that allows you to query multiple AI models simultaneously and compare their responses side-by-side. Built with Streamlit and Python.

## Features

- **Parallel Querying**: Send one prompt to multiple LLMs at once.
- **Side-by-Side Comparison**: View responses in a columnar layout.
- **Secure Key Handling**: API keys are input via the UI and not stored.

## Supported Models

1.  **Google Gemini Pro**
2.  **OpenAI GPT-3.5**

## Setup

### Prerequisites

- Python 3.8+
- API Keys for Google Gemini (AI Studio) and OpenAI.

### Installation

1.  Clone this repository or navigate to the project folder.
2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  Run the application:
    ```bash
    streamlit run app.py
    ```
2.  Open your browser to the local URL (usually `http://localhost:8501`).
3.  **Sidebar Configuration**:
    - Enter your **Google API Key** and **OpenAI API Key**.
    - Select which models you want to use.
4.  **Chat**:
    - Type your message in the input box at the bottom.
    - Watch as both models respond in real-time!

## Troubleshooting

- **API Errors**: Ensure your keys are valid and have credits/quota.
- **Connection Issues**: Check your internet connection.
