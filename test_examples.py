#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Example usage and test cases for Opportunity Inbox Copilot.
Run this to see the system in action with different student profiles.
"""

import sys
import io

# Fix Unicode/emoji output on Windows console
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from opportunity_copilot import (
    StudentProfile,
    extract_opportunities,
    rank_opportunities,
    format_output
)

# Sample email batches for testing
EMAILS_BATCH_1 = [
    """
Subject: Summer 2026 ML Internship - Google Research

Dear Student,

Google Research India is hiring summer interns for our machine learning team.

Requirements:
- B.Tech/BS in Computer Science or related field
- Min CGPA: 7.5
- Strong Python programming
- Familiarity with ML frameworks (TensorFlow/PyTorch)

3-month program, paid position
Deadline: May 15, 2026

Apply: careers.google.com/research-interns
Contact: ml-interns@google.com
    """,
    
    """
BLOCKCHAIN REVOLUTION - GET RICH QUICK!!!
Limited slots for our exclusive AI trading masterclass.
Learn to make $50K/month with ChatGPT and crypto.
ONLY $99 to join!!!

[TOTALLY LEGITIMATE BUTTON]
    """,
    
    """
McKinsey & Company - Consulting Internship 2026

We're hiring for our summer consulting program across all markets.

What we're looking for:
- Outstanding analytical skills
- Minimum 3.5 GPA (undergrad) or 3.7 (graduate)
- Interest in business + technology
- Any degree stream welcome

1-month program, competitive stipend
Rolling admissions

Apply: mckinsey.com/careers
    """,
    
    """
DataMind Fellowship - AI/Data Science Track

12-week intensive fellowship for students passionate about AI.
Work on real-world problems. Build portfolio. Network with experts.

Eligibility: Any degree, CGPA >= 7.0, basic Python
Rolling admissions

Apply: datamind-labs.com/apply
Email: fellows@datamind-labs.com
    """
]

EMAILS_BATCH_2 = [
    """
Credit Card Offer - 0% APR for 12 Months!
Special student rates. Limited time only. Click here!
    """,
    
    """
Jane Street Summer Internship 2026

Jane Street is looking for talented students for our summer internship program.

Who we're looking for:
- Strong problem-solving abilities
- Comfort with mathematical thinking
- Any major/degree accepted
- Min CGPA 3.5

10-week paid internship in NYC
Deadline: March 31, 2026 (URGENT - 2 WEEKS!)

Apply: janestreet.com/careers
Contact: internships@janestreet.com
    """,
    
    """
FREE WEBINAR: Make Your First $1000 With AI!
Join 10,000+ students. Limited seats. Register ASAP!
    """,
]

# Test 1: ML-focused student
def test_ml_student():
    print("\n" + "="*70)
    print("TEST 1: ML-focused 6th semester student")
    print("="*70 + "\n")
    
    student = StudentProfile(
        degree="B.Tech Computer Science",
        semester=6,
        cgpa=8.5,
        skills=["Python", "TensorFlow", "PyTorch", "SQL", "Statistics"],
        interests=["AI/ML", "Research", "Big Tech"]
    )
    
    opportunities = extract_opportunities(EMAILS_BATCH_1, student, model_provider="anthropic")
    ranked = rank_opportunities(opportunities, student)
    output = format_output(ranked)
    print(output)
    
    return ranked


# Test 2: Finance/consulting student
def test_consulting_student():
    print("\n" + "="*70)
    print("TEST 2: Finance/Consulting focused student")
    print("="*70 + "\n")
    
    student = StudentProfile(
        degree="B.Com Finance",
        semester=5,
        cgpa=7.2,
        skills=["Excel", "Data Analysis", "Business Acumen", "Financial Modeling"],
        interests=["Consulting", "Finance", "Startups"]
    )
    
    opportunities = extract_opportunities(EMAILS_BATCH_1, student, model_provider="anthropic")
    ranked = rank_opportunities(opportunities, student)
    output = format_output(ranked, student)
    print(output)
    
    return ranked


# Test 3: High-urgency batch
def test_urgent_batch():
    print("\n" + "="*70)
    print("TEST 3: High-urgency batch (2/4 are spam)")
    print("="*70 + "\n")
    
    student = StudentProfile(
        degree="B.Tech CSE",
        semester=7,
        cgpa=8.8,
        skills=["Python", "Quantitative Analysis", "C++"],
        interests=["Finance", "Problem Solving"]
    )
    
    opportunities = extract_opportunities(EMAILS_BATCH_2, student, model_provider="anthropic")
    ranked = rank_opportunities(opportunities, student)
    output = format_output(ranked, student)
    print(output)
    
    return ranked


if __name__ == "__main__":
    import sys
    
    print("""
╔════════════════════════════════════════════════════════════╗
║  Opportunity Inbox Copilot - Test Suite                   ║
║  SOFTEC 2026 AI Hackathon                                  ║
╚════════════════════════════════════════════════════════════╝

This script tests the system with different student profiles
and email batches to showcase capabilities.

IMPORTANT: Make sure you have set your API key:
- Windows: set ANTHROPIC_API_KEY=your_key
- Linux/Mac: export ANTHROPIC_API_KEY=your_key

Select a test:
  1. ML-focused student (default)
  2. Finance/Consulting student
  3. High-urgency batch with spam
  4. Run all tests
    """)
    
    choice = input("Enter choice (1-4) [default=1]: ").strip() or "1"
    
    try:
        if choice == "1":
            test_ml_student()
        elif choice == "2":
            test_consulting_student()
        elif choice == "3":
            test_urgent_batch()
        elif choice == "4":
            test_ml_student()
            test_consulting_student()
            test_urgent_batch()
        else:
            print("Invalid choice. Running test 1...")
            test_ml_student()
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you have:")
        print("  1. pip install -r requirements.txt")
        print("  2. Set ANTHROPIC_API_KEY environment variable")
        sys.exit(1)
