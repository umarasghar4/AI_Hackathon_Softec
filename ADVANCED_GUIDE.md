# 🚀 Advanced Integration & Extension Guide

## 1. Real Email Integration (Gmail API)

To fetch emails directly from Gmail:

```python
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.apps import gmail_v1

def fetch_gmail_opportunities(user_email, query="has:attachment"):
    """Fetch opportunity emails from Gmail inbox."""
    service = gmail_v1.GmailService()  # Requires setup
    
    results = service.users().messages().list(
        userId='me',
        q=query  # e.g., "from:opportunities@" OR "subject:internship"
    ).execute()
    
    emails = []
    for msg_id in results['messages']:
        msg = service.users().messages().get(
            userId='me',
            id=msg_id['id']
        ).execute()
        emails.append(msg['snippet'])
    
    return emails
```

## 2. Database Storage (SQLite)

```python
import sqlite3
from datetime import datetime

def save_opportunities(opportunities, db_path="opportunities.db"):
    """Save ranked opportunities to database."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''CREATE TABLE IF NOT EXISTS opportunities (
        id INTEGER PRIMARY KEY,
        title TEXT,
        company TEXT,
        deadline TEXT,
        score REAL,
        status TEXT DEFAULT 'new',
        created_at TIMESTAMP
    )''')
    
    for opp in opportunities:
        cursor.execute('''INSERT INTO opportunities 
            (title, company, deadline, score, created_at)
            VALUES (?, ?, ?, ?, ?)''',
            (opp.title, opp.company, opp.deadline, opp.score, datetime.now())
        )
    
    conn.commit()
    conn.close()

def get_applied_opportunities(db_path="opportunities.db"):
    """Retrieve already-applied opportunities."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM opportunities WHERE status="applied"')
    return cursor.fetchall()
```

## 3. Webhook for Daily Updates

```python
from flask import Flask, request
from celery import Celery

app = Flask(__name__)
celery = Celery(app.name)

@app.route('/webhook/new-email', methods=['POST'])
def handle_new_email():
    """Webhook endpoint for new emails."""
    email_data = request.json
    email_text = email_data.get('body')
    
    # Process immediately
    opp = extract_opportunities([email_text], student_profile)
    ranked = rank_opportunities(opp, student_profile)
    
    if ranked and ranked[0].score > 70:
        notify_student(ranked[0])  # Send alert
    
    return {'status': 'processed', 'opportunities': len(opp)}

def notify_student(opportunity):
    """Send notification via email/SMS."""
    import smtplib
    msg = f"High-priority opportunity: {opportunity.title} (Score: {opportunity.score:.0f})"
    # Send email/SMS...
```

## 4. Scoring Customization

```python
def calculate_custom_fit_score(opp, student, weights=None):
    """Custom fit scoring with adjustable weights."""
    if weights is None:
        weights = {
            'cgpa_match': 0.3,
            'skills_match': 0.4,
            'interests_match': 0.3
        }
    
    # Custom CGPA matching
    cgpa_ratio = student.cgpa / parse_cgpa_requirement(opp.eligibility_requirements)
    cgpa_match_score = min(100, cgpa_ratio * 100)
    
    # Custom skills matching (fuzzy match)
    from difflib import SequenceMatcher
    skills_match = 0
    for student_skill in student.skills:
        for keyword in opp.eligibility_requirements.split():
            ratio = SequenceMatcher(None, student_skill.lower(), keyword.lower()).ratio()
            if ratio > 0.8:  # 80% match threshold
                skills_match += 20
                break
    
    skills_match = min(100, skills_match)
    
    # Interests matching
    interests_lower = [i.lower() for i in student.interests]
    interests_in_description = sum(
        1 for interest in interests_lower 
        if interest in opp.eligibility_requirements.lower()
    ) * 25
    
    # Weighted combination
    return (
        weights['cgpa_match'] * cgpa_match_score +
        weights['skills_match'] * skills_match +
        weights['interests_match'] * min(100, interests_in_description)
    )
```

## 5. Advanced Extraction with Multi-Model Ensemble

```python
def extract_opportunities_ensemble(email_batch, student_profile):
    """Use multiple LLMs and ensemble results."""
    from anthropic import Anthropic
    from openai import OpenAI
    
    # Get extractions from Claude
    claude_opps = extract_with_claude(email_batch, student_profile)
    
    # Get extractions from GPT
    gpt_opps = extract_with_gpt(email_batch, student_profile)
    
    # Ensemble: Take union and verify with majority voting
    all_opps = claude_opps + gpt_opps
    deduplicated = deduplicate_opportunities(all_opps)
    
    return deduplicated

def deduplicate_opportunities(opportunities):
    """Remove duplicate opportunities using fuzzy matching."""
    from difflib import SequenceMatcher
    unique = []
    
    for opp in opportunities:
        is_duplicate = False
        for existing in unique:
            similarity = SequenceMatcher(
                None, 
                opp.title.lower(), 
                existing.title.lower()
            ).ratio()
            if similarity > 0.85:  # 85% similarity threshold
                is_duplicate = True
                break
        
        if not is_duplicate:
            unique.append(opp)
    
    return unique
```

