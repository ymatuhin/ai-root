# ai-root

Общий источник пользовательских правил и навыков для Claude Code, Codex, OpenCode и Antigravity (`agy`). Репозиторий расположен в `~/Dev/ai-root`. Остальные проекты находятся рядом с ним и не входят в его Git-дерево.

- `AGENTS.md` — общие правила для всех проектов.
- `CLAUDE.md` — ссылка на общие правила в `AGENTS.md`.
- `skills/` — пользовательские навыки с ресурсами и метаданными.
- `rules/codex/` — правила разрешений команд, специфичные для Codex.
- `scripts/` — установка (`install.py`) и самопроверка репозитория (`check.py`).

## Подключение

```sh
python3 scripts/install.py
```

Запускай команду из `~/Dev/ai-root`. Нужен Python 3.9 или новее. Скрипт создаёт ссылки на этот checkout:

| Назначение | Путь |
| --- | --- |
| Глобальные правила Claude | `~/.claude/CLAUDE.md` |
| Глобальные правила Codex | `~/.codex/AGENTS.md` |
| Глобальные правила OpenCode | `~/.config/opencode/AGENTS.md` |
| Глобальные правила Antigravity | `~/.gemini/config/AGENTS.md` |
| Навыки Claude | `~/.claude/skills/<имя>` |
| Навыки Codex | `~/.agents/skills/<имя>` |
| Навыки OpenCode | `~/.config/opencode/skills/<имя>` |
| Навыки Antigravity | `~/.gemini/config/skills/<имя>` |
| Разрешения Codex | `~/.codex/rules/*.rules` |

Учитываются `CODEX_HOME` и `XDG_CONFIG_HOME`. Заменяемые файлы перемещаются в `~/.local/state/ai-root/backups/<дата-время>/` с сохранением пути относительно домашней папки. Старый репозиторий навыков сохраняется там целиком, включая `.git` и незакоммиченные изменения. Старый удалённый репозиторий скрипт не удаляет.

Правки существующих файлов доступны через ссылки сразу. После добавления, переименования или удаления навыка запусти установку снова. Скрипт переносит устаревшие ссылки на навыки этого checkout в резервную папку; чужие ссылки и обычные каталоги сохраняет. Для обновления списка навыков в уже открытом агенте начни новую сессию. Системные навыки Codex и навыки плагинов остаются под управлением приложений; настройки учётных записей и токены сюда не копируются.

Для отката убери созданные ссылки и верни нужные файлы из резервной папки на прежние места. Сохрани резервную папку до проверки агентов.

## Самопроверка

```sh
python3 scripts/check.py
```

Проверяет бюджет `AGENTS.md`, целостность симлинков и frontmatter навыков, синхронность `skills/README.md`, отсутствие автовызова у `modern-web-guidance`, синтаксис Python и правила Codex (`codex execpolicy check`, если установлен `codex`).

## Источники

Пути подключения сверены с документацией [Codex](https://developers.openai.com/codex/skills/), [Claude Code](https://code.claude.com/docs/en/skills), [навыков OpenCode](https://opencode.ai/docs/skills/), [инструкций OpenCode](https://opencode.ai/docs/instructions/), [правил Antigravity](https://antigravity.google/docs/rules/) и [навыков Antigravity](https://antigravity.google/docs/skills/).

Происхождение и лицензии перенесённых навыков — в [skills/README.md](skills/README.md).
