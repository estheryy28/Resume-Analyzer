def calculate_score(match_percentage, parsed_data):
    """
    Calculates the overall resume score based on multiple factors.
    Formula:
    Score = (Skill Match * 40%) + (Experience * 20%) + (Education * 15%) + (Projects * 15%) + (Resume Quality * 10%)
    """
    
    # Base component from Skill Match
    skill_score = match_percentage * 0.40
    
    # Heuristic for Experience (max 20 points)
    # If "year" or "month" is in experience text, give some points.
    exp_text = parsed_data.get("experience", "").lower()
    exp_score = 0
    if "year" in exp_text:
        exp_score = 20
    elif "month" in exp_text:
        exp_score = 10
        
    # Heuristic for Education (max 15 points)
    edu_text = parsed_data.get("education", "").lower()
    edu_score = 0
    if any(deg in edu_text for deg in ["b.tech", "bachelor", "master", "phd", "b.s", "m.s"]):
        edu_score = 15
    elif edu_text and edu_text != "unknown":
        edu_score = 10
        
    # Heuristic for Projects (max 15 points)
    # Since standard pyresparser might not specifically isolate "projects" cleanly without custom rules,
    # we'll assume a base of 10 points if they have experience, or just give a standard 10 for now.
    proj_score = 10 
    
    # Heuristic for Resume Quality (max 10 points)
    # If they have skills extracted and an email/phone (standard fields), it's a good quality.
    quality_score = 10 if len(parsed_data.get("skills", [])) > 2 else 5
    
    total_score = int(skill_score + exp_score + edu_score + proj_score + quality_score)
    
    # Cap at 100
    if total_score > 100:
        total_score = 100
        
    return total_score
