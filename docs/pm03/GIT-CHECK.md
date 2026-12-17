# Как проверить ветки и историю

Основная ветка `main` содержит README и результаты. Тест-кейсы, скрипты и проверка результатов добавлены в `feature/pm03-tests` и объединены с `main` командой `git merge --no-ff`.

```bash
git status --short --branch
git log --graph --oneline --decorate 37b1be0..HEAD
git rev-list --parents -n 1 HEAD
git check-ignore -v docs/pm03/local/pm03-input.wav docs/pm03/settings.env.local
git diff --stat 37b1be0..HEAD
```

В свежей копии статус показывает имя ветки и её связь с `origin/main`. В истории после исходного коммита видно пять изменений и объединяющий коммит с двумя родителями. Временный WAV и файл локальных настроек игнорируются. Чтобы открыть только историю результатов, выполните `git log --oneline -- docs/pm03/RESULTS.md`.
