"""
AI Resume Skill Matcher
CS50 AI Final Project

This program analyzes a job description and compares it
against a predefined list of skills to determine how well
the description matches the candidate's skills.
"""

import json
import string
import sys


def main():
    # Load skill list
    skills = load_skills()

    # Get job description from user
    job_text = get_job_description()

    # Normalize and clean the text
    cleaned_text = clean_text(job_text)

    # Find matching skills
    matches = extract_matches(cleaned_text, skills)

    # Determine missing skills
    missing = get_missing_skills(matches, skills)

    # Calculate match score
    score = calculate_match_score(matches, skills)

    # Generate recommendation text
    recommendation = generate_recommendation(score)

    # Display final analysis
    display_results(matches, missing, score, recommendation)

    sys.exit()


def load_skills(filename="skills.json"):
    """Load skills from JSON file."""
    try:
        with open(filename, "r") as file:
            data = json.load(file)
            return data["skills"]
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []
    except KeyError:
        return []


def get_job_description():
    """Prompt user to paste a job description."""
    print("Paste job description below.")
    print("Type END on a new line when finished:")

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    return " ".join(lines)


def clean_text(text):
    """Lowercase text and remove punctuation."""
    text = text.lower()

    for char in string.punctuation:
        text = text.replace(char, "")

    return " ".join(text.split())


def extract_matches(job_text, skills):
    """Return list of matched skills."""
    matches = []

    for skill in skills:
        if skill.lower() in job_text:
            matches.append(skill)

    return matches


def get_missing_skills(matches, skills):
    """Return skills not found in job description."""
    return [skill for skill in skills if skill not in matches]


def calculate_match_score(matches, skills):
    """Calculate percentage match score."""
    if not skills:
        return 0

    return round((len(matches) / len(skills)) * 100, 2)


def generate_recommendation(score):
    """Generate recommendation based on score."""
    if score >= 80:
        return "Strong match. Consider applying."
    elif score >= 50:
        return "Moderate match. You may still be qualified."
    else:
        return "Low match. Consider strengthening missing skills."


def display_results(matches, missing, score, recommendation):
    """Print final analysis."""
    print("\nAI Resume Skill Matcher")
    print(f"Match Score: {score}%")

    print("\nMatched Skills:")
    if matches:
        for skill in matches:
            print(f"- {skill}")
    else:
        print("None")

    print("\nMissing Skills:")
    if missing:
        for skill in missing:
            print(f"- {skill}")
    else:
        print("None")

    print("\nRecommendation:")
    print(recommendation)


if __name__ == "__main__":
    main()