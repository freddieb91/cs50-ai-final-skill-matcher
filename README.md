# AI Resume Skill Matcher

## Description

AI Resume Skill Matcher is a command-line Python application that analyzes a job description and compares it against a predefined list of skills.

The purpose of the project is to help a user quickly see how well a job posting matches a candidate’s current skill set.

The program works by:

- Loading a list of skills from a JSON file
- Asking the user to paste a job description
- Cleaning and normalizing the text
- Searching for matching skills
- Identifying missing skills
- Calculating a match score
- Generating a recommendation based on the score

This project uses simple natural language processing concepts such as text normalization and keyword matching.

---

## File Structure

project.py  
Main application logic.

test_project.py  
Contains automated tests using pytest.

skills.json  
Stores the predefined list of skills.

README.md  
Documentation explaining the project.

---

## How the Program Works

When the program starts, it loads a predefined list of skills from `skills.json`.

The user is then asked to paste a job description into the terminal. When the user finishes pasting, they type `END` on a new line.

The program then cleans the text by converting it to lowercase and removing punctuation. After that, it compares the cleaned text against the stored list of skills.

The output includes:

1. Match score
2. Matched skills
3. Missing skills
4. Recommendation

### Example Skills Structure

```json
{
  "skills": [
    "python",
    "automation",
    "api",
    "testing",
    "troubleshooting",
    "javascript",
    "html",
    "css",
    "git",
    "github",
    "sql",
    "data analysis",
    "machine learning",
    "communication",
    "problem solving"
  ]
}
```

---

## Design Choices

A JSON file was used to store skills because it is lightweight, easy to edit, and easy to load into Python.

The project uses a simple keyword-matching approach instead of a machine learning model. This design was chosen to keep the project understandable, fast, and appropriate for a command-line CS50 final project.

The job description is cleaned before analysis so that differences in capitalization and punctuation do not affect matching.

---

## Future Improvements

Possible future improvements include:

- Adding weighted skills
- Supporting synonyms for skill matching
- Comparing against a real resume file
- Exporting match results to a file
- Building a graphical user interface