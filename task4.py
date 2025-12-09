from flask import Flask, render_template

app = Flask(__name__)

def get_sample_data():
    data = [
        {"id": 1, "name": "Иван Иванов", "email": "ivan@example.com",
         "registration_date": "2024-01-15", "status": "Активен"},
        {"id": 2, "name": "Мария Петрова", "email": "maria@example.com",
         "registration_date": "2024-02-20", "status": "Активен"},
        {"id": 3, "name": "Алексей Сидоров", "email": "alex@example.com",
         "registration_date": "2024-03-10", "status": "Неактивен"},
        {"id": 4, "name": "Елена Кузнецова", "email": "elena@example.com",
         "registration_date": "2024-01-30", "status": "Активен"},
        {"id": 5, "name": "Дмитрий Волков", "email": "dmitry@example.com",
         "registration_date": "2024-02-05", "status": "Заблокирован"},
    ]
    return data

@app.route("/")
def index():
    data = get_sample_data()
    return render_template("table.html", users=data, title="Таблица пользователей")

app.run(debug=True)