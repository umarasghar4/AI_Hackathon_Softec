#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Streamlit Web Interface for Opportunity Inbox Copilot
SOFTEC 2026 AI Hackathon
"""

import sys
import io

# Fix Unicode/emoji output on Windows console
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import streamlit as st
import json
from datetime import datetime
from opportunity_copilot import (
    StudentProfile,
    extract_opportunities,
    rank_opportunities,
    format_output
)

# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="Opportunity Inbox Copilot",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== CUSTOM STYLING ====================
st.markdown("""
<style>
    .metric-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        border-left: 5px solid #0066cc;
    }
    .score-high {
        color: #28a745;
        font-weight: bold;
        font-size: 20px;
    }
    .score-medium {
        color: #ffc107;
        font-weight: bold;
        font-size: 20px;
    }
    .score-low {
        color: #dc3545;
        font-weight: bold;
        font-size: 20px;
    }
</style>
""", unsafe_allow_html=True)

# ==================== SIDEBAR: STUDENT PROFILE FORM ====================
st.sidebar.title("📋 Student Profile")
st.sidebar.markdown("---")

with st.sidebar:
    # Student degree/stream
    degree = st.text_input(
        "Degree & Stream",
        value="B.Tech Computer Science & Engineering",
        placeholder="e.g., B.Tech CSE, MBA, B.S. Data Science"
    )
    
    # Semester
    semester = st.selectbox(
        "Current Semester",
        options=range(1, 9),
        index=5,  # Default to 6th semester
        help="Select your current semester (1-8)"
    )
    
    # CGPA
    cgpa = st.number_input(
        "CGPA (on 10-point scale)",
        min_value=0.0,
        max_value=10.0,
        value=8.5,
        step=0.1,
        help="Your cumulative GPA"
    )
    
    # Skills (comma-separated)
    skills_input = st.text_input(
        "Skills (comma-separated)",
        value="Python, Machine Learning, Web Development, SQL",
        placeholder="e.g., Python, React, Data Analysis"
    )
    skills = [s.strip() for s in skills_input.split(",") if s.strip()]
    
    # Interests (comma-separated)
    interests_input = st.text_input(
        "Interests (comma-separated)",
        value="AI/ML, Startups, Innovation, Big Tech",
        placeholder="e.g., AI/ML, Finance, Consulting"
    )
    interests = [i.strip() for i in interests_input.split(",") if i.strip()]
    
    st.sidebar.markdown("---")
    st.sidebar.info(
        "📌 This profile will be used to match and score opportunities "
        "based on your qualifications and interests."
    )

# ==================== MAIN PAGE ====================
st.title("🎯 Opportunity Inbox Copilot")
st.markdown(
    "**An AI-powered email parser that ranks opportunities by relevance**  \n"
    "*Filters spam, extracts structured data, and scores by Fit + Urgency + Completeness*"
)

st.markdown("---")

# Email input section
st.subheader("📧 Paste Your Emails")
st.markdown(
    "Paste 5-15 emails (one after another). The system will automatically "
    "filter spam and extract genuine opportunities."
)

emails_text = st.text_area(
    "Paste emails here (separate multiple emails with --- or just paste them all):",
    height=300,
    placeholder="""Paste your email 1 here...

---

Paste your email 2 here...

---

Paste your email 3 here...
    """,
    key="email_input"
)

# Parse emails from text
def parse_emails(text):
    """Split emails by common separators."""
    if not text.strip():
        return []
    
    # Try splitting by common separators
    separators = ["---", "\n---\n", "=" * 50, "\n\n=====\n\n"]
    emails = [text]
    
    for sep in separators:
        if sep in text:
            emails = text.split(sep)
            break
    
    # Filter empty emails and clean up
    emails = [e.strip() for e in emails if e.strip()]
    return emails

# Rank button
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    rank_button = st.button(
        "🚀 Rank Opportunities",
        type="primary",
        use_container_width=True,
        help="Parse emails and rank opportunities"
    )

with col2:
    clear_button = st.button(
        "🗑️ Clear All",
        use_container_width=True,
        help="Clear all inputs"
    )

with col3:
    demo_button = st.button(
        "📚 Load Demo",
        use_container_width=True,
        help="Load example emails"
    )

# Handle clear button
if clear_button:
    st.session_state.email_input = ""
    st.rerun()

# Handle demo button
if demo_button:
    demo_emails = """Hi there,

We're excited to invite you to apply for our Summer 2026 ML Internship Program.

