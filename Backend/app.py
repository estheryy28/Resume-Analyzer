from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from werkzeug.utils import secure_filename

# Import our custom modules
from modules.parser import parse_resume
from modules.matcher import match_skills
from modules.scorer import calculate_score
from modules.gap_analysis import analyze_gaps
from modules.recommender import recommend_roles, generate_roadmap
from modules.db import insert_analysis, get_latest_analysis, get_db

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Initialize DB connection on startup
with app.app_context():
    get_db()

@app.route('/select-role', methods=['POST'])
def select_role():
    data = request.json
    role = data.get('role')
    return jsonify({"message": f"Role {role} selected successfully", "status": "success"})


@app.route('/recruiter/upload', methods=['POST'])
def recruiter_upload():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
        
    file = request.files['file']
    target_role = request.form.get('target_role', 'Data Scientist') # Default for testing
    
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # 1. Parse Resume
        parsed_data = parse_resume(filepath)
        candidate_skills = parsed_data.get("skills", [])
        
        # 2. Match Skills
        match_data = match_skills(candidate_skills, target_role)
        
        # 3. Calculate Score
        score = calculate_score(match_data["match_percentage"], parsed_data)
        
        # 4. Save analysis to MongoDB
        analysis = {
            "score": score,
            "match_roles": [target_role],
            "skill_gap": match_data["missing_skills"],
            "summary": f"Candidate matches {match_data['match_percentage']}% of required skills.",
            "parsed_data": parsed_data,
            "filename": filename
        }
        
        insert_id = insert_analysis('recruiter', analysis)
        if insert_id:
            return jsonify({"message": "File successfully uploaded and analyzed", "status": "success", "id": insert_id})
        else:
            return jsonify({"error": "Failed to save analysis to database"}), 500

@app.route('/recruiter/analysis', methods=['GET'])
def recruiter_analysis():
    latest = get_latest_analysis('recruiter')
    if not latest:
        return jsonify({"error": "No analysis found. Please upload a resume first."}), 404
    return jsonify(latest)


@app.route('/student/upload', methods=['POST'])
def student_upload():
    if 'file' not in request.files:
        return jsonify({"error": "No file part"}), 400
        
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400
        
    if file:
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # 1. Parse Resume
        parsed_data = parse_resume(filepath)
        candidate_skills = parsed_data.get("skills", [])
        
        # 2. Career Recommendation
        top_roles = recommend_roles(candidate_skills)
        primary_target = top_roles[0] if top_roles else "Data Scientist"
        
        # 3. Match Skills against recommended role
        match_data = match_skills(candidate_skills, primary_target)
        score = calculate_score(match_data["match_percentage"], parsed_data)
        
        # 4. Gap Analysis & Roadmap
        improvements = analyze_gaps(match_data["missing_skills"], candidate_skills)
        roadmap = generate_roadmap(primary_target)
        
        # 5. Save analysis to MongoDB
        analysis = {
            "score": score,
            "improvements": improvements,
            "career_paths": top_roles,
            "roadmap": roadmap,
            "parsed_data": parsed_data,
            "filename": filename
        }
        
        insert_id = insert_analysis('student', analysis)
        if insert_id:
            return jsonify({"message": "File successfully uploaded and analyzed", "status": "success", "id": insert_id})
        else:
            return jsonify({"error": "Failed to save analysis to database"}), 500

@app.route('/student/analysis', methods=['GET'])
def student_analysis():
    latest = get_latest_analysis('student')
    if not latest:
        return jsonify({"error": "No analysis found. Please upload a resume first."}), 404
    return jsonify(latest)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
