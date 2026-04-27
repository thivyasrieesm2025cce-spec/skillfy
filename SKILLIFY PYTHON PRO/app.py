from flask import Flask, render_template, request, jsonify, session, redirect, url_for
import sqlite3
import random

app = Flask(__name__)
app.secret_key = "skillify_secret_key_98765"
DB_NAME = "lessons.db"

# Highly relevant video mapping (All under 40 mins)
TOPIC_VIDEO_MAP = {
    # Technology & Programming
    "python": "https://www.youtube.com/embed/kqtD5dpn9C8",
    "javascript": "https://www.youtube.com/embed/W6NZ1pN59S8",
    "html": "https://www.youtube.com/embed/ok-plXXHlWw",
    "css": "https://www.youtube.com/embed/JJSoEo8JS8E",
    "react": "https://www.youtube.com/embed/Ke90Tje7VS0",
    "java": "https://www.youtube.com/embed/eIrMbAQSU34",
    "c++": "https://www.youtube.com/embed/vLnPwxZdW4Y",
    "sql": "https://www.youtube.com/embed/HXV3zeQKqGY",
    "ai": "https://www.youtube.com/embed/ad79nYk2kEg",
    "machine learning": "https://www.youtube.com/embed/GwIo3gDZCVQ",
    "data science": "https://www.youtube.com/embed/X3paOmcrTjQ",
    "cybersecurity": "https://www.youtube.com/embed/inWWhr5tnEA",
    "blockchain": "https://www.youtube.com/embed/yubzJw0uiE4",
    
    # Science & Nature
    "space": "https://www.youtube.com/embed/libKVRa01L8",
    "astronomy": "https://www.youtube.com/embed/libKVRa01L8",
    "physics": "https://www.youtube.com/embed/hE6L5YhN9ic",
    "biology": "https://www.youtube.com/embed/HInlDInP7qA",
    "chemistry": "https://www.youtube.com/embed/0_C6pXhU49U",
    "environment": "https://www.youtube.com/embed/gS_XvXmC-Y0",
    "animals": "https://www.youtube.com/embed/OEV8gMkCHXQ",
    
    # Arts & Music
    "guitar": "https://www.youtube.com/embed/PP6PNoX_1mY",
    "piano": "https://www.youtube.com/embed/p_G20y6vRhk",
    "singing": "https://www.youtube.com/embed/6iI0O1A2lJg",
    "drawing": "https://www.youtube.com/embed/Y0T8f0TzF0o",
    "painting": "https://www.youtube.com/embed/rK5n58p8fH0",
    "photography": "https://www.youtube.com/embed/772vS0L0pA0",
    
    # Lifestyle & Skills
    "cooking": "https://www.youtube.com/embed/uS_v7p90t4w",
    "fitness": "https://www.youtube.com/embed/ml6cT4AZdqI",
    "yoga": "https://www.youtube.com/embed/v7AYKMP6rOE",
    "gardening": "https://www.youtube.com/embed/B0DrWAUsNSc",
    "chess": "https://www.youtube.com/embed/NAIQyoPcjNM",
    "meditation": "https://www.youtube.com/embed/inpok4MKVLM",
    
    # Academic & Business
    "history": "https://www.youtube.com/embed/YOCdaQuo8hM",
    "math": "https://www.youtube.com/embed/pA6-YfF-2oM",
    "finance": "https://www.youtube.com/embed/Dugn5128raU",
    "marketing": "https://www.youtube.com/embed/m_69PZAn3O8",
    "business": "https://www.youtube.com/embed/QY_o5S0j9z8",
    "languages": "https://www.youtube.com/embed/o_XVt5rdpFY"
}

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def search_database(topic, difficulty):
    conn = get_db_connection()
    query = "SELECT * FROM lessons WHERE LOWER(skill_name) LIKE LOWER(?) AND difficulty = ?"
    lesson = conn.execute(query, (f'%{topic}%', difficulty)).fetchone()
    conn.close()
    return lesson

def generate_ai_lesson(topic, difficulty):
    """
    Generates basic English content and a highly related video under 40 mins.
    """
    points = [
        f"Learning about {topic.title()} is a great way to grow your brain and skills.",
        f"This subject is used all over the world to make things easier and better.",
        f"You can start with these basic ideas and then learn even more hard things.",
        f"This short lesson tells you the most important facts about {topic}.",
        f"If you practice what you learned here, you will be very good at it soon.",
        f"We hope this helps you understand {topic} in a very simple and clear way."
    ]
    
    # Default fallback: A general "How to Learn" educational video (10 mins)
    video_url = "https://www.youtube.com/embed/WNeLuBn47Jo" 
    topic_lower = topic.lower()
    
    # Find the most related video
    best_match = None
    for keyword, url in TOPIC_VIDEO_MAP.items():
        if keyword in topic_lower:
            best_match = url
            break
            
    if best_match:
        video_url = best_match
            
    return {
        "skill_name": topic.title(),
        "difficulty": difficulty.capitalize(),
        "duration": "5-10 mins",
        "content": "|".join(points),
        "video_url": video_url
    }

@app.route('/')
def index():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('index.html', user=session['user'])

@app.route('/login')
def login():
    if 'user' in session:
        return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/auth', methods=['POST'])
def auth():
    data = request.json
    # Simple mock authentication for this demonstration
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')
    
    if username and email and password:
        session['user'] = username
        return jsonify({"success": True})
    return jsonify({"success": False, "error": "All fields are required."}), 400

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/get_lesson', methods=['POST'])
def get_lesson():
    data = request.json
    topic = data.get('topic', '').strip()
    difficulty = data.get('difficulty', 'easy')
    
    if not topic:
        return jsonify({"error": "Please provide a topic."}), 400
    
    lesson_row = search_database(topic, difficulty)
    
    if lesson_row:
        lesson = {
            "skill_name": lesson_row['skill_name'],
            "difficulty": lesson_row['difficulty'].capitalize(),
            "duration": lesson_row['duration'],
            "content": lesson_row['content'],
            "video_url": lesson_row['video_url']
        }
    else:
        lesson = generate_ai_lesson(topic, difficulty)
    
    return jsonify(lesson)

if __name__ == '__main__':
    from database import init_db
    init_db()
    app.run(debug=True, port=5000)
