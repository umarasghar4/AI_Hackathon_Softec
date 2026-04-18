# 🎯 Opportunity Inbox Copilot - QUICKSTART

## 1️⃣ Setup (2 minutes)

```bash
# Install dependencies
pip install -r requirements.txt

# Set API key (choose one)
# For Anthropic (Claude):
set ANTHROPIC_API_KEY=your_key_here

# FOR OpenAI (GPT):
set OPENAI_API_KEY=your_key_here
```

## 2️⃣ Run the Script

```bash
python opportunity_copilot.py
```

This will:
- ✅ Parse the 5 example emails (3 spam, 2 real opportunities)
- ✅ Extract opportunity details using Claude
- ✅ Score each opportunity (Fit + Urgency + Completeness)
- ✅ Generate rankings with explanations and checklists
- ✅ Export to `ranked_opportunities.json`

## 3️⃣ Use Your Own Emails

Edit `opportunity_copilot.py` and replace the `email_batch` list:

```python
email_batch = [
    "Your email 1 here...",
    "Your email 2 here...",
    # ... add more emails
]
```

## 📊 Scoring Breakdown

Each opportunity is scored 0-100 based on:

- **Fit (40%)**: CGPA requirement match + Skills alignment
- **Urgency (35%)**: Days until deadline (closer = higher score)
- **Completeness (25%)**: Information quality (company, contact, docs)

**Total Score = (Fit × 0.40) + (Urgency × 0.35) + (Completeness × 0.25)**

All calculations are fully transparent and logged in output.

## 🎯 Key Features

✅ **AI-Powered Spam Filtering**: Claude automatically filters non-genuine opportunities
✅ **Structured Extraction**: Pulls title, company, deadline, eligibility, contact, docs
✅ **Mathematical Scoring**: No black-box LLM scoring - all transparent math
✅ **Practical Actions**: Auto-generated checklists for each opportunity
✅ **Student Context**: Considers degree, semester, CGPA, skills, interests

## 📝 Customize Student Profile

In `opportunity_copilot.py`, line ~250:

```python
student = StudentProfile(
    degree="B.Tech Computer Science & Engineering",
    semester=6,
    cgpa=8.5,
    skills=["Python", "Machine Learning", "Web Development", "SQL"],
    interests=["AI/ML", "Startups", "Web3", "Data Science"]
)
```

## 🔧 Switch Between Anthropic & OpenAI

In the function call:

```python
# Use Claude (cheaper, usually better for extraction)
opportunities = extract_opportunities(email_batch, student, model_provider="anthropic")

# OR use GPT-4
opportunities = extract_opportunities(email_batch, student, model_provider="openai")
```

## 📤 Output Format

```
🎯 OPPORTUNITY INBOX COPILOT - RANKINGS
================================================================

RANK #1: Summer 2026 ML Internship Program
  Company: Google Research India | Type: Internship
  Score: 87.3/100
    └─ Fit: 85 | Urgency: 92 | Completeness: 92
  Deadline: 2026-05-15
  ✨ Why this matters: Your B.Tech profile is a great fit • ⏰ Deadline approaching - act soon • From Google Research India
  📋 Action Checklist:
      ☐ 📧 Reach out to: internship@google.com
      ☐ 📄 Prepare: Resume, SOP, Last 2 semesters transcripts
      ☐ ⏰ Submit by: 2026-05-15
      ☐ 🔍 Research Google Research India culture & values
      ☐ ✍️ Customize application for this role
```

## ⚡ Pro Tips for Hackathon

1. **Batch Processing**: The script can handle 5-15 emails at once (LLM token limit)
2. **Cost**: Anthropic Claude is ~50% cheaper than GPT-4 for this task
3. **Quality**: Claude 3.5 Sonnet beats GPT-4 Turbo for structured extraction
4. **Extensions**: Easy to add email attachment parsing, calendar integration, etc.

---

**Good luck at SOFTEC 2026! 🚀**
