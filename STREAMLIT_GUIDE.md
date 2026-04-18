# 🌐 Streamlit Web App - User Guide

## Quick Start (2 Minutes)

### 1. Install Streamlit
```bash
pip install -r requirements.txt
```

### 2. Set API Key
```bash
# Windows
set ANTHROPIC_API_KEY=your_api_key

# Linux/Mac
export ANTHROPIC_API_KEY=your_api_key
```

### 3. Run the App
```bash
streamlit run streamlit_app.py
```

Opens automatically at: `http://localhost:8501`

---

## 📺 Interface Overview

### Left Sidebar: Student Profile Form
- **Degree & Stream**: Enter your degree (e.g., "B.Tech CSE")
- **Semester**: Select 1-8
- **CGPA**: Enter your GPA (0.0-10.0)
- **Skills**: Comma-separated list (e.g., "Python, ML, Web Dev")
- **Interests**: Comma-separated list (e.g., "AI/ML, Startups")

✨ **This profile is used to score opportunities based on your qualifications**

### Main Page: Email Input
1. **Paste Your Emails** → Text area where you can paste 5-15 emails
2. **Rank Opportunities** → Button to process and rank
3. **Load Demo** → Load example emails instantly
4. **Clear All** → Reset everything

---

## 🎮 How to Use

### Step 1: Configure Your Profile
Edit the sidebar form with your actual information:
- Your degree and stream
- Current semester
- Your CGPA
- Your skills
- Your career interests

### Step 2: Paste Emails
Paste your emails into the text area. You can:
- Paste raw emails one after another
- Separate them with `---`
- Paste them with natural spacing

Example:
```
Email from Google...

---

Email from McKinsey...
```

### Step 3: Click "Rank Opportunities"
The system will:
1. Parse emails using AI
2. Filter out spam
3. Extract structured data
4. Calculate scores
5. Display results

### Step 4: Review Ranked Opportunities
Each opportunity shows:
- **Rank #** and Title
- **Score breakdown** (Fit/Urgency/Completeness)
- **Why it matters** (personalized explanation)
- **Score formula** (transparent calculation)
- **Eligibility requirements**
- **Action Checklist** (interactive with checkboxes)
- **Required documents**

### Step 5: Track Your Progress
Use the **Action Checklist**:
- ✓ Check off completed tasks
- 📊 See progress bar
- 📥 Download results when done

---

## 📊 Understanding Your Scores

### Overall Score (0-100)
```
Total = (Fit × 0.40) + (Urgency × 0.35) + (Completeness × 0.25)
```

### Component Scores

**Fit Score (40% weight)** — "Are you qualified?"
- Your CGPA vs. requirement
- Your skills vs. job requirements
- Your interests vs. opportunity type
- Range: 0-100 (higher = better match)

**Urgency Score (35% weight)** — "How much time do you have?"
- Today: 100 points
- ≤7 days: 85-99 points
- 7-30 days: 60-84 points
- >30 days: 30-60 points (decreasing)
- Rolling: 50 points
- Expired: 0 points

**Completeness Score (25% weight)** — "Is the info complete?"
- Has title, company, deadline? → +15 each
- Has eligibility, docs, contact? → +15 each
- Has evidence/proof? → +10
- Range: 0-100 (higher = more complete)

---

## 🎯 Score Examples

**🟢 Score 80-100 (Excellent Match)**
- You're highly qualified (Fit: 80+)
- Deadline is urgent (Urgency: 80+)
- All details provided (Completeness: 80+)
- **Recommendation:** Apply immediately!

**🟡 Score 60-79 (Good Match)**
- You meet most requirements (Fit: 60+)
- Moderate time remaining (Urgency: 60+)
- Most details provided (Completeness: 60+)
- **Recommendation:** Prioritize this after top-ranked

**🔴 Score <60 (Fair Match)**
- Stretch opportunity or lower priority
- Still worth considering
- **Recommendation:** Apply if time permits

---

## 📥 Export Your Results

### Download as JSON
- Machine-readable format
- Can import into spreadsheets
- Contains all scores and details
- Filename: `opportunities_YYYYMMDD_HHMMSS.json`

### Download as Text
- Human-readable format
- Can print or email
- Includes all checklists
- Filename: `opportunities_YYYYMMDD_HHMMSS.txt`

---

## 💾 Session Features

### Interactive Checklist
- Click checkboxes to track progress
- Progress bar updates automatically
- State persists during your session
- Helps you stay organized

