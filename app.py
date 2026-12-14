import streamlit as st
from sql_copilot.generator import generate_batch
from sql_copilot.voice import transcribe_audio
from sql_copilot.utils import split_requests, make_sql_file

st.set_page_config(page_title="SQL Copilot", page_icon="🧠", layout="wide")
st.title("🧠 SQL Copilot")
st.caption("Describe what you need in plain English—or speak it—and get SQL you can review and copy into your project.")

with st.sidebar:
    st.header("Settings")
    dialect = st.selectbox("SQL dialect", ["PostgreSQL", "MySQL", "SQLite", "SQL Server", "Oracle"])
    mode = st.radio("Generation mode", ["Auto (AI if configured)", "Rule-based only"])
    st.divider()
    st.subheader("Optional AI configuration")
    st.caption("For more flexible natural-language requests, add an OpenAI API key as an environment variable named OPENAI_API_KEY, then restart the app.")
    st.caption("Without a key, the built-in generator supports common table, CRUD, and schema-change requests.")
    st.divider()
    st.markdown("**Safety:** SQL is generated for review only. This app does not connect to or execute queries against your database.")

if "history" not in st.session_state:
    st.session_state.history = []

left, right = st.columns([1.25, 0.75], gap="large")
with left:
    st.subheader("Describe your SQL task")
    prompt = st.text_area(
        "One request per line, or separate requests with semicolons",
        height=190,
        placeholder="Create a students table with id, name, email and date_of_birth. Make id the primary key.\nCreate a courses table with id, course_name and credits.\nSelect all students whose email ends with gmail.com.",
        label_visibility="collapsed",
    )
    audio = st.audio_input("🎙️ Record a voice request")
    if audio is not None:
        if st.button("Transcribe recording"):
            with st.spinner("Transcribing audio..."):
                transcript, error = transcribe_audio(audio.getvalue(), audio.type)
            if error:
                st.error(error)
            else:
                st.session_state.voice_prompt = transcript
                st.success("Transcription ready. Review it, then generate SQL.")
    if "voice_prompt" in st.session_state:
        st.text_area("Voice transcription (editable)", key="voice_prompt", height=90)
        if st.button("Use transcription in prompt"):
            st.session_state.prompt_from_voice = st.session_state.voice_prompt
            st.info("Copy the transcription into the request box above, or use it as a separate request.")
    generate = st.button("✨ Generate SQL", type="primary", use_container_width=True)

with right:
    st.subheader("Helpful examples")
    examples = [
        "Create an employees table with employee_id primary key, full_name, department and salary.",
        "Add a phone_number column to the customers table.",
        "Show the 10 most recently registered users.",
        "Find duplicate email addresses in the users table.",
        "Update products set price to 19.99 where product_id is 5.",
        "Create an index on orders.customer_id.",
    ]
    for ex in examples:
        if st.button(ex, key="ex_"+str(ex), use_container_width=True):
            st.session_state.example_selected = ex
            st.session_state.prompt_from_voice = ex
            st.info("Example selected. Paste it into the request field to edit.")

if generate:
    if not prompt.strip():
        st.warning("Enter or record at least one request.")
    else:
        requests = split_requests(prompt)
        if not requests:
            st.warning("No usable requests found.")
        else:
            with st.spinner(f"Generating {len(requests)} SQL statement(s)..."):
                results = generate_batch(requests, dialect, use_ai=(mode != "Rule-based only"))
            st.session_state.latest = results
            st.session_state.history.insert(0, {"dialect": dialect, "requests": requests, "results": results})

if "latest" in st.session_state:
    st.divider()
    st.subheader("Generated SQL")
    results = st.session_state.latest
    for i, item in enumerate(results, 1):
        with st.expander(f"{i}. {item['request']}", expanded=True):
            if item.get("error"):
                st.warning(item["error"])
            st.code(item.get("sql", "-- No SQL generated"), language="sql")
            if item.get("notes"):
                st.caption(item["notes"])
            st.button("Copy SQL", key=f"copy_hint_{i}", help="Select the SQL code above and copy it (Ctrl+C / Cmd+C).")
    combined = "\n\n".join(
        f"-- Request: {x['request']}\n{x.get('sql','-- generation failed')}" for x in results
    )
    st.download_button("⬇️ Download all queries (.sql)", make_sql_file(results, dialect), "generated_queries.sql", "text/sql", use_container_width=True)
    with st.expander("Combined SQL"):
        st.code(combined, language="sql")

if st.session_state.history:
    st.divider()
    with st.expander("Recent generation history"):
        for i, entry in enumerate(st.session_state.history[:10], 1):
            st.markdown(f"**{i}. {entry['dialect']} · {len(entry['requests'])} request(s)**")
            st.code("\n\n".join(x.get("sql", "-- failed") for x in entry["results"]), language="sql")
