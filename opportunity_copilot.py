#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Opportunity Inbox Copilot - AI Hackathon SOFTEC 2026
Parses student emails and ranks opportunities by fit, urgency, and completeness.
"""

import json
import math
import sys
import io
from dataclasses import dataclass, field, asdict
from typing import List, Optional, Tuple, Dict
from datetime import datetime, timedelta
import re

# Fix Unicode/emoji output on Windows console
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

try:
    from anthropic import Anthropic
    HAS_ANTHROPIC = True
except ImportError:
    HAS_ANTHROPIC = False

try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False


# ==================== DATA MODELS ====================

@dataclass
class StudentProfile:
    """Student profile for opportunity matching."""
    degree: str  # e.g., "B.Tech CSE", "MBA", "B.S. Data Science"
    semester: int  # Current semester (1-8)
    cgpa: float  # Cumulative GPA (0-10)
    skills: List[str]  # e.g., ["Python", "Machine Learning", "Web Dev"]
    interests: List[str]  # e.g., ["AI/ML", "Startups", "Finance"]


@dataclass
class Opportunity:
    """Structured opportunity extracted from email."""
    type: str  # "Internship", "Fellowship", "Competition", "Job", etc.
    title: str  # e.g., "Summer Internship - ML Engineer"
    company: Optional[str]  # e.g., "Google", "Startup XYZ"
    deadline: Optional[str]  # e.g., "2026-05-15" or "Rolling"
    eligibility_requirements: str  # Parsed eligibility criteria
    required_documents: List[str]  # e.g., ["Resume", "Cover Letter", "Transcript"]
    contact: str  # Email, link, or person name
    raw_evidence: str  # Original email snippet (max 200 chars)
    score: float = 0.0  # Ranking score (0-100)
    fit_score: float = 0.0  # CGPA/skills match (0-100)
    urgency_score: float = 0.0  # Deadline proximity (0-100)
    completeness_score: float = 0.0  # Info quality (0-100)
    explanation: str = ""  # Why this matters to student
    action_checklist: List[str] = field(default_factory=list)  # Next steps


# ==================== LLM EXTRACTION FUNCTION ====================

def extract_opportunities(
    email_batch: List[str],
    student_profile: StudentProfile,
    model_provider: str = "anthropic"
) -> List[Opportunity]:
    """
    Extract opportunities from raw email batch using Claude/GPT.
    
    Args:
        email_batch: List of raw email strings
        student_profile: StudentProfile object for context
        model_provider: "anthropic" or "openai"
    
    Returns:
        List of extracted Opportunity objects (filtered for quality)
    """
    if model_provider == "anthropic" and not HAS_ANTHROPIC:
        raise ImportError("Install anthropic package: pip install anthropic")
    if model_provider == "openai" and not HAS_OPENAI:
        raise ImportError("Install openai package: pip install openai")

    # Build extraction prompt
    extraction_prompt = f"""
You are an expert at identifying and extracting structured opportunity information from student emails.

STUDENT PROFILE CONTEXT:
- Degree: {student_profile.degree}
- Semester: {student_profile.semester}
- CGPA: {student_profile.cgpa}
- Skills: {', '.join(student_profile.skills)}
- Interests: {', '.join(student_profile.interests)}

TASK:
1. Filter out genuine SPAM/ADS emails (newsletters if not directly actionable, bulk marketing)
2. For each GENUINE opportunity email, extract structured data
3. Return JSON array with only real opportunities

IMPORTANT RULES:
- Only include emails that represent actual opportunities the student can apply for
- Each opportunity should have clear next-step action
- Mark deadline as "Rolling" if not specified
- If eligibility is unclear, indicate it in the extraction

EMAIL BATCH ({len(email_batch)} emails):
"""
    for i, email in enumerate(email_batch, 1):
        extraction_prompt += f"\n\n--- EMAIL {i} ---\n{email}"

    extraction_prompt += """