### Expandable Sections
- First opportunity expanded by default
- Click to expand/collapse others
- Clean interface for many opportunities
- Score color-coded (🟢 🟡 🔴)

---

## ❓ Troubleshooting

### App won't start
```bash
# Check if streamlit is installed
pip install streamlit

# Run again
streamlit run streamlit_app.py
```

### "ANTHROPIC_API_KEY not found"
```bash
# Set it first
set ANTHROPIC_API_KEY=sk-...  # Windows
export ANTHROPIC_API_KEY=sk-...  # Linux/Mac

# Then run
streamlit run streamlit_app.py
```

### No opportunities found
- Paste more email content
- Make sure emails contain opportunity details
- Check that they're not all spam
- Try the "Load Demo" button to test

### Slow processing
- First run might be slow (LLM API call)
- Subsequent runs should be faster
- Check internet connection
- API call timeout: 30-60 seconds is normal

### Checklist not saving
- Checklists are per-session (not persistent)
- Gets reset if you close the browser
- Download results to save permanently

---

## 🔒 Privacy & Security

**What happens to your data:**
- ✅ Emails sent to Claude API (Anthropic)
- ✅ Not stored after processing
- ✅ Student profile stays local
- ✅ Results can be exported/saved by you
- ❌ No data sold or shared

**API Key:**
- Keep `ANTHROPIC_API_KEY` secret
- Don't commit to git
- Regenerate if accidentally shared

---

## 🚀 Pro Tips

1. **Paste Raw Emails**: Copy-paste directly from Gmail/Outlook
   - No need to clean up formatting
   - AI handles messy text

2. **Use Demo**: Click "Load Demo" to see how it works
   - Instant results
   - No API lag
   - Perfect for testing

3. **Update Profile**: Change skills/interests to see different scores
   - Lower CGPA? Focus on opportunities with no requirement
   - New skills? Re-score to see impact
   - New interests? Scores adjust automatically

4. **Track Progress**: Use checklist to stay accountable
   - Check off as you complete each task
   - See your progress visually
   - Print results when done

5. **Download Early**: Export results once complete
   - JSON for analysis
   - Text for sharing
   - Saves permanently

6. **Refresh for More**: Process new batch of emails
   - Click "Clear All"
   - Paste new emails
   - Rank again

---

## ⚙️ Customizing the App

### Change Default Profile
Edit `streamlit_app.py` lines 60-85:
```python
degree = st.text_input(
    "Degree & Stream",
    value="YOUR DEGREE HERE",  # ← Change this
    ...
)
```

### Adjust Scoring Weights
Edit `opportunity_copilot.py` line 293:
```python
total_score = (fit * 0.50) + (urgency * 0.30) + (completeness * 0.20)  # ← Change weights
```

### Change Color Scheme
Edit `streamlit_app.py` lines 149-153:
```python
if opp.score >= 85:  # ← Adjust thresholds
    score_color = "score-high"
```

---

## 📞 Support

### Common Issues

**Q: How many emails can I paste?**
A: 5-15 at once (LLM token limit). Process in batches if you have more.

**Q: Can I use this offline?**
A: No, it requires Claude API connection for email processing.

**Q: How much does it cost?**
A: ~$0.01-0.05 per batch of 10 emails (Anthropic pricing).

**Q: Can I schedule automatic emails?**
A: Not in web app, but possible with extensions (see ADVANCED_GUIDE.md).

**Q: Can I integrate with Gmail?**
A: Yes! See ADVANCED_GUIDE.md for Gmail integration code.

---

## 🎓 Learning Resources

### Understanding Scores
- See `ARCHITECTURE.md` for scoring formulas
- See `QUICKSTART.md` for examples
- See `DELIVERABLE_SUMMARY.md` for design decisions

### Extending the App
- See `ADVANCED_GUIDE.md` for integration patterns
- See `opportunity_copilot.py` for core logic
- See `demo_launcher.py` for non-web version

---

## 📱 Mobile Access

The Streamlit app is responsive but works best on:
- ✅ Desktop/Laptop (recommended)
- ✅ Tablet (good)
- ⚠️ Mobile (readable but cramped)

**Tip:** For the best experience, use on a larger screen.

---

## 🎉 You're Ready!

```bash
streamlit run streamlit_app.py
```

Paste some emails and start ranking opportunities! 🚀

---

**Built for SOFTEC 2026 AI Hackathon** | [Documentation](README.md) | [Code](opportunity_copilot.py)
