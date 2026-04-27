import sqlite3
import os

DB_NAME = "lessons.db"

def init_db():
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
        
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS lessons (
        lesson_id INTEGER PRIMARY KEY AUTOINCREMENT,
        skill_name TEXT NOT NULL,
        difficulty TEXT NOT NULL,
        duration TEXT NOT NULL,
        content TEXT NOT NULL,
        video_url TEXT
    )
    ''')
    
    # Simple English and escaped HTML tags
    initial_lessons = [
        ("Python Basics", "easy", "5 mins", 
         "Python is a very easy and popular language for beginners.|It is used to make websites and study data.|The code is simple and looks like normal English.|It uses spaces to group code together.|You can write and run code very quickly.|It has many tools to help you build big projects easily.",
         "https://www.youtube.com/embed/kqtD5dpn9C8"), # 12 mins
        
        ("JavaScript Loops", "medium", "8 mins", 
         "Loops help you do the same task many times.|The 'for' loop is used when you know the count.|The 'while' loop runs as long as a condition is true.|You can use special methods like 'map' to check lists.|'break' helps you stop the loop early.|Loops are great for handling lots of information at once.",
         "https://www.youtube.com/embed/s9wW2PpzsmQ"), # 10 mins
        
        ("HTML Structure", "easy", "5 mins", 
         "HTML is used to build the basic parts of a website.|It uses tags like header, main, and footer to group content.|Proper structure makes it easy for browsers to show your page.|The html, head, and body tags are the main parts.|Headings help users read your page more easily.|Good HTML helps people find your website on Google.",
         "https://www.youtube.com/embed/ok-plXXHlWw"), # 6 mins
        
        ("CSS Flexbox", "medium", "10 mins", 
         "Flexbox helps you put items in rows or columns easily.|It makes centering items very simple and fast.|Items can change size to fit the screen perfectly.|It uses a main box and items inside it.|You can align items to the left, right, or center.|It is perfect for making websites look good on mobile phones.",
         "https://www.youtube.com/embed/JJSoEo8JS8E") # 15 mins
    ]
    cursor.executemany("INSERT INTO lessons (skill_name, difficulty, duration, content, video_url) VALUES (?, ?, ?, ?, ?)", initial_lessons)
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized with basic English and fixed tags.")