We're looking for:
- B.Tech/BS students in 4th-7th semester
- CGPA >= 7.5
- Strong Python and ML knowledge
- Experience with TensorFlow/PyTorch preferred but not required

This is a 3-month paid internship at Google Research India. You'll work on
cutting-edge AI projects.

Deadline: May 15, 2026
Required docs: Resume, SOP, Last 2 semesters transcripts

Apply here: careers.google.com/opportunity-123
Contact: internship@google.com

---

DataMind Labs is seeking exceptional students for our 12-week fellowship:

Eligibility:
- B.Tech/BS/MBA in any stream
- Strong analytical skills
- Basic Python/SQL knowledge
- CGPA >= 7.0 (exceptional candidates with lower CGPA may apply)

What you'll do:
- Work on real business problems
- Learn from industry experts
- Build portfolio projects
- Potential for full-time offer

Rolling admissions (Apply ASAP!)
Apply: datamind-labs.com/apply
Questions: fellows@datamind-labs.com"""
    
    st.session_state.email_input = demo_emails
    st.rerun()

# ==================== MAIN LOGIC ====================
if rank_button:
    # Create student profile
    student_profile = StudentProfile(
        degree=degree,
        semester=semester,
        cgpa=cgpa,
        skills=skills,
        interests=interests
    )
    
    # Parse emails
    email_batch = parse_emails(emails_text)
    
    if not email_batch:
        st.error("❌ Please paste at least one email!")
    else:
        # Processing container
        with st.spinner("🔄 Processing emails..."):
            try:
                # Step 1: Extract opportunities
                st.info(f"📧 Processing {len(email_batch)} emails...")
                opportunities = extract_opportunities(
                    email_batch,
                    student_profile,
                    model_provider="anthropic"
                )
                
                # Step 2: Rank opportunities
                st.info("🧮 Calculating scores...")
                ranked_ops = rank_opportunities(opportunities, student_profile)
                
                # Store in session state for display
                st.session_state.ranked_ops = ranked_ops
                st.session_state.student_profile = student_profile
                
            except Exception as e:
                st.error(f"❌ Error processing emails: {str(e)}")
                st.info("💡 Make sure you have set ANTHROPIC_API_KEY environment variable")

# ==================== DISPLAY RESULTS ====================
if "ranked_ops" in st.session_state and st.session_state.ranked_ops:
    ranked_ops = st.session_state.ranked_ops
    student_profile = st.session_state.student_profile
    
    st.markdown("---")
    
    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "📊 Opportunities Found",
            len(ranked_ops),
            "genuine opportunities"
        )
    
    with col2:
        avg_score = sum(o.score for o in ranked_ops) / len(ranked_ops) if ranked_ops else 0
        st.metric(
            "⭐ Average Score",
            f"{avg_score:.1f}",
            "out of 100"
        )
    
    with col3:
        max_score = max((o.score for o in ranked_ops), default=0)
        st.metric(
            "🏆 Top Score",
            f"{max_score:.1f}",
            "highest ranked"
        )
    
    with col4:
        urgent = len([o for o in ranked_ops if o.urgency_score >= 80])
        st.metric(
            "⏰ Urgent",
            urgent,
            "deadline ≤7 days"
        )
    
    st.markdown("---")
    st.subheader("📋 Ranked Opportunities")
    
    # Display each opportunity in an expander
    for rank, opp in enumerate(ranked_ops, 1):
        # Color code based on score
        if opp.score >= 80:
            score_color = "score-high"
            emoji = "🟢"
        elif opp.score >= 60:
            score_color = "score-medium"
            emoji = "🟡"
        else:
            score_color = "score-low"
            emoji = "🔴"
        
        # Expander header with score
        with st.expander(
            f"{emoji} **RANK #{rank}:** {opp.title} — Score: {opp.score:.1f}/100",
            expanded=(rank == 1)  # First one expanded by default
        ):
            # Create columns for layout
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("### 🏢 Opportunity Details")
                st.markdown(f"**Company:** {opp.company}")
                st.markdown(f"**Type:** {opp.type}")
                st.markdown(f"**Deadline:** {opp.deadline}")
                st.markdown(f"**Contact:** {opp.contact[:50]}...")
            
            with col2:
                st.markdown("### 📊 Score Breakdown")
                
                # Score metrics
                col_fit, col_urg, col_comp = st.columns(3)
                with col_fit:
                    st.metric(
                        "Fit",
                        f"{opp.fit_score:.0f}",
                        "40% weight",
                        help="CGPA + Skills match"
                    )
                with col_urg:
                    st.metric(
                        "Urgency",
                        f"{opp.urgency_score:.0f}",
                        "35% weight",
                        help="Deadline proximity"
                    )
                with col_comp:
                    st.metric(
                        "Completeness",
                        f"{opp.completeness_score:.0f}",
                        "25% weight",
                        help="Information quality"
                    )
                
                # Score formula
                st.markdown("**Formula:**")
                st.code(
                    f"({opp.fit_score:.0f}×0.4) + ({opp.urgency_score:.0f}×0.35) + ({opp.completeness_score:.0f}×0.25)"
                    f" = {opp.score:.1f}",
                    language="python"
                )
            
            with col3:
                st.markdown("### ✨ Why This Matters")
                st.info(opp.explanation or "A relevant opportunity for you")
                
                st.markdown("### 📝 Eligibility Requirements")
                st.text(opp.eligibility_requirements or "Not clearly specified")
            
            # Divider
            st.divider()
            
            # Action Checklist
            st.markdown("### ✅ Action Checklist")
            st.markdown("*Track your progress towards applying:*")
            
            # Initialize checklist state if not present
            if f"checklist_{rank}" not in st.session_state:
                st.session_state[f"checklist_{rank}"] = {
                    i: False for i in range(len(opp.action_checklist))
                }
            
            # Display checkboxes for each action
            for i, action in enumerate(opp.action_checklist):
                col_check, col_action = st.columns([0.5, 9.5])
                with col_check:
                    st.session_state[f"checklist_{rank}"][i] = st.checkbox(
                        "✓",
                        value=st.session_state[f"checklist_{rank}"][i],
                        key=f"check_{rank}_{i}"
                    )
                with col_action:
                    # Apply strikethrough styling if checked
                    if st.session_state[f"checklist_{rank}"][i]:
                        st.markdown(f"~~{action}~~")
                    else:
                        st.markdown(f"• {action}")
            
            # Progress bar
            completed = sum(st.session_state[f"checklist_{rank}"].values())
            total = len(opp.action_checklist)
            progress = completed / total if total > 0 else 0
            st.progress(progress)
            st.caption(f"Progress: {completed}/{total} tasks completed")
            
            # Required documents section
            if opp.required_documents:
                st.markdown("### 📄 Required Documents")
                for doc in opp.required_documents:
                    st.markdown(f"• {doc}")
    
    # Export section
    st.markdown("---")
    st.subheader("💾 Export Results")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # JSON export
        json_export = json.dumps(
            [
                {
                    "rank": i + 1,
                    "title": opp.title,
                    "company": opp.company,
                    "type": opp.type,
                    "score": round(opp.score, 2),
                    "fit": round(opp.fit_score, 2),
                    "urgency": round(opp.urgency_score, 2),
                    "completeness": round(opp.completeness_score, 2),
                    "deadline": opp.deadline,
                    "contact": opp.contact,
                    "eligibility": opp.eligibility_requirements,
                    "required_docs": opp.required_documents,
                    "explanation": opp.explanation
                }
                for i, opp in enumerate(ranked_ops)
            ],
            indent=2
        )
        
        st.download_button(
            label="📥 Download as JSON",
            data=json_export,
            file_name=f"opportunities_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            mime="application/json",
            use_container_width=True
        )
    
    with col2:
        # Text export
        text_export = format_output(ranked_ops, student_profile)
        st.download_button(
            label="📄 Download as Text",
            data=text_export,
            file_name=f"opportunities_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True
        )

# ==================== FOOTER ====================
st.markdown("---")
st.markdown("""
### 🎓 About Opportunity Inbox Copilot

Built for **SOFTEC 2026 AI Hackathon**

**How It Works:**
1. 🤖 **AI Extraction** (Claude): Filters spam, extracts structured data
2. 🧮 **Deterministic Scoring**: Calculates Fit + Urgency + Completeness
3. 📋 **Actionable Output**: Ranked with explanations and checklists

**Scoring Breakdown:**
- **Fit (40%)**: CGPA & skills match
- **Urgency (35%)**: Days until deadline
- **Completeness (25%)**: Information quality

**Pro Tips:**
- Paste 5-15 emails at once
- Use the checklist to track your application progress
- Download results for offline reference
- Results are calculated locally (transparent scoring)

---
*Made with ❤️ for students | [GitHub](https://github.com) | [Code](opportunity_copilot.py)*
""")
