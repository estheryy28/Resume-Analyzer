import os
import json

def load_jobs_db():
    jobs_path = os.path.join(os.path.dirname(__file__), '../data/jobs.json')
    with open(jobs_path, 'r') as f:
        return json.load(f)

def recommend_roles(candidate_skills):
    """
    Maps user skills to job roles.
    Returns the top matching roles based on skill overlap.
    """
    jobs_db = load_jobs_db()
    candidate_skills_lower = set([s.lower() for s in candidate_skills])
    
    role_scores = {}
    
    for role, req_skills in jobs_db.items():
        req_skills_lower = set([s.lower() for s in req_skills])
        # Calculate Jaccard similarity or simple overlap
        overlap = len(candidate_skills_lower.intersection(req_skills_lower))
        if len(req_skills_lower) > 0:
            match_percentage = (overlap / len(req_skills_lower)) * 100
            role_scores[role] = match_percentage
            
    # Sort roles by match percentage descending
    sorted_roles = sorted(role_scores.items(), key=lambda x: x[1], reverse=True)
    
    # Return top 2 roles that have at least some match
    top_roles = [role for role, score in sorted_roles if score > 0][:2]
    
    if not top_roles and jobs_db:
        # Default fallback if no skills matched
        top_roles = list(jobs_db.keys())[:1]
        
    return top_roles

def generate_roadmap(target_role):
    """
    Provides a step-by-step learning path based on the role.
    """
    # In a real system, this could pull from a roadmap database.
    # We use dynamic generic generation based on the job requirements for now.
    jobs_db = load_jobs_db()
    
    if target_role not in jobs_db:
        return ["Understand the basics", "Learn core concepts", "Build projects"]
        
    req_skills = jobs_db[target_role]
    
    roadmap = []
    if len(req_skills) >= 1:
        roadmap.append(f"1. Master the basics of {req_skills[0]}")
    if len(req_skills) >= 3:
        roadmap.append(f"2. Learn standard frameworks like {req_skills[1]} and {req_skills[2]}")
    
    roadmap.append(f"{len(roadmap) + 1}. Build real-world projects combining these technologies")
    roadmap.append(f"{len(roadmap) + 1}. Prepare for interviews and system design")
    
    return roadmap
