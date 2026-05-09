# llm-mail

A web application that uses Large Language Models (LLMs) to help compose and send emails intelligently via a simple UI.

## Features

- AI-powered email composition using LLM APIs
- Send emails via SMTP (Gmail supported)
- Clean web interface built with Flask and Jinja2 templates
- Environment variable-based configuration for secure credential management

## Requirements

- Python 3.8+
- An LLM API key (OpenAI / compatible)
- Gmail account with App Password enabled (or any SMTP provider)

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set environment variables:
   ```bash
   export SMTP_USER=your-email@gmail.com
   export SMTP_PASS=your-app-password
   export OPENAI_API_KEY=your-api-key
   ```

3. Run the app:
   ```bash
   python app.py
   ```

4. Open `http://localhost:5000` in your browser.

## Project Structure

```
llm-mail/
├── app.py              # Main Flask application
├── templates/          # HTML templates
└── requirements.txt    # Python dependencies
```

## License

MIT