REQUIRED JSON OUTPUT FORMAT (array of opportunities):
[
  {{
    "type": "Internship/Fellowship/Job/Competition/Workshop",
    "title": "Position title",
    "company": "Company name or 'Not specified'",
    "deadline": "YYYY-MM-DD or 'Rolling' or 'Not specified'",
    "eligibility": "Parsed eligibility requirements",
    "required_documents": ["Resume", "Cover Letter"],
    "contact": "Email, link, or contact person",
    "raw_evidence": "5-10 word snippet from email proving it's real"
  }}
]

Return ONLY valid JSON array. No explanations. If no opportunities found, return empty array [].
"""

    # Call appropriate LLM
    if model_provider == "anthropic":
        client = Anthropic()
        message = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=2000,
            messages=[
                {"role": "user", "content": extraction_prompt}
            ]
        )
        response_text = message.content[0].text
    else:  # OpenAI
        client = OpenAI()
        message = client.chat.completions.create(
            model="gpt-4-turbo",
            max_tokens=2000,
            messages=[
                {"role": "user", "content": extraction_prompt}
            ]
        )
        response_text = message.choices[0].message.content

    # Parse response
    try:
        extracted_data = json.loads(response_text)
    except json.JSONDecodeError:
        print(f"⚠️  JSON parsing failed. Raw response:\n{response_text[:200]}")
        return []

    # Convert to Opportunity objects
    opportunities = []
    for item in extracted_data:
        opp = Opportunity(
            type=item.get("type", "Unknown"),
            title=item.get("title", "Untitled"),
            company=item.get("company", "Not specified"),
            deadline=item.get("deadline", "Not specified"),
            eligibility_requirements=item.get("eligibility", "Not clearly specified"),
            required_documents=item.get("required_documents", []),
            contact=item.get("contact", "Not provided"),
            raw_evidence=item.get("raw_evidence", "")
        )
        opportunities.append(opp)

    return opportunities


# ==================== DETERMINISTIC SCORING ENGINE ====================

def calculate_fit_score(opportunity: Opportunity, student_profile: StudentProfile) -> float:
    """
    Calculate fit score based on CGPA and skills match.
    Score: 0-100
    """
    fit_score = 50.0  # Base score

    # Parse eligibility to check CGPA requirement
    cgpa_match = 0
    if "cgpa" in opportunity.eligibility_requirements.lower():
        # Extract minimum CGPA if possible
        cgpa_pattern = r"(?:minimum\s+)?cgpa\s*(?:of\s+)?(\d+\.?\d*)"
        match = re.search(cgpa_pattern, opportunity.eligibility_requirements.lower())
        if match:
            min_cgpa = float(match.group(1))
            if student_profile.cgpa >= min_cgpa:
                cgpa_match = 30  # Full points if meets requirement
            else:
                cgpa_match = max(0, (student_profile.cgpa / min_cgpa) * 30)
        else:
            cgpa_match = 15  # Partial if CGPA mentioned but value unclear
    else:
        cgpa_match = 25  # No CGPA requirement mentioned

    # Skills match
    skills_lower = [s.lower() for s in student_profile.skills]
    eligibility_lower = opportunity.eligibility_requirements.lower()
    skills_matched = sum(1 for skill in skills_lower if skill in eligibility_lower)
    skills_score = min(25, skills_matched * 8)

    fit_score = cgpa_match + skills_score
    return min(100, fit_score)


def calculate_urgency_score(opportunity: Opportunity) -> float:
    """
    Calculate urgency score based on deadline proximity.
    Score: 0-100 (closer deadline = higher score)
    """
    if opportunity.deadline in ["Rolling", "Not specified"]:
        return 50.0  # Neutral score for rolling/unspecified

    try:
        deadline = datetime.strptime(opportunity.deadline, "%Y-%m-%d")
    except (ValueError, TypeError):
        return 40.0  # Return neutral if parsing fails

    today = datetime.now()
    days_until = (deadline - today).days

    if days_until < 0:
        return 0.0  # Expired
    elif days_until == 0:
        return 100.0  # Today is deadline
    elif days_until <= 7:
        return 85.0 + (7 - days_until) * 2  # Very urgent
    elif days_until <= 14:
        return 70.0 + (14 - days_until) * 1  # Urgent
    elif days_until <= 30:
        return 60.0 + (30 - days_until) * 0.5  # Moderately urgent
    else:
        return max(30.0, 60.0 - (days_until - 30) * 0.1)  # Lower for distant deadlines


def calculate_completeness_score(opportunity: Opportunity) -> float:
    """
    Calculate completeness score based on information quality.
    Score: 0-100 (more complete = higher score)
    """
    completeness = 0.0

    # Check each required field
    if opportunity.title and len(opportunity.title) > 3:
        completeness += 15
    if opportunity.company and opportunity.company != "Not specified":
        completeness += 15
    if opportunity.deadline and opportunity.deadline not in ["Not specified"]:
        completeness += 15
    if opportunity.eligibility_requirements and len(opportunity.eligibility_requirements) > 10:
        completeness += 15
    if opportunity.required_documents and len(opportunity.required_documents) > 0:
        completeness += 15
    if opportunity.contact and len(opportunity.contact) > 5:
        completeness += 15
    if opportunity.raw_evidence:
        completeness += 10

    return min(100, completeness)


def rank_opportunities(
    opportunities: List[Opportunity],
    student_profile: StudentProfile
) -> List[Opportunity]:
    """
    Score and rank opportunities using transparent mathematical scoring.
    
    Scoring breakdown:
    - Fit (40%): CGPA + skills match
    - Urgency (35%): Deadline proximity
    - Completeness (25%): Information quality
    
    Args:
        opportunities: List of Opportunity objects
        student_profile: StudentProfile for evaluation
    
    Returns:
        Sorted list of Opportunity objects with scores
    """
    for opp in opportunities:
        # Calculate component scores
        fit = calculate_fit_score(opp, student_profile)
        urgency = calculate_urgency_score(opp)
        completeness = calculate_completeness_score(opp)

        # Weighted score
        total_score = (fit * 0.40) + (urgency * 0.35) + (completeness * 0.25)

        # Store component scores
        opp.fit_score = fit
        opp.urgency_score = urgency
        opp.completeness_score = completeness
        opp.score = total_score

    # Sort by score descending
    ranked = sorted(opportunities, key=lambda x: x.score, reverse=True)
    return ranked


# ==================== OUTPUT GENERATOR ====================

def generate_explanation(opp: Opportunity, student_profile: StudentProfile) -> str:
    """Generate 'Why this matters' explanation."""
    reasons = []

    if opp.fit_score >= 70:
        reasons.append(f"Your {student_profile.degree} profile is a great fit")
    elif opp.fit_score >= 50:
        reasons.append(f"Your skills align with this opportunity")

    if opp.urgency_score >= 80:
        reasons.append(f"⏰ Deadline approaching - act soon")
    elif opp.urgency_score >= 60:
        reasons.append(f"This has moderate urgency")

    if opp.company and opp.company != "Not specified":
        reasons.append(f"From {opp.company}")

    if not reasons:
        reasons.append(f"An interesting {opp.type.lower()} opportunity")

    return " • ".join(reasons)


def generate_action_checklist(opp: Opportunity) -> List[str]:
    """Generate practical next steps checklist."""
    checklist = []

    # Generic first steps
    checklist.append(f"📧 Reach out to: {opp.contact[:50]}")

    # Document preparation
    if opp.required_documents:
        docs_text = ", ".join(opp.required_documents[:3])
        checklist.append(f"📄 Prepare: {docs_text}")
    else:
        checklist.append("📄 Prepare resume and cover letter")

    # Deadline reminder
    if opp.deadline and opp.deadline != "Not specified":
        checklist.append(f"⏰ Submit by: {opp.deadline}")

    # Research step
    if opp.company:
        checklist.append(f"🔍 Research {opp.company} culture & values")


    # Customization
    checklist.append("✍️ Customize application for this role")

    return checklist


def format_output(ranked_opportunities: List[Opportunity], student_profile: StudentProfile) -> str:
    """
    Format final output with scores, explanations, and checklists.
    """
    output = []
    output.append("=" * 70)
    output.append("🎯 OPPORTUNITY INBOX COPILOT - RANKINGS")
    output.append("=" * 70)
    output.append("")

    if not ranked_opportunities:
        output.append("❌ No valid opportunities found in this batch.")
        return "\n".join(output)

    for rank, opp in enumerate(ranked_opportunities, 1):
        opp.explanation = generate_explanation(opp, student_profile)
        opp.action_checklist = generate_action_checklist(opp)

        output.append(f"RANK #{rank}: {opp.title}")
        output.append(f"  Company: {opp.company} | Type: {opp.type}")
        output.append(f"  Score: {opp.score:.1f}/100")
        output.append(f"    └─ Fit: {opp.fit_score:.0f} | Urgency: {opp.urgency_score:.0f} | Completeness: {opp.completeness_score:.0f}")
        output.append(f"  Deadline: {opp.deadline}")
        output.append(f"  ✨ Why this matters: {opp.explanation}")
        output.append(f"  📋 Action Checklist:")
        for item in opp.action_checklist:
            output.append(f"      ☐ {item}")
        output.append("")

    output.append("=" * 70)
    return "\n".join(output)


# ==================== MAIN EXECUTION ====================

if __name__ == "__main__":
    # Example student profile
    student = StudentProfile(
        degree="B.Tech Computer Science & Engineering",
        semester=6,
        cgpa=8.5,
        skills=["Python", "Machine Learning", "Web Development", "SQL"],
        interests=["AI/ML", "Startups", "Web3", "Data Science"]
    )

    # Example email batch (messy, mixed with spam)
    email_batch = [
        """
