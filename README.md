# SQL Copilot — Python SQL Query Generator

A Streamlit app that turns plain-language requests into SQL for PostgreSQL, MySQL, SQLite, SQL Server, and Oracle. Enter multiple tasks in one attempt, record a voice request, review generated SQL, copy it into your project, or download a `.sql` file.

## Features

- Natural-language-to-SQL generation with optional OpenAI API integration.
- Built-in rule-based fallback for common `CREATE TABLE`, `ALTER TABLE ADD COLUMN`, `SELECT`, `DELETE`, `DROP TABLE`, and `CREATE INDEX` requests.
- Multiple requests in one generation run (one request per line).
- Voice recording through Streamlit's audio input and speech transcription.
- Select a SQL dialect.
- Per-request SQL output and combined `.sql` download.
- Recent generation history for the current session.
- Does **not** connect to or execute SQL against a database.

## Requirements

- Python 3.10 or newer
- pip
- Internet access for optional AI generation and Google speech recognition

## Run locally

```bash
# 1. Extract the ZIP and open a terminal in the project folder
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the app
streamlit run app.py
```

The app opens at `http://localhost:8501`.

## Enable AI generation (recommended)

The built-in generator handles common patterns, but it is not a full natural-language parser. For more flexible requests, configure an OpenAI API key.

**Windows PowerShell**
```powershell
$env:OPENAI_API_KEY="your-key"
streamlit run app.py
```

**macOS / Linux**
```bash
export OPENAI_API_KEY="your-key"
streamlit run app.py
```

You can optionally set `OPENAI_MODEL` (default: `gpt-4o-mini`). Never commit your real API key. The `.env.example` file is a template only; the app reads environment variables and does not automatically load `.env`.

## Voice input

1. Click **Record a voice request** in the app.
2. Record your request and stop.
3. Click **Transcribe recording**.
4. Review the transcription and enter/edit it in the request box.
5. Generate SQL.

The current transcription adapter uses SpeechRecognition's Google web recognizer. It requires internet access and sends the recording to that speech service. Do not use it for confidential audio. If your browser recording format is not supported by the installed audio backend, use typed input or convert the audio to WAV.

## Multiple queries in one attempt

Put each separate natural-language request on its own line, for example:

```text
Create a students table with id, name, email and created_at.
Create a courses table with id, title and credits.
Add a phone_number column to the students table.
Show all rows from students.
```

The app generates a separate result for each line and provides a combined SQL download.

## Example prompts

- `Create a table called customers with id, name, email and phone.`
- `Add a status column to the orders table.`
- `Show all records from products.`
- `Drop table old_logs.`

For best results, state table names, column names, data types, constraints, filters, and sort order explicitly. Rule-based mode infers conservative defaults and should be reviewed.

## Safety and limitations

- Generated SQL is **not executed**. Review it and run it yourself in your database tool.
- AI output can be incorrect or incomplete. Validate it against your schema and database dialect.
- The built-in fallback supports only common request patterns. Use AI mode for more flexible prompts.
- Avoid asking for destructive operations unless intended. Review every `DROP`, `DELETE`, and `UPDATE`.
- Do not paste passwords, private records, or confidential schema details into third-party AI or speech services unless permitted by your organization.
- This is a developer productivity starter project, not a production database administration console.

## Project structure

```text
sql-copilot-python/
├── app.py
├── requirements.txt
├── README.md
├── .env.example
└── sql_copilot/
    ├── __init__.py
    ├── generator.py
    ├── utils.py
    └── voice.py
```

## Push to GitHub

```bash
git init
git add .
git commit -m "Initial SQL Copilot project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

## License

MIT.
