# app.py
# ─────────────────────────────────────────────
# PURPOSE: Main Streamlit UI for the
# AI Meeting Summarization Agent
# FIXED: Uses session_state to persist results
# across reruns (checkbox ticking, slider changes)
# ─────────────────────────────────────────────

import streamlit as st
from modules.utils import analyze_transcript

# ── Page Configuration ────────────────────────
st.set_page_config(
    page_title="AI Meeting Summarizer",
    page_icon="🎙️",
    layout="wide"
)

# ── Session State Initialization ──────────────
# WHY: Streamlit reruns the entire script on every
# interaction (checkbox tick, slider move, etc.)
# session_state persists data across these reruns
# so results don't disappear when you tick a checkbox

if "result" not in st.session_state:
    st.session_state.result = None

if "transcript_text" not in st.session_state:
    st.session_state.transcript_text = ""

if "checked_items" not in st.session_state:
    st.session_state.checked_items = {}

# ── App Title ─────────────────────────────────
st.title("🎙️ AI Meeting Summarization Agent")
st.markdown("Upload or paste your meeting transcript to get an instant summary, keywords, and action items.")
st.divider()

# ── Sidebar Controls ──────────────────────────
st.sidebar.header("⚙️ Settings")

num_sentences = st.sidebar.slider(
    label="Summary Length (sentences)",
    min_value=1,
    max_value=10,
    value=3,
    help="How many sentences to include in the summary"
)

num_keywords = st.sidebar.slider(
    label="Number of Keywords",
    min_value=5,
    max_value=20,
    value=10,
    help="How many keywords to extract"
)

st.sidebar.divider()
st.sidebar.markdown("### 📌 How to use")
st.sidebar.markdown("""
1. Paste transcript in the text box **or** upload a `.txt` file
2. Adjust settings if needed
3. Click **Analyze Transcript**
4. View your results below
""")

# ── Input Section ─────────────────────────────
st.subheader("📝 Input Transcript")

tab1, tab2 = st.tabs(["✏️ Paste Text", "📂 Upload File"])

with tab1:
    transcript_text_input = st.text_area(
        label="Paste your meeting transcript here:",
        height=200,
        placeholder="Example: Good morning everyone. Today we will discuss the project update..."
    )

with tab2:
    uploaded_file = st.file_uploader(
        label="Upload a .txt transcript file",
        type=["txt"]
    )
    if uploaded_file is not None:
        transcript_text_upload = uploaded_file.read().decode("utf-8")
        st.success(f"✅ File uploaded: {uploaded_file.name}")
        st.text_area(
            "File Preview:",
            transcript_text_upload,
            height=150,
            disabled=True
        )

# ── Analyze Button ────────────────────────────
st.divider()
analyze_btn = st.button(
    "🚀 Analyze Transcript",
    type="primary",
    use_container_width=True
)

# ── Processing Logic ──────────────────────────
if analyze_btn:

    # Determine which input to use
    if uploaded_file is not None:
        final_text = transcript_text_upload
    else:
        final_text = transcript_text_input

    # Validate input
    if not final_text.strip():
        st.warning("⚠️ Please paste or upload a transcript first.")
    else:
        # Run analysis and STORE in session_state
        # WHY: storing in session_state means results
        # survive checkbox ticks and other interactions
        with st.spinner("🔄 Analyzing transcript..."):
            st.session_state.result = analyze_transcript(
                final_text,
                num_summary_sentences=num_sentences,
                num_keywords=num_keywords
            )

        # Reset checkboxes when new analysis is run
        st.session_state.checked_items = {
            i: False for i in range(len(st.session_state.result["action_items"]))
        }

# ── Display Results ───────────────────────────
# WHY outside the if analyze_btn block:
# This way results stay visible even after
# checkbox ticks cause a rerun

if st.session_state.result is not None:
    result = st.session_state.result

    # Check for errors
    if "error" in result:
        st.error(f"❌ {result['error']}")

    else:
        st.success("✅ Analysis Complete!")
        st.divider()

        # ── Stats Row ─────────────────────────
        st.subheader("📊 Quick Stats")
        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            label="Total Sentences",
            value=result["stats"]["total_sentences"]
        )
        col2.metric(
            label="Summary Sentences",
            value=result["stats"]["summary_sentences"]
        )
        col3.metric(
            label="Keywords Found",
            value=result["stats"]["total_keywords"]
        )
        col4.metric(
            label="Action Items",
            value=result["stats"]["total_actions"]
        )

        st.divider()

        # ── Results in Two Columns ────────────
        left_col, right_col = st.columns(2)

        # Left Column: Summary + Key Points
        with left_col:

            # Summary
            st.subheader("📋 Summary")
            st.info(result["summary"])

            # Key Points
            st.subheader("🔑 Key Points")
            if result["key_points"]:
                for point in result["key_points"]:
                    st.markdown(f"- {point}")
            else:
                st.write("No key points found.")

        # Right Column: Keywords + Action Items
        with right_col:

            # Keywords
            st.subheader("🏷️ Keywords")
            if result["keywords"]:
                badges = " ".join([f"`{kw}`" for kw in result["keywords"]])
                st.markdown(badges)
            else:
                st.write("No keywords found.")

            st.divider()

            # Action Items with PERSISTENT checkboxes
            st.subheader("✅ Action Items")

            if result["action_items"]:

                # Count completed items for progress bar
                total = len(result["action_items"])
                completed = sum(st.session_state.checked_items.values())

                # Progress bar
                # WHY: Shows how many action items are done
                st.progress(
                    value=completed / total,
                    text=f"Completed: {completed}/{total}"
                )

                st.markdown("")

                # Render each checkbox using session_state
                for i, item in enumerate(result["action_items"]):

                    # Read current state from session_state
                    current = st.session_state.checked_items.get(i, False)

                    # Render checkbox — store result back in session_state
                    checked = st.checkbox(
                        label=item,
                        value=current,       # restore previous tick state
                        key=f"cb_{i}"        # unique key per checkbox
                    )

                    # Update session_state with new value
                    st.session_state.checked_items[i] = checked

            else:
                st.write("No action items detected.")

        st.divider()

        # ── Clear Results Button ───────────────
        if st.button("🗑️ Clear Results", use_container_width=True):
            st.session_state.result = None
            st.session_state.checked_items = {}
            st.rerun()

        # ── Raw JSON Output ────────────────────
        with st.expander("🔍 View Raw JSON Output"):
            st.json({
                "summary"     : result["summary"],
                "key_points"  : result["key_points"],
                "keywords"    : result["keywords"],
                "action_items": result["action_items"],
                "stats"       : result["stats"]
            })