
from flask import Flask, render_template, redirect, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'secret123'

@app.route('/')
def home():
    return redirect('/dashboard')

@app.route('/dashboard')
def dashboard():
    try:
        conn = sqlite3.connect('earntowatch.db')
        c = conn.cursor()
        c.execute("SELECT username, watch_earnings, referral_earnings FROM users WHERE id = 1")
        user = c.fetchone()
        conn.close()
        return render_template('user_dashboard.html', username=user[0], watch_earnings=user[1], referral_earnings=user[2])
    except Exception as e:
        return f"Error loading dashboard: {e}"

@app.route('/admin')
def admin():
    try:
        conn = sqlite3.connect('earntowatch.db')
        c = conn.cursor()
        c.execute("SELECT COUNT(*) FROM users")
        total_users = c.fetchone()[0]
        c.execute("SELECT SUM(watch_earnings), SUM(referral_earnings) FROM users")
        earnings = c.fetchone()
        conn.close()
        return render_template('admin_dashboard.html', total_users=total_users, watch_earnings=earnings[0], referral_earnings=earnings[1])
    except Exception as e:
        return f"Error loading admin dashboard: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
