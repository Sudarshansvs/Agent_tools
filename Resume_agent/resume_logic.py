def deprecated_analyze_and_optimize_resume(resume: str, jd: str):
    # Fake match logic
    score = min(90, 50 + len(set(jd.split()) & set(resume.split())))

    optimized_resume = resume + "\n\n[Optimized for the given Job Description]"

    return optimized_resume, score


import json
import requests

from os import getenv 
from dotenv import load_dotenv
load_dotenv()

OLLAMA_URL = getenv("OLLAMA_URL", "http://localhost:11434/api/v1/chat/completions") 
MODEL_NAME = getenv("OLLAMA_MODEL_NAME", "llama2-13b-chat")

SYSTEM_PROMPT = """
You are a professional resume optimization agent.

Rules:
1. Do NOT invent experience, companies, or years.
2. Only rewrite or enhance existing content.
3. Use job description keywords naturally.
4. Keep the resume ATS-friendly.
5. Output ONLY the optimized resume text.
"""
JD_ANALYZER_PROMPT = """
You are a Job Description Analyzer Agent.

Extract the following from the job description:
1. Required skills
2. Preferred skills
3. Responsibilities
4. ATS keywords

Return STRICT JSON in this format:

{{
  "required_skills": [],
  "preferred_skills": [],
  "responsibilities": [],
  "keywords": []
}}

Job Description:
{jd}
"""

RESUME_REWRITER_PROMPT = """
You are a Resume Rewriter Agent.

Rules:
1. DO NOT invent experience, companies, or tools.
2. Only rewrite existing bullet points.
3. Emphasize skills present in the job description.
4. Keep ATS-friendly formatting.
5. Output ONLY the rewritten resume text.

Job Description Insights:
{jd_analysis}

Original Resume:
{resume}

Optimized Resume:
"""



def analyze_and_optimize_resume(resume: str, jd: str):
    prompt = f"""
        {SYSTEM_PROMPT}

        Job Description:
        {jd}

        Original Resume:
        {resume}

        Optimized Resume:
        """

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()

    optimized_resume = response.json()["response"]

    # Simple keyword-based match score
    jd_words = set(jd.lower().split())
    resume_words = set(optimized_resume.lower().split())
    score = min(95, int(len(jd_words & resume_words) * 2))

    return optimized_resume.strip(), score
def extract_json(text: str) -> dict:
    import re
    """
    Extract first JSON object found in text.
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON object found in LLM output")

    json_str = match.group()
    return json.loads(json_str)

def analyze_jd(jd: str) -> dict:
    payload = {
        "model": MODEL_NAME,
        "prompt": JD_ANALYZER_PROMPT.format(jd=jd),
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()

    raw_output = response.json()["response"]

    # Try strict JSON parse
    try:
        return json.loads(raw_output)
    except json.JSONDecodeError:
        pass

    # Try extracting JSON from text
    try:
        return extract_json(raw_output)
    except Exception as e:
        raise ValueError(
            f"JD Analyzer failed to return valid JSON.\nRaw output:\n{raw_output}"
        )


def rewrite_resume(resume: str, jd_analysis: dict) -> str:
    payload = {
        "model": MODEL_NAME,
        "prompt": RESUME_REWRITER_PROMPT.format(
            resume=resume,
            jd_analysis=json.dumps(jd_analysis, indent=2)
        ),
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()

    return response.json()["response"].strip()

def calculate_match_score(jd_analysis: dict, optimized_resume: str) -> int:
    keywords = set(
        k.lower() for k in jd_analysis.get("keywords", [])
    )
    resume_words = set(optimized_resume.lower().split())

    score = len(keywords & resume_words) * 5
    return min(95, score)

def process_resume(resume: str, jd: str):
    jd_analysis = analyze_jd(jd)
    optimized_resume = rewrite_resume(resume, jd_analysis)
    match_score = calculate_match_score(jd_analysis, optimized_resume)

    return optimized_resume, match_score
