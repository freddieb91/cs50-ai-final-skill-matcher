from project import clean_text, calculate_match_score, generate_recommendation, load_skills


def test_clean_text():
    assert clean_text("Python, API, Git!") == "python api git"
    assert clean_text("  Hello   World  ") == "hello world"


def test_calculate_match_score():
    assert calculate_match_score(["python", "git"], ["python", "git", "sql", "api"]) == 50.0
    assert calculate_match_score([], ["python", "git"]) == 0
    assert calculate_match_score([], []) == 0


def test_generate_recommendation():
    assert generate_recommendation(85) == "Strong match. Consider applying."
    assert generate_recommendation(60) == "Moderate match. You may still be qualified."
    assert generate_recommendation(25) == "Low match. Consider strengthening missing skills."


def test_load_skills_file_not_found():
    assert load_skills("missing_skills.json") == []