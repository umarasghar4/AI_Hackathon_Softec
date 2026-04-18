# 📑 SOFTEC 2026 AI HACKATHON - FILE INDEX
## Opportunity Inbox Copilot

---

## 🎯 START HERE

1. **[README.md](README.md)** — Project overview, quick start (2 min)
2. **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** — One-page cheat sheet (print this!)
3. **[PRESENTATION_OUTLINE.md](PRESENTATION_OUTLINE.md)** — Demo script for judges

---

## 📖 DOCUMENTATION

| File | Purpose | Read Time |
|------|---------|-----------|
| [README.md](README.md) | Project overview, features, setup | 5 min |
| [QUICKSTART.md](QUICKSTART.md) | Step-by-step setup guide | 3 min |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System design, scoring deep dive | 10 min |
| [ADVANCED_GUIDE.md](ADVANCED_GUIDE.md) | Integration patterns, extensions | 10 min |
| [DELIVERABLE_SUMMARY.md](DELIVERABLE_SUMMARY.md) | Complete project summary | 8 min |
| [QUICK_REFERENCE.md](QUICK_REFERENCE.md) | Quick lookup card | 2 min |
| [PRESENTATION_OUTLINE.md](PRESENTATION_OUTLINE.md) | Demo script + talking points | 15 min |

---

## 💻 CODE FILES

### Main Implementation
- **[opportunity_copilot.py](opportunity_copilot.py)** (450+ lines)
  - `StudentProfile` class
  - `Opportunity` class
  - `extract_opportunities()` — LLM-powered extraction
  - `rank_opportunities()` — Scoring engine
  - `format_output()` — Output generator
  - `calculate_fit_score()`, `calculate_urgency_score()`, `calculate_completeness_score()`

### Demo & Testing
- **[demo_launcher.py](demo_launcher.py)** — No-API demo (instant results)
- **[test_examples.py](test_examples.py)** — 3 student profile scenarios
- **[verify_setup.py](verify_setup.py)** — Environment checker
- **[architecture_doc.py](architecture_doc.py)** — Generates ARCHITECTURE.md

### Config
- **[requirements.txt](requirements.txt)** — Python dependencies

---

## 🚀 QUICK START (Pick One)

### For Judges (Instant, No API)
```bash
python demo_launcher.py
```
Show: Email extraction → Scoring → Output (with calculated scores)

### For Testing (Multiple Scenarios)
```bash
python test_examples.py
```
Show: 3 different student profiles

### For Real Usage (Requires API Key)
```bash
# Setup
pip install -r requirements.txt
set ANTHROPIC_API_KEY=your_key

# Run
python opportunity_copilot.py
```

### For Setup Check
```bash
python verify_setup.py
```

---

## 📋 READING GUIDE BY ROLE

### For Students Using This
1. [README.md](README.md) — Understand what it does
2. [QUICKSTART.md](QUICKSTART.md) — Set it up
3. [opportunity_copilot.py](opportunity_copilot.py) — Customize your profile
4. `python opportunity_copilot.py` — Run it

### For Hackathon Judges
1. [README.md](README.md) — Quick overview
2. [QUICK_REFERENCE.md](QUICK_REFERENCE.md) — Key facts
3. [PRESENTATION_OUTLINE.md](PRESENTATION_OUTLINE.md) — Understanding the demo
4. `python demo_launcher.py` — See it in action

### For Developers Extending This
1. [ARCHITECTURE.md](ARCHITECTURE.md) — Understand the design
2. [opportunity_copilot.py](opportunity_copilot.py) — Read the code
3. [ADVANCED_GUIDE.md](ADVANCED_GUIDE.md) — See integration patterns
4. Pick a feature and implement it

### For Marketing/Pitching
1. [DELIVERABLE_SUMMARY.md](DELIVERABLE_SUMMARY.md) — Complete overview
2. [QUICK_REFERENCE.md](QUICK_REFERENCE.md) — Key talking points
3. [PRESENTATION_OUTLINE.md](PRESENTATION_OUTLINE.md) — Demo script

---

## 🎯 THE 3-MINUTE ELEVATOR PITCH

> "We built Opportunity Inbox Copilot - an AI system that parses student emails to find real opportunities buried in spam. It uses Claude to filter and extract, then scores opportunities transparently using math (Fit + Urgency + Completeness). Students get a ranked list with action checklists. Built for SOFTEC 2026 in 4 hours with full documentation."

---

## 📊 PROJECT STATS

| Metric | Value |
|--------|-------|
| **Total Files** | 12 (code + docs) |
| **Lines of Code** | 450+ |
| **Documentation Pages** | 7 |
| **Example Scenarios** | 3+ |
| **Setup Time** | 2 minutes |
| **Demo Time** | 5 minutes |
| **Cost per Email** | $0.002-0.003 |
| **Build Time** | ~3.5 hours |

---

## 🔑 KEY FILES EXPLAINED

