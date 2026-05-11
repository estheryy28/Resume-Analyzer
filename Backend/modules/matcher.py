import json
import os

def load_jobs_db():
    jobs_path = os.path.join(os.path.dirname(__file__), '../data/jobs.json')
    with open(jobs_path, 'r') as f:
        return json.load(f)

def match_skills(candidate_skills, target_role):
    """
    Compares candidate skills with job requirements for a given target role.
    Formula: Match % = (Matched Skills / Total Required Skills) * 100
    """
    jobs_db = load_jobs_db()
    
    if target_role not in jobs_db:
        return {
            "matched_skills": [],
            "missing_skills": [],
            "match_percentage": 0,
            "error": "Target role not found in database."
        }
        
    required_skills = jobs_db[target_role]
    
    # Standardize to lowercase for comparison
    candidate_skills_lower = [s.lower() for s in candidate_skills]
    required_skills_lower = [s.lower() for s in required_skills]
    
    matched_skills = []
    missing_skills = []
    
    for req_skill, req_skill_lower in zip(required_skills, required_skills_lower):
        if req_skill_lower in candidate_skills_lower:
            matched_skills.append(req_skill)
        else:
            missing_skills.append(req_skill)
            
    match_percentage = 0
    if required_skills:
        match_percentage = int((len(matched_skills) / len(required_skills)) * 100)
        
    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage
    }
