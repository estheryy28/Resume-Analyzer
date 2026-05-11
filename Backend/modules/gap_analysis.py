import os
import json

def load_obsolete_db():
    obs_path = os.path.join(os.path.dirname(__file__), '../data/obsolete_skills.json')
    if os.path.exists(obs_path):
        with open(obs_path, 'r') as f:
            return json.load(f).get("obsolete_skills", {})
    return {}

def analyze_gaps(missing_skills, candidate_skills):
    """
    Provides suggestions for missing skills and detects outdated skills.
    """
    improvements = []
    
    # 1. Missing Skills Suggestions
    if missing_skills:
        improvements.append(f"Learn missing skills required for your target roles: {', '.join(missing_skills[:3])}")
        
    # 2. Skill Obsolescence Detection
    obsolete_db = load_obsolete_db()
    candidate_skills_lower = [s.lower() for s in candidate_skills]
    
    for obs_skill, replacement in obsolete_db.items():
        if obs_skill.lower() in candidate_skills_lower:
            improvements.append(f"Your skill '{obs_skill}' is somewhat outdated. Consider learning '{replacement}' instead.")
            
    # Generic advice if everything is perfect
    if not improvements:
        improvements.append("Keep building complex projects to demonstrate your current skills.")
        
    return improvements
