# Запросы для всех 15 навыков

[← К каталогу](../README.md#catalog) · [Установка](INSTALL-RU.md)

В ChatGPT скопируй запрос и приложи файлы, на которые он ссылается. В Codex можно заменить имя после слова «Используй» на идентификатор с символом `$`, указанный над примером.

## ⚡ Экономия контекста и работа с файлами

### [Token Optimizer](../skills/astra-token-optimizer/SKILL.md) · `$astra-token-optimizer`

> Используй Astra Token Optimizer. Разбери отчёт один раз. Дай выводы и ссылки на нужные разделы, сохрани все оговорки.

### [Context Compressor](../skills/astra-context-compressor/SKILL.md) · `$astra-context-compressor`

> Используй Astra Context Compressor. Собери контекст для нового чата. Сохрани имена файлов, точные ошибки и решения, которые мы отменили из-за риска потери данных.

### [Smart File Reader](../skills/astra-smart-file-reader/SKILL.md) · `$astra-smart-file-reader`

> Используй Astra Smart File Reader. Найди в приложенном проекте, где обрабатывается кнопка «Вывести». Проверь вызываемый код и назови файлы и строки.

### [Tool Optimizer](../skills/astra-tool-optimizer/SKILL.md) · `$astra-tool-optimizer`

> Используй Astra Tool Optimizer. Разбери результаты тестов. Сгруппируй повторы, сохрани коды завершения и покажи первый сбой каждой группы.

### [Adaptive Workflow](../skills/astra-adaptive-workflow/SKILL.md) · `$astra-adaptive-workflow`

> Используй Astra Adaptive Workflow. Исправь опечатку в подсказке и проверь, где ещё она используется. Не меняй поведение кнопки.

## 🧠 Память и продолжение работы

### [Persistent Memory](../skills/astra-persistent-memory/SKILL.md) · `$astra-persistent-memory`

> Используй Astra Persistent Memory. Вспомни мои доступные предпочтения к оформлению README. Отдели их от догадок.

### [Session Recovery](../skills/astra-session-recovery/SKILL.md) · `$astra-session-recovery`

> Используй Astra Session Recovery. Продолжи по этой сводке. Сначала проверь, прошла ли миграция. Повторно её не запускай.

### [Project Memory](../skills/astra-project-memory/SKILL.md) · `$astra-project-memory`

> Используй Astra Project Memory. Обнови раздел архитектуры в PROJECT.md по текущему коду. Укажи, где хранятся настройки, без значений секретов.

### [Planning with Files](../skills/astra-planning-with-files/SKILL.md) · `$astra-planning-with-files`

> Используй Astra Planning with Files. Составь PLAN.md для перехода на новую версию библиотеки. У каждого этапа укажи проверку и условия отката.

### [Context Guard](../skills/astra-context-guard/SKILL.md) · `$astra-context-guard`

> Используй Astra Context Guard. Сверь реализацию с ТЗ и последними правками. Какие требования не выполнены или не проверены?

## 🛠️ Разработка и проверка результата

### [Smart Debugging](../skills/astra-smart-debugging/SKILL.md) · `$astra-smart-debugging`

> Используй Astra Smart Debugging. После обновления бот дважды отправляет уведомление. По приложенным логам и коду найди причину и предложи проверку.

### [Code Reviewer](../skills/astra-code-reviewer/SKILL.md) · `$astra-code-reviewer`

> Используй Astra Code Reviewer. Проверь этот diff на потерю данных при двух одновременных запросах. Для каждой проблемы покажи сценарий и строку. Код не меняй.

### [Documentation First](../skills/astra-documentation-first/SKILL.md) · `$astra-documentation-first`

> Используй Astra Documentation First. Определи версию aiogram по lock-файлу. Проверь сигнатуру метода по официальной документации и дай ссылку.

### [Anti-Hallucination](../skills/astra-anti-hallucination/SKILL.md) · `$astra-anti-hallucination`

> Используй Astra Anti-Hallucination. Сверь итоговый отчёт с приложенными цифрами. Пересчитай проценты и отметь выводы, для которых данных мало.

### [Production Ready](../skills/astra-production-ready/SKILL.md) · `$astra-production-ready`

> Используй Astra Production Ready. Проверь готовность обновления к запуску на Ubuntu. Раздели успешные, проваленные и пропущенные проверки. На сервер ничего не выкладывай.