Subject: Win FREE Money in 24 Hours!!!
Click here now for EXCLUSIVE offers on cryptocurrencies. Limited time deal.
This is definitely a legitimate investment opportunity. No risk!
        """,

        """
Hi there,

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
        """,

        """
LIMITED SLOTS: Get rich quick with AI! 🤑🤑🤑
Our new course teaches you to make $10K/month with ChatGPT.
Only 5 seats left! Button to join: [SPAM LINK]
        """,

        """
Art Gallery Exhibition - Summer 2026 Internship

We're OpenArt Studios, a creative tech company blending AI and digital art.
Looking for interns interested in creative technology.

Requirements:
- Any engineering background
- Passion for art, design, or creative tech
- Minimum CGPA 7.0

2-month internship, Mumbai-based (hybrid option available)
Stipend: ₹30,000/month

Deadline: April 30, 2026
Send CV to: careers@openart-studios.in

More at: openart-studios.in/internships
        """,

        """
URGENT: Data Science Fellowship 2026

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
Questions: fellows@datamind-labs.com
        """,
    ]

    print("🔄 Processing email batch with Opportunity Inbox Copilot...\n")

    # Check for API key
    import os
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("❌ ERROR: ANTHROPIC_API_KEY not set!")
        print("\n📋 To use with real emails, set your API key:")
        print("   Windows: $env:ANTHROPIC_API_KEY='sk-ant-xxxxx'")
        print("   Linux/Mac: export ANTHROPIC_API_KEY='sk-ant-xxxxx'")
        print("\n🚀 QUICK START (No API key needed):")
        print("   python demo_launcher.py")
        print("\n🌐 WEB APP (No API key needed for demo):")
        print("   streamlit run streamlit_app.py")
        print("\n💡 Get API key: https://console.anthropic.com/")
        sys.exit(1)

    # Extract opportunities (change to "openai" if you prefer GPT)
    print("Step 1: Extracting opportunities from emails using Claude...")
    opportunities = extract_opportunities(email_batch, student, model_provider="anthropic")
    print(f"✅ Found {len(opportunities)} genuine opportunities\n")

    # Rank opportunities
    print("Step 2: Ranking opportunities with transparent scoring...")
    ranked_ops = rank_opportunities(opportunities, student)
    print(f"✅ Scoring complete\n")

    # Generate output
    print("Step 3: Generating output with explanations and checklists...\n")
    final_output = format_output(ranked_ops, student)
    print(final_output)

    # Optional: Export to JSON
    with open("ranked_opportunities.json", "w") as f:
        json.dump(
            [asdict(opp) for opp in ranked_ops],
            f,
            indent=2,
            default=str
        )
    print(f"\n📁 Detailed results exported to: ranked_opportunities.json")
