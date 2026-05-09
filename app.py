from flask import Flask, render_template, request
import requests
import json
import re
import smtplib
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

app = Flask(__name__)

def send_post_request(prompt):
    api_key = os.environ.get("GEMINI_API_KEY", "YOUR_GEMINI_API_KEY")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={api_key}"
    payload = {"contents":[{"parts":[{"text":prompt}]}]}
    # print(payload)
    try:
        headers = {'Content-Type': 'application/json'}
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        if response.status_code == 200:
            return response.text
        else:
            return False
    except Exception as e:
        return False

def extract_required_text(json_data):
    try:
        data = json.loads(json_data)
        candidates = data.get('candidates', [])
        if candidates:
            parts = candidates[0].get('content', {}).get('parts', [])
            for part in parts:
                text = part.get('text')
                if text:
                    return text
        return False
    except Exception as e:
        return False

def remove_markdown_code_fences(jsn):
    pattern = r'^```json\s*|```$'
    return re.sub(pattern, '', jsn, flags=re.MULTILINE)

def send_email(receiver_email, subject, body):
    sender_email = os.environ.get("SENDER_EMAIL", "your-email@gmail.com")
    sender_password = os.environ.get("SENDER_PASSWORD", "your-app-password")
    try:
        # Setup the MIME
        message = MIMEMultipart()
        message['From'] = sender_email
        message['To'] = receiver_email
        message['Subject'] = subject

        # Add body to email
        message.attach(MIMEText(body, 'plain'))

        # Create SMTP session for sending the mail
        session = smtplib.SMTP('smtp.gmail.com', 587) # use gmail with port
        session.starttls() # enable security
        session.login(sender_email, sender_password) # login with mail_id and password
        text = message.as_string()
        session.sendmail(sender_email, receiver_email, text)
        session.quit()
        return "Email sent successfully! <a href='/'>Home</a>"
    except Exception as e:
        return f"Error: {str(e)}"
       
@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    if request.method == 'POST':
        mail_topic = request.form['mail_topic']
        prompt = "You are a mail generator, On the basis of following topic generate a mail template. Output format must be JSON, please use subject and body keys in the json schema. Topic : "
        prompt += mail_topic; 
        res = send_post_request(prompt)
        if(res ==False):
            return "error"
        else:
            jsn = extract_required_text(res); 
            jsn = remove_markdown_code_fences(jsn)
            arr = json.loads(jsn)
            return json.dumps(arr)

@app.route('/send', methods=['POST'])
def send():
    if request.method == 'POST':
        to_mails = request.form['to_mails']
        subject = request.form['subject']
        body = request.form['body']
        res = send_email(to_mails, subject, body)
        return res
        
if __name__ == '__main__':
    app.run(debug=True)
