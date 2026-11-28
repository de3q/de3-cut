# de3 cut

Локальная нарезка длинных видео в вертикальные клипы с субтитрами.
Видео не покидает компьютер: загрузка, распознавание речи и рендер идут
на этой машине.

**Стиль:** монохромный «жидкое стекло» DE3 — чёрный, белый, хром.
**Шрифты:** Onest + Unbounded.

## Запуск

Windows 10/11 x64 — распаковать папку целиком и открыть:

- `de3 cut.bat` — обычный запуск;
- `de3 cut.vbs` — без окна консоли;
- `de3 cut console.bat` — если нужно увидеть текст ошибки;
- `de3 cut diagnostics.bat` — разбор `app.log`.

Подробности — в `README-de3-cut.txt`.

## EXE-сборка

Готовая Windows-сборка: `dist\de3 cut\de3 cut.exe` (onedir, папку `_internal`
переносить только вместе с exe). Портативный архив:
`release\de3-cut-2.4.0-win64.zip`.

Пересобрать:

```powershell
powershell -ExecutionPolicy Bypass -File packaging\build_windows.ps1
```

Инструкция и состав — `packaging\README-BUILD.md`.

## Исходный код

Рядом с установленным приложением: `source\` — Python, интерфейс, сборка и
`requirements.txt`. Начни с `source\README-SOURCE.txt`.

## Telegram

Новые версии, гайды и разборы: **[t.me/DE3NAKE](https://t.me/DE3NAKE)**

© 2026 de3 cut
