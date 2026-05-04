# Импорт встроенной библиотеки для работы веб-сервера
from http.server import BaseHTTPRequestHandler, HTTPServer
import os

# Настройки запуска
hostName = "localhost"  # Адрес для доступа по сети
serverPort = 2020  # Порт для доступа по сети


class MyServer(BaseHTTPRequestHandler):
    """
    Специальный класс, который отвечает за
    обработку входящих запросов от клиентов
    """

    def do_GET(self):
        """Метод для обработки входящих GET-запросов"""

        # Обработка запроса favicon.ico
        if self.path == "/favicon.ico":
            self.send_response(204)  # No content
            self.end_headers()
            return

        # Определяем какой файл запрошен на основе пути
        if self.path == "/" or self.path == "/main.html":
            filename = "main.html"
        elif self.path == "/catalog.html":
            filename = "catalog.html"
        elif self.path == "/category.html":
            filename = "category.html"
        elif self.path == "/contacts.html":
            filename = "contacts.html"
        elif self.path.endswith(".css"):
            filename = self.path[1:]  # убираем первый слеш
        elif self.path.endswith(".js"):
            filename = self.path[1:]
        else:
            # Если путь не соответствует ни одному из известных файлов,
            # проверяем существует ли такой файл
            filename = self.path[1:] if self.path.startswith("/") else self.path

        try:
            # Проверяем, существует ли файл
            if os.path.exists(filename):
                # Определяем тип контента на основе расширения файла
                if filename.endswith(".css"):
                    content_type = "text/css"
                elif filename.endswith(".js"):
                    content_type = "application/javascript"
                elif filename.endswith(".html") or filename.endswith(".htm"):
                    content_type = "text/html"
                else:
                    content_type = "text/plain"

                # Открываем и читаем файл
                with open(filename, "r", encoding="utf-8") as file:
                    data = file.read()

                # Отправляем ответ
                self.send_response(200)
                self.send_header("Content-type", content_type)
                self.end_headers()
                self.wfile.write(bytes(data, "utf-8"))

                # Логируем запрос
                print(f"[200] {self.path} -> {filename}")
            else:
                # Файл не найден
                self.send_response(404)
                self.send_header("Content-type", "text/html; charset=utf-8")
                self.end_headers()
                error_page = f"""
                <!DOCTYPE html>
                <html>
                <head>
                    <meta charset="utf-8">
                    <title>404 - Страница не найдена</title>
                    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
                </head>
                <body class="bg-light">
                    <div class="container text-center mt-5">
                        <div class="card shadow">
                            <div class="card-body">
                                <h1 class="display-1 text-danger">404</h1>
                                <h2>Страница не найдена</h2>
                                <p>Файл <strong>{filename}</strong> не существует на сервере.</p>
                                <a href="/" class="btn btn-primary">Вернуться на главную</a>
                            </div>
                        </div>
                    </div>
                </body>
                </html>
                """
                self.wfile.write(error_page.encode("utf-8"))
                print(f"[404] {self.path} -> {filename} не найден")

        except Exception as e:
            # Ошибка сервера
            self.send_response(500)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            error_page = f"""
            <!DOCTYPE html>
            <html>
            <head>
                <meta charset="utf-8">
                <title>500 - Ошибка сервера</title>
                <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
            </head>
            <body class="bg-light">
                <div class="container text-center mt-5">
                    <div class="card shadow">
                        <div class="card-body">
                            <h1 class="display-1 text-danger">500</h1>
                            <h2>Внутренняя ошибка сервера</h2>
                            <p>{str(e)}</p>
                            <a href="/" class="btn btn-primary">Вернуться на главную</a>
                        </div>
                    </div>
                </div>
            </body>
            </html>
            """
            self.wfile.write(error_page.encode("utf-8"))
            print(f"[500] {self.path} -> Ошибка: {str(e)}")

    def log_message(self, format, *args):
        """Переопределяем метод логирования"""
        print(f"[{self.address_string()}] {format % args}")


if __name__ == "__main__":
    # Инициализация веб-сервера
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("=" * 50)
    print(f"✅ Сервер запущен: http://{hostName}:{serverPort}")
    print("=" * 50)
    print("Доступные страницы:")
    print(f"  • Главная:     http://{hostName}:{serverPort}/")
    print(f"  • Каталог:     http://{hostName}:{serverPort}/catalog.html")
    print(f"  • Категории:   http://{hostName}:{serverPort}/category.html")
    print(f"  • Контакты:    http://{hostName}:{serverPort}/contacts.html")
    print("=" * 50)
    print("Нажмите Ctrl+C для остановки сервера")
    print("=" * 50)

    try:
        # Старт веб-сервера в бесконечном цикле
        webServer.serve_forever()
    except KeyboardInterrupt:
        # Корректный останов
        print("\n🛑 Сервер остановлен пользователем")

    # Корректная остановка веб-сервера
    webServer.server_close()
    print("✅ Сервер успешно остановлен")