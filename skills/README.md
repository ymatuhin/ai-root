# Скиллы

Глобальные скиллы для Claude Code, Codex, OpenCode и Antigravity. Источник — эта папка; подключение через символические ссылки описано в [README репозитория](../README.md).

## Активные скиллы (13)

### Автовызов (10)

Выбор навыков описан в [глобальных правилах](../AGENTS.md#выбор-навыков). Для выбора браузерного механизма используй `call-modern-web-guidance`.

| Навык | Назначение |
| --- | --- |
| [explore](explore/SKILL.md) | Исследование причин багов и выбор подхода |
| [grilling](grilling/SKILL.md) | Согласование нескольких связанных требований |
| [domain-modeling](domain-modeling/SKILL.md) | Предметная модель, словарь терминов ([GLOSSARY-FORMAT.md](domain-modeling/GLOSSARY-FORMAT.md)) и запись ADR ([ADR-FORMAT.md](domain-modeling/ADR-FORMAT.md)) |
| [implement](implement/SKILL.md) | Выполнение задачи в коде со встроенным ревью, исправлением очевидных дефектов и согласованием спорных пунктов |
| [review](review/SKILL.md) | Ревью изменений и текущего кода без правок. [Выбор объёма](review/CHANGES.md) |
| [simplify-code](simplify-code/SKILL.md) | Оценка сложности или упрощение с сохранением поведения |
| [good-naming](good-naming/SKILL.md) | Чеклист выбора и перепроверки имён в коде |
| [frontend-design](frontend-design/SKILL.md) | Разработка визуального решения, если его не задают макет и дизайн-система |
| [call-modern-web-guidance](call-modern-web-guidance/SKILL.md) | Русскоязычная обёртка для выбора нетривиальных механизмов HTML, CSS и браузерных API |
| [lgtmaybe](lgtmaybe/SKILL.md) | Открыть текущие Git-изменения в lgtmaybe с кратким резюме и разбивкой по этапам ревью (внешний симлинк) |

### Ручные (`disable-model-invocation: true`) (3)

| Навык | Назначение |
| --- | --- |
| [handoff](handoff/SKILL.md) | Сводка сессии в `/tmp` для продолжения в новой сессии |
| [retro](retro/SKILL.md) | Ретроспектива истории сессий (по умолчанию за 30 дней) и предложения по улучшению правил, проверок и окружения |
| [modern-web-guidance](modern-web-guidance/SKILL.md) | Справочник современных веб-API и UI-паттернов; вызывается через `call-modern-web-guidance` или явно |

## Архив

Неиспользуемые навыки сохранены в [archive/skills/](../archive/skills/): `codebase-design`, `doubt`, `good-css`, `prepare`, `prototype`, `tdd`, `teach`, `writing-for-agents`.

## Лицензии

Основа части навыков — [Matt Pocock](https://github.com/mattpocock/skills), лицензия MIT в [LICENSE](LICENSE). У `frontend-design` — Apache 2.0 ([frontend-design/LICENSE.txt](frontend-design/LICENSE.txt)). `modern-web-guidance` — из [GoogleChrome/modern-web-guidance](https://github.com/GoogleChrome/modern-web-guidance), Apache 2.0 ([modern-web-guidance/LICENSE](modern-web-guidance/LICENSE)). История изменений — в [CHANGELOG.md](CHANGELOG.md).
