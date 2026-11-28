# Сборка de3 cut для Windows

Готовая сборка — `dist\de3 cut\de3 cut.exe` (onedir).
Рядом лежит папка `_internal` — её нужно распространять вместе с exe.

## Требования

- Windows 10/11 x64
- Python 3.12 x64 (системный, только для сборки)
- Интернет для установки PyInstaller

## Сборка

Из корня проекта:

```powershell
powershell -ExecutionPolicy Bypass -File packaging\build_windows.ps1
```

Скрипт:

1. создаёт `.build-venv`;
2. ставит `pyinstaller==6.14.2`;
3. собирает `packaging\vendor.tar.gz` из `desktop\vendor` (Node + PO-провайдер);
4. запускает `packaging\de3_cut.spec`;
5. кладёт рядом с exe `de3 cut.exe.config` (нужен pythonnet/CLR на дисках вроде `D:`);
6. копирует README и лицензию.

## Что внутри exe

- `web\` — интерфейс de3 cut;
- `assets\` — шрифты, иконки, yt-dlp плагины;
- `models\whisper-small\` — модель распознавания речи;
- `bundle\vendor.tar.gz` — Node/POT, распаковывается при первом запуске в `%APPDATA%\de3cut\runtime\vendor`;
- Python-зависимости из `site-packages`.

Пользовательские данные: `%APPDATA%\de3cut` (БД, проекты, логи).
Первый запуск распаковывает Node — это занимает несколько секунд.

## Проверка

```powershell
$env:DE3CUT_DATA = "D:\ViralCut\.build-test-data"
$env:DE3CUT_AUTOCLOSE = "10"
.\dist\de3 cut\de3 cut.exe
```

Лог: `D:\ViralCut\.build-test-data\app.log`.

## Примечание

`de3 cut.exe.config` обязателен: он включает `loadFromRemoteSources` для
.NET Framework. Без него pythonnet может не загрузить `Python.Runtime.dll`,
если приложение запущено с диска, который CLR считает «сетевым» (например `D:`).
