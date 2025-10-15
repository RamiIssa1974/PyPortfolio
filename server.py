import os
from flask import Flask, render_template, request, redirect
import csv
os.system("cls")

app = Flask(__name__)
@app.route('/<string:page_name>')
def html_page(page_name=None):
    return render_template(page_name)

 
@app.route('/submit_form', methods=['POST', 'GET'])
def submit_form():
    if request.method == 'POST':
        try:
            data = request.form.to_dict()
            write_to_file(data['email'], data['subject'], data['message'])
            write_to_csv(data['email'], data['subject'], data['message'])
            return redirect('/thankyou.html')
        except Exception as e:
            print(f"Error: {e}")
            return "There was an error processing your request."
     
    return "Form submitted successfully"

def write_to_file(email, subject, message):
    with open('database.txt', mode='a') as database:
        file = database.write(f'\n{email}, {subject}, {message}')

def write_to_csv(email, subject, message):
    file_path = 'database.csv'
    file_exists = os.path.exists(file_path)

    with open(file_path, mode='a', newline='', encoding='utf-8') as database:
        csv_writer = csv.writer(database, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
        if not file_exists or os.stat(file_path).st_size == 0:
            csv_writer.writerow(['Email', 'Subject', 'Message'])
        csv_writer.writerow([email, subject, message])
