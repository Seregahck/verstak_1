from flask import Flask, request, render_template_string, render_template, abort
import os

app = Flask(__name__)


# Функция для чтения HTML-файла с помощью контекстного менеджера
def read_html_file(filepath):
    """Читает HTML-файл и возвращает его содержимое"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()


# Главная страница - перенаправляем на контакты или отдаем простую заглушку
@app.route('/')
def home():
    # Можно отдать главную страницу, но по заданию нужно на GET возвращать "Контакты"
    # Поэтому просто сделаем редирект на /contacts
    # Или можно отдать страницу с товарами, но задание требует именно страницу "Контакты" на GET
    # Для соответствия заданию: любой GET-запрос возвращает страницу "Контакты"
    return contacts_page()


# Страница контактов (GET и POST)
@app.route('/contacts', methods=['GET', 'POST'])
def contacts_page():
    if request.method == 'GET':
        # Читаем HTML-файл с помощью контекстного менеджера
        html_content = read_html_file('templates/contacts.html')
        return html_content, 200, {'Content-Type': 'text/html'}

    elif request.method == 'POST':
        # Получаем данные из формы
        name = request.form.get('name', 'Не указано')
        email = request.form.get('email', 'Не указано')
        message = request.form.get('message', 'Не указано')

        # Выводим данные в консоль
        print("\n" + "=" * 50)
        print("НОВОЕ СООБЩЕНИЕ ИЗ ФОРМЫ КОНТАКТОВ")
        print(f"Имя: {name}")
        print(f"Email: {email}")
        print(f"Сообщение: {message}")
        print("=" * 50 + "\n")

        # После отправки формы можно показать страницу с подтверждением
        # Но по заданию просто обрабатываем POST без ошибок
        # Отдаем страницу контактов заново (или можно сообщение об успехе)
        success_html = read_html_file('templates/contacts.html')
        # Добавим простое уведомление через alert (можно модифицировать)
        success_html = success_html.replace('</body>',
                                            '<script>alert("Сообщение отправлено! Данные выведены в консоль сервера");</script></body>')
        return success_html, 200, {'Content-Type': 'text/html'}


# Обработчик ошибки 404 - дополнительный функционал
@app.errorhandler(404)
def page_not_found(error):
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>404 - Страница не найдена</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body>
        <div class="container text-center mt-5">
            <h1 class="display-1">404</h1>
            <p class="lead">Страница не найдена</p>
            <a href="/contacts" class="btn btn-primary">Вернуться на страницу контактов</a>
        </div>
    </body>
    </html>
    """
    return html, 404, {'Content-Type': 'text/html'}


# Обработчик ошибки 500 - дополнительный функционал
@app.errorhandler(500)
def internal_error(error):
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>500 - Внутренняя ошибка</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/css/bootstrap.min.css" rel="stylesheet">
    </head>
    <body>
        <div class="container text-center mt-5">
            <h1 class="display-1">500</h1>
            <p class="lead">Внутренняя ошибка сервера</p>
            <a href="/contacts" class="btn btn-primary">Вернуться на страницу контактов</a>
        </div>
    </body>
    </html>
    """
    return html, 500, {'Content-Type': 'text/html'}


if __name__ == '__main__':
    # Убедимся, что папка templates существует
    if not os.path.exists('templates'):
        os.makedirs('templates')

    # Запускаем сервер в режиме отладки
    app.run(debug=True, host='0.0.0.0', port=5000)