import os
import csv
import json
import datetime
import streamlit as st
import pdfplumber
from groq_client import analyze_resume

st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="📄",
    layout="wide"
)

# ── Session state for API key ─────────────────────────────
if "api_key" not in st.session_state:
    st.session_state.api_key = ""
if "api_key_verified" not in st.session_state:
    st.session_state.api_key_verified = False

# ── API Key Gate Screen ───────────────────────────────────
if not st.session_state.api_key_verified:
    st.title("📄 AI Resume Screener")
    st.markdown("---")

    st.markdown("### 🔑 Enter your Groq API Key to continue")
    st.markdown(
        "Your key is never stored or saved anywhere. "
        "It lives only in your browser session and is cleared when you close the tab."
    )
    st.markdown("Get a free key at 👉 [console.groq.com](https://console.groq.com)")

    col1, col2 = st.columns([3, 1])
    with col1:
        key_input = st.text_input(
            "Groq API Key",
            type="password",
            placeholder="gsk_...",
            label_visibility="collapsed"
        )
    with col2:
        verify_btn = st.button("Start App ▶", use_container_width=True, type="primary")

    if verify_btn:
        if not key_input.strip():
            st.error("❌ Please enter your Groq API key.")
        elif not key_input.strip().startswith("gsk_"):
            st.error("❌ Invalid key format. Groq keys start with 'gsk_'")
        else:
            # Quick test call to verify key works
            with st.spinner("Verifying key..."):
                try:
                    from groq import Groq
                    test_client = Groq(api_key=key_input.strip())
                    test_client.chat.completions.create(
                        model="llama-3.1-8b-instant",
                        messages=[{"role": "user", "content": "hi"}],
                        max_tokens=5,
                    )
                    st.session_state.api_key = key_input.strip()
                    st.session_state.api_key_verified = True
                    st.success("✅ Key verified! Loading app...")
                    st.rerun()
                except Exception as e:
                    st.error(f"❌ Key verification failed: {str(e)}")

    st.stop()  # Don't render anything below until key is verified

# ── Main App (only reached after key is verified) ─────────

HISTORY_FILE = "history.csv"

# ── Sidebar ───────────────────────────────────────────────
with st.sidebar:
    st.title("⚙️ Settings")

    st.success("🔑 API key active")
    if st.button("🔒 Clear API Key & Logout", use_container_width=True):
        st.session_state.api_key = ""
        st.session_state.api_key_verified = False
        st.rerun()

    st.divider()

    st.markdown("### 🤖 Model")
    st.markdown("`llama-3.1-8b-instant`")
    st.caption("Fastest Groq model — results in ~1 second")

    st.divider()

    st.markdown("### How it works")
    st.markdown("""
1. Upload or paste your resume
2. Paste the job description
3. Click **Analyze**
4. View your match score
""")

    st.divider()

    st.markdown("### 📋 Match History")
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            rows = list(csv.DictReader(f))
        if rows:
            for row in reversed(rows[-5:]):
                score = int(row["score"])
                icon = "🟢" if score >= 75 else "🟡" if score >= 50 else "🔴"
                st.markdown(f"{icon} **{score}/100** — {row['timestamp']}")
        else:
            st.caption("No history yet.")
    else:
        st.caption("No history yet.")

# ── Main UI ───────────────────────────────────────────────
st.title("📄 AI Resume Screener")
st.markdown("Powered by **Groq** + **LLaMA 3.1 8B Instant** — fastest model, results in ~1 second.")
st.divider()

col1, col2 = st.columns(2)

# ── Resume input ──
with col1:
    st.subheader("📝 Resume")
    upload = st.file_uploader("Upload PDF resume", type=["pdf"])
    resume_text = ""

    if upload:
        with pdfplumber.open(upload) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    resume_text += text + "\n"
        st.success(f"✅ PDF loaded — {len(resume_text)} characters extracted")
        with st.expander("Preview extracted text"):
            st.text(resume_text[:1000] + ("..." if len(resume_text) > 1000 else ""))
    else:
        resume_text = st.text_area(
            "Or paste resume text",
            height=300,
            placeholder="John Doe\nSoftware Engineer\n\nSkills: Python, React, SQL...\nExperience: 3 years at XYZ Corp..."
        )

# ── Job description input ──
with col2:
    st.subheader("💼 Job Description")
    job_text = st.text_area(
        "Paste job description",
        height=350,
        placeholder="We are looking for a Software Engineer with 3+ years of experience in Python, React, and cloud platforms..."
    )

st.divider()

# ── Analyze button ──
analyze_btn = st.button("🔍 Analyze Match", use_container_width=True, type="primary")

if analyze_btn:
    if not resume_text.strip():
        st.error("❌ Please upload or paste a resume.")
    elif not job_text.strip():
        st.error("❌ Please paste a job description.")
    else:
        with st.spinner("🤖 Analyzing with LLaMA 3.1 8B Instant..."):
            try:
                result = analyze_resume(resume_text, job_text, st.session_state.api_key)

                score    = result.get("score", 0)
                verdict  = result.get("verdict", "")
                summary  = result.get("summary", "")
                matched  = result.get("matched_skills", [])
                missing  = result.get("missing_skills", [])
                strengths = result.get("strengths", [])

                st.divider()
                st.subheader("📊 Results")

                m1, m2, m3 = st.columns(3)
                m1.metric("Match Score", f"{score}/100")
                m2.metric("Verdict", verdict)
                m3.metric("Matched Skills", f"{len(matched)} found")

                # Score bar
                st.markdown(f"""
                <div style="background:#eee;border-radius:8px;height:18px;margin:8px 0 16px;">
                  <div style="width:{score}%;background:{'#2d8a4e' if score>=75 else '#e07b00' if score>=50 else '#c0392b'};height:100%;border-radius:8px;"></div>
                </div>
                """, unsafe_allow_html=True)

                col_a, col_b, col_c = st.columns(3)

                with col_a:
                    st.markdown("**✅ Matched Skills**")
                    for skill in matched:
                        st.markdown(f"🟢 {skill}")

                with col_b:
                    st.markdown("**❌ Missing Skills**")
                    for skill in missing:
                        st.markdown(f"🔴 {skill}")

                with col_c:
                    st.markdown("**💪 Strengths**")
                    for s in strengths:
                        st.markdown(f"⭐ {s}")

                st.divider()
                st.markdown("**📝 AI Summary**")
                st.info(summary)

                # ── Save to history ──
                file_exists = os.path.exists(HISTORY_FILE)
                with open(HISTORY_FILE, "a", newline="") as f:
                    writer = csv.DictWriter(f, fieldnames=["timestamp", "score", "verdict", "summary"])
                    if not file_exists:
                        writer.writeheader()
                    writer.writerow({
                        "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                        "score": score,
                        "verdict": verdict,
                        "summary": summary
                    })

                # ── Download report ──
                st.divider()
                report = f"""AI RESUME SCREENER REPORT
========================
Date     : {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}
Score    : {score}/100
Verdict  : {verdict}

MATCHED SKILLS
{chr(10).join(f"- {s}" for s in matched)}

MISSING SKILLS
{chr(10).join(f"- {s}" for s in missing)}

STRENGTHS
{chr(10).join(f"- {s}" for s in strengths)}

SUMMARY
{summary}
"""
                st.download_button(
                    "⬇️ Download Report",
                    data=report,
                    file_name="resume_match_report.txt",
                    mime="text/plain",
                    use_container_width=True
                )

            except json.JSONDecodeError:
                st.error("❌ Could not parse AI response. Please try again.")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")