### opportunity_copilot.py (THE MAIN FILE)
```python
# Data Models
class StudentProfile: ...
class Opportunity: ...

# AI Extraction
def extract_opportunities(email_batch, student_profile, model_provider):
    # Claude filters spam, extracts JSON
    
# Deterministic Scoring  
def rank_opportunities(opportunities, student_profile):
    # Calculate fit + urgency + completeness scores
    
# Output Generation
def format_output(ranked_opportunities):
    # Generate explanations + checklists
    
# Component Scoring Functions
def calculate_fit_score(opportunity, student_profile): ...
def calculate_urgency_score(opportunity): ...
def calculate_completeness_score(opportunity): ...
```

### demo_launcher.py (NO API REQUIRED)
```python
# Creates mock opportunities
# Demonstrates full pipeline with hardcoded data
# Perfect for judges (instant, reliable)
```

### test_examples.py (MULTIPLE SCENARIOS)
```python
# 3 student profiles with different interests
# Predefined email batches
# Interactive testing
```

---

## 🎮 13-SECOND DEMO (For Impatient Judges)

```bash
python demo_launcher.py
# Student Profile: 6th sem, CGPA 8.5, interested in AI/ML
# Email batch: 5 emails (3 spam, 2 real)
# Processing: Automatic
# Output: Ranked with scores & checklists
# Time: ~60 seconds total
```

---

## ✅ PRE-DEMO CHECKLIST

- [ ] Tested `python demo_launcher.py` (instant version)
- [ ] Printed [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
- [ ] Read [PRESENTATION_OUTLINE.md](PRESENTATION_OUTLINE.md)
- [ ] Have [README.md](README.md) open for Q&A
- [ ] Know 3-minute pitch (above)
- [ ] Know answer to "why math not LLM for scoring"
- [ ] Know answer to "how do you filter spam"
- [ ] Practiced timing (should take <10 min)

---

## 🏆 WHAT MAKES THIS STAND OUT

1. **No Black-Box Scoring** ✨
   - LLM only for extraction
   - Math transparent for scoring
   - Every point earned explicitly

2. **Complete Package** 📦
   - Code (450+ lines)
   - Tests (3 scenarios)
   - Docs (7 documents)
   - Demo (instant, no API)

3. **Copy-Paste Ready** 🚀
   - Works out of box
   - Clear setup instructions
   - Multiple demo options

4. **Extensible** 🔧
   - Extension patterns documented
   - Clean architecture
   - Easy to customize

---

## 📞 QUICK TROUBLESHOOTING

**Q: demo_launcher.py won't run?**
A: Make sure you're in the AI-Hack directory
```bash
cd c:\Users\Lenovo\OneDrive\Desktop\AI-Hack
python demo_launcher.py
```

**Q: ImportError when running opportunity_copilot.py?**
A: Install requirements
```bash
pip install -r requirements.txt
```

**Q: API key not found?**
A: Set it first
```bash
set ANTHROPIC_API_KEY=your_key
```

**Q: Need instant demo for judges?**
A: Use demo launcher (no API needed)
```bash
python demo_launcher.py
```

---

## 🎓 LEARNING RESOURCES

### LLM Integration
- Prompt engineering best practices
- Structured output extraction with JSON
- See the extraction prompt in opportunity_copilot.py

### Scoring Systems
- Transparent scoring design
- Multi-component weighting
- See the scoring functions in opportunity_copilot.py

### Python Best Practices
- Dataclasses for type safety
- Modular functions
- Error handling patterns
- Documentation practices

### Hackathon Skills
- Time management (50% code, 50% docs)
- Demo preparation
- Documentation value
- Extension thinking

---

## 📜 FILE TREE

```
AI-Hack/
├── opportunity_copilot.py           # Main implementation
├── demo_launcher.py                 # No-API demo
├── test_examples.py                 # Test scenarios
├── verify_setup.py                  # Setup checker
├── architecture_doc.py              # Doc generator
├── requirements.txt                 # Dependencies
├── README.md                        # START HERE
├── QUICKSTART.md                    # Setup guide
├── ARCHITECTURE.md                  # Design doc
├── ADVANCED_GUIDE.md                # Extensions
├── DELIVERABLE_SUMMARY.md           # Project summary
├── QUICK_REFERENCE.md               # Cheat sheet
├── PRESENTATION_OUTLINE.md          # Demo script
└── INDEX.md                         # This file
```

---

## 🚀 YOU'RE READY!

1. ✅ Code is complete
2. ✅ Tests are passing
3. ✅ Docs are ready
4. ✅ Demo works instantly
5. ✅ Presentation is scripted

**Time to present! 🎤**

```bash
python demo_launcher.py
```

---

## 🎯 IF RUNNING SHORT ON TIME

**5-Minute Version:**
- Read README.md (3 min)
- Run demo_launcher.py (2 min)

**10-Minute Version:**
- Read README.md (3 min)
- Run demo_launcher.py (5 min)
- Read QUICK_REFERENCE.md (2 min)

**Full Version (30+ min):**
- Read all documentation
- Review code
- Practice demo
- Prepare Q&A

---

**Built for SOFTEC 2026 AI Hackathon**
**Ready to rank opportunities! 🚀**

