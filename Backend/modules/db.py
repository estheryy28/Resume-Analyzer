import os
from pymongo import MongoClient

# MongoDB Connection String (Assuming Local Compass Instance)
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = "resume_analyzer"

client = None
db = None

def get_db():
    global client, db
    if client is None:
        try:
            client = MongoClient(MONGO_URI)
            db = client[DB_NAME]
            print(f"Connected to MongoDB: {DB_NAME}")
        except Exception as e:
            print(f"Failed to connect to MongoDB: {e}")
    return db

def insert_analysis(mode, analysis_data):
    """
    Inserts an analysis record into the database.
    Mode should be either 'recruiter' or 'student'.
    Returns the inserted document ID as a string.
    """
    database = get_db()
    if database is None:
        return None
        
    collection = database['analyses']
    
    # Add mode to the document
    document = analysis_data.copy()
    document['mode'] = mode
    
    result = collection.insert_one(document)
    return str(result.inserted_id)

def get_latest_analysis(mode):
    """
    Fetches the most recent analysis record for the given mode.
    """
    database = get_db()
    if database is None:
        return None
        
    collection = database['analyses']
    
    # Sort by _id descending to get the most recent insert
    latest = collection.find_one({"mode": mode}, sort=[("_id", -1)])
    
    if latest:
        # Convert ObjectId to string for JSON serialization
        latest['_id'] = str(latest['_id'])
        return latest
    return None