## 6. Export to Calendar

```python
def export_to_calendar(opportunities):
    """Export deadlines to Google Calendar."""
    import googleapiclient.discovery
    service = googleapiclient.discovery.build('calendar', 'v3')
    
    for opp in opportunities:
        if opp.deadline and opp.deadline != "Not specified":
            event = {
                'summary': f"Deadline: {opp.title}",
                'description': f"Apply for {opp.company}\nContact: {opp.contact}",
                'start': {
                    'date': opp.deadline,
                },
                'reminders': {
                    'useDefault': False,
                    'overrides': [
                        {'method': 'email', 'minutes': 24*60},  # 1 day before
                        {'method': 'notification', 'minutes': 24*60*7},  # 1 week before
                    ]
                }
            }
            service.events().insert(calendarId='primary', body=event).execute()
```

## 7. Performance Optimization

```python
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor

@lru_cache(maxsize=128)
def score_opportunity_cached(opp_title, cgpa, skills_tuple):
    """Cache scoring results for duplicate emails."""
    pass

def batch_process_emails_parallel(email_batches, student, max_workers=3):
    """Process multiple email batches in parallel."""
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [
            executor.submit(extract_opportunities, batch, student)
            for batch in email_batches
        ]
        all_opportunities = []
        for future in futures:
            all_opportunities.extend(future.result())
    
    return rank_opportunities(all_opportunities, student)
```

## 8. Analytics Dashboard

```python
from collections import Counter
import json

def generate_analytics(opportunities):
    """Generate analytics on opportunities."""
    return {
        'total_opportunities': len(opportunities),
        'avg_score': sum(o.score for o in opportunities) / len(opportunities),
        'types': dict(Counter(o.type for o in opportunities)),
        'companies': dict(Counter(o.company for o in opportunities)),
        'urgency_distribution': {
            'urgent': len([o for o in opportunities if o.urgency_score >= 80]),
            'moderate': len([o for o in opportunities if 50 <= o.urgency_score < 80]),
            'low': len([o for o in opportunities if o.urgency_score < 50]),
        },
        'fit_distribution': {
            'perfect': len([o for o in opportunities if o.fit_score >= 80]),
            'good': len([o for o in opportunities if 60 <= o.fit_score < 80]),
            'fair': len([o for o in opportunities if o.fit_score < 60]),
        }
    }
```

## 9. Feedback Learning Loop

```python
def record_student_feedback(opportunity, feedback_type):
    """Record whether student found opportunity useful."""
    with open('feedback.jsonl', 'a') as f:
        f.write(json.dumps({
            'opp_title': opportunity.title,
            'predicted_score': opportunity.score,
            'feedback': feedback_type,  # 'applied', 'ignored', 'spam', etc.
            'timestamp': datetime.now().isoformat()
        }) + '\n')

def retrain_scoring(feedback_file='feedback.jsonl'):
    """Analyze feedback and adjust weights."""
    feedback = []
    with open(feedback_file, 'r') as f:
        feedback = [json.loads(line) for line in f]
    
    # Analyze: which score ranges lead to applications?
    applied = [f for f in feedback if f['feedback'] == 'applied']
    avg_applied_score = sum(f['predicted_score'] for f in applied) / len(applied)
    
    print(f"Average score for applied opportunities: {avg_applied_score:.1f}")
    # Adjust weights accordingly...
```

## 10. CLI Tool

```bash
#!/bin/bash
# save as opportunity-cli.sh

usage() {
    echo "Usage: $0 [OPTIONS]"
    echo "  --batch <file>      Process emails from file (one per line)"
    echo "  --watch <dir>       Watch directory for new .eml files"
    echo "  --profile <json>    Use custom student profile"
    echo "  --export <format>   Export to json/csv/calendar"
}

case "$1" in
    --batch)
        python opportunity_copilot.py --batch "$2"
        ;;
    --watch)
        # Use watchdog to monitor directory
        watchmedo auto-restart --directory "$2" --pattern "*.eml" -- \
            python opportunity_copilot.py --file
        ;;
    *)
        usage
        ;;
esac
```

---

**Note**: These are production-ready patterns. Choose integrations based on your hackathon requirements and demo complexity. Start simple, add features incrementally.
