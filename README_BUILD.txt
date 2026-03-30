PROJECT KEEPER — СБОРКА PORTABLE ВЕРСИИ

1. Установи Python 3.11+
2. Открой проект в PyCharm или CMD
3. Выполни:

pip install -r requirements.txt

4. Для сборки portable версии выполни:

build.bat

5. Готовая папка будет здесь:

dist\ProjectKeeper\

6. Запускать файл:

dist\ProjectKeeper\ProjectKeeper.exe

ВАЖНО:
- projects.json создаётся рядом с exe автоматически.
- Это portable-версия: всю папку dist\ProjectKeeper можно переносить целиком.
- Формат onedir лучше для такого приложения, потому что JSON будет лежать прямо рядом с exe и приложение будет стабильно работать из своей папки.
