from flask import Flask, render_template, request, redirect, url_for
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-key')

# In-memory database
memos = {}
memo_id_counter = 0

# Seed data
seed_memos = [
    {"id": 1, "title": "Morning thoughts", "date": "2023-01-15", "location": "Home", "notes": "Woke up early, felt inspired.", "likes": 3, "words": 120, "emotion": "positive"},
    {"id": 2, "title": "Grocery list", "date": "2023-02-20", "location": "Car", "notes": "Need milk, eggs, bread.", "likes": 1, "words": 50, "emotion": "neutral"},
    {"id": 3, "title": "Rant about traffic", "date": "2023-03-10", "location": "Commute", "notes": "So much traffic today! I'm furious.", "likes": 5, "words": 200, "emotion": "negative"},
]
for m in seed_memos:
    global memo_id_counter
    memo_id_counter += 1
    memos[memo_id_counter] = m

@app.route('/')
def index():
    return render_template('index.html', memos=memos.values())

@app.route('/memo/<int:memo_id>')
def memo_detail(memo_id):
    memo = memos.get(memo_id)
    if not memo:
        return "Not found", 404
    return render_template('memo.html', memo=memo)

@app.route('/add', methods=['POST'])
def add_memo():
    global memo_id_counter
    memo_id_counter += 1
    title = request.form.get('title', 'Untitled')
    date = request.form.get('date', datetime.now().strftime('%Y-%m-%d'))
    location = request.form.get('location', 'Unknown')
    notes = request.form.get('notes', '')
    new_memo = {
        "id": memo_id_counter,
        "title": title,
        "date": date,
        "location": location,
        "notes": notes,
        "likes": 0,
        "words": len(notes.split()),
        "emotion": "neutral"
    }
    memos[memo_id_counter] = new_memo
    return redirect(url_for('index'))

@app.route('/like/<int:memo_id>', methods=['POST'])
def like_memo(memo_id):
    memo = memos.get(memo_id)
    if memo:
        memo['likes'] += 1
    return redirect(request.referrer or url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
# hmm
# idk
