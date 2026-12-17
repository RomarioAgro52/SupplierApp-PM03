# Установка и запуск

На Windows установите [Git для Windows](https://git-scm.com/downloads/win). В Git Bash выполните следующие команды.

```bash
git --version
git clone https://github.com/RomarioAgro52/SupplierApp-PM03.git
cd SupplierApp-PM03
```

Откройте `SupplierApp.sln` в Visual Studio с компонентом «Разработка классических приложений .NET» и пакетом нацеливания .NET Framework 4.8. Выберите `Release | x86`, соберите решение и запустите `SupplierApp.exe`. Приложение обращается к 32-разрядному провайдеру Jet 4.0, поэтому сборка выполняется для x86. Рядом с `.exe` нужны файл конфигурации и каталог `Database` с файлом `SupplierApp.mdb`. Учебная учётная запись указана в [README проекта](../../README.md).

Штатный сценарий автоматической проверки находится в `Tests/Run-SmokeTests.ps1`. Он собирает приложение и запускает проверки на копии базы. Если запускать операции вручную, используйте отдельную копию рабочего каталога с базой.

Для аудиопроверки нужен Python 3 и обычный браузер. Команда создаёт учебный файл с двумя каналами, частотой 48 кГц, глубиной 16 бит и длительностью 10 секунд.

```bash
python docs/pm03/make_sample.py docs/pm03/local/pm03-input.wav
```

Откройте [KitLocal](https://kitlocal.dev/ru/tools/audio-trimmer), выберите WAV, отметьте диапазон с 1-й до 9-й секунды и скачайте результат. Запустите `audio_metrics.py`, передав пути к исходнику и экспорту. Папка `local` и файлы WAV исключены из Git.
