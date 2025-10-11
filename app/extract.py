
import re
from typing import Dict, List
from .skills import SKILL_LIST

_years_regex = re.compile(r"(\d+)\s*\+?\s*(?:years|yrs)\b", re.I)

def extract_years_experience(text: str) -> int:
    years = [int(m.group(1)) for m in _years_regex.finditer(text or "")]
    return max(years) if years else 0

def extract_skills(text: str) -> List[str]:
    t = (text or "").lower()
    found = set()
    for skill in SKILL_LIST:
        if skill in t:
            found.add(skill)
    return sorted(found)

def summarize_resume(text: str) -> Dict:
    return {
        "years_experience": extract_years_experience(text),
        "skills": extract_skills(text),
        "length_chars": len(text or ""),
    }
