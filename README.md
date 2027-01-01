<div align="center">
  <img src="./assets/astra.svg" width="100%" alt="KodoDrive • Astra Optimization Pack — Контекст, память и проверка кода" />
  <a href="https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/Astra_Optimization_Pack_v2.0.zip"><img src="https://img.shields.io/badge/Скачать_все_15-ZIP-0F172A?style=for-the-badge&amp;labelColor=7C3AED" alt="Скачать все 15 навыков в ZIP" /></a>
  <a href="./docs/INSTALL-RU.md"><img src="https://img.shields.io/badge/Установка-ChatGPT_+_Codex-0F172A?style=for-the-badge&amp;labelColor=2563EB" alt="Установка в ChatGPT и Codex" /></a>
  <a href="./skills"><img src="https://img.shields.io/badge/Исходники-v2.0-0F172A?style=for-the-badge&amp;labelColor=0891B2" alt="Исходники v2.0" /></a>
</div>

<p align="center">
  <a href="#start">Быстрый старт</a> · <a href="#catalog">Каталог</a> · <a href="./docs/EXAMPLES.md">Примеры запросов</a> · <a href="#benchmark">Тесты</a> · <a href="#faq">Вопросы</a>
</p>

**Astra Optimization Pack** — 15 навыков для ChatGPT и Codex от [KodoDrive](https://github.com/svod011929). Они помогают продолжать длинные задачи в новом чате, находить нужные строки в больших файлах и проверять изменения перед выпуском.

Каждый навык — короткая инструкция для конкретной задачи. Например, **Smart File Reader** подсказывает, как найти обработчик ошибки в проекте, а **Context Compressor** собирает сводку, с которой можно продолжить работу завтра. Навыки независимы. Внутри только Markdown и YAML.

**Что изменилось в v2.0** · Суммарный объём 15 инструкций сократился с 2 612 до 572 слов. Smart File Reader, Tool Optimizer и Smart Debugging теперь предлагают сначала выбрать нужные функции и сообщения об ошибках. Подробные журналы стоит открывать, когда без них нельзя проверить вывод.

[Как обновиться с v1.0](./docs/INSTALL-RU.md) · [Посмотреть результаты тестов](#benchmark)

<a id="start"></a>
## 🚀 Попробуй на одной задаче

Представь, что ты исправляешь повторные заявки в Telegram-боте. В чате накопились логи и несколько вариантов решения. Для следующей сессии важнее всего сохранить, **что уже проверили и что ещё может сломаться**.

1. [Скачай Context Compressor](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/02-astra-context-compressor.zip).
2. В ChatGPT открой **Plugins → Skills → Add → Upload from your computer**. Выбери скачанный ZIP и проверь, что навык появился в **Installed**. Если меню нет, смотри [инструкцию](./docs/INSTALL-RU.md).
3. Вставь в чат короткий пример.

```text
Используй Astra Context Compressor. Подготовь сводку для нового чата.
У пользователя может быть только одна активная заявка на вывод.
Повторный клик проверили — второй заявки нет. Два одновременных
запроса пока не тестировали. Существующие балансы менять нельзя.
```

В сводке должны остаться ограничение на одну активную заявку, запрет менять балансы и различие между двумя проверками. **Повторный клик уже проверен, одновременные запросы ещё предстоит проверить.** Скопируй сводку в новый чат и приложи актуальные файлы, если они понадобятся.

<div align="center">
  <img src="./assets/terminal.svg" width="100%" alt="Фрагмент сводки по задаче с заявками в Telegram-боте" />
</div>

> [!TIP]
> [Скачать весь набор v2.0](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/Astra_Optimization_Pack_v2.0.zip) · [Инструкция для ChatGPT и Codex](./docs/INSTALL-RU.md)  
> Общий архив распакуй один раз. Внутри лежат 15 отдельных ZIP для импорта по одному. В каталоге ниже можно сразу скачать нужный навык.

<a id="catalog"></a>
## 🗂️ Каталог навыков

Название открывает исходную инструкцию. Ссылка **ZIP** скачивает один навык.


### ⚡ Экономия контекста и работа с файлами

| Навык | Когда пригодится | Скачать |
| --- | --- | :---: |
| [Token Optimizer](./skills/astra-token-optimizer/SKILL.md) | Сократить повторный анализ и лишние промежуточные ответы | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/01-astra-token-optimizer.zip) |
| [Context Compressor](./skills/astra-context-compressor/SKILL.md) | Подготовить сводку длинного чата с решениями и открытыми вопросами | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/02-astra-context-compressor.zip) |
| [Smart File Reader](./skills/astra-smart-file-reader/SKILL.md) | Найти связанные фрагменты кода, документа или журнала | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/03-astra-smart-file-reader.zip) |
| [Tool Optimizer](./skills/astra-tool-optimizer/SKILL.md) | Отфильтровать длинный вывод команд с сохранением ошибок | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/04-astra-tool-optimizer.zip) |
| [Adaptive Workflow](./skills/astra-adaptive-workflow/SKILL.md) | Выбрать глубину проверки с учётом риска задачи | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/05-astra-adaptive-workflow.zip) |

### 🧠 Память и продолжение работы

| Навык | Когда пригодится | Скачать |
| --- | --- | :---: |
| [Persistent Memory](./skills/astra-persistent-memory/SKILL.md) | Применить сохранённые предпочтения пользователя | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/06-astra-persistent-memory.zip) |
| [Session Recovery](./skills/astra-session-recovery/SKILL.md) | Продолжить прерванную задачу и проверить, какие действия завершились | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/07-astra-session-recovery.zip) |
| [Project Memory](./skills/astra-project-memory/SKILL.md) | Вести отдельные заметки об архитектуре и решениях проекта | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/08-astra-project-memory.zip) |
| [Planning with Files](./skills/astra-planning-with-files/SKILL.md) | Отмечать этапы работы, результаты проверок и следующий шаг | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/09-astra-planning-with-files.zip) |
| [Context Guard](./skills/astra-context-guard/SKILL.md) | Сверить результат с требованиями и найти забытые ограничения | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/10-astra-context-guard.zip) |

### 🛠️ Разработка и проверка результата

| Навык | Когда пригодится | Скачать |
| --- | --- | :---: |
| [Smart Debugging](./skills/astra-smart-debugging/SKILL.md) | Воспроизвести ошибку и проверить её причину | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/11-astra-smart-debugging.zip) |
| [Code Reviewer](./skills/astra-code-reviewer/SKILL.md) | Найти регрессии в изменённом коде и связанных вызовах | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/12-astra-code-reviewer.zip) |
| [Documentation First](./skills/astra-documentation-first/SKILL.md) | Сверить метод или настройку с документацией нужной версии | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/13-astra-documentation-first.zip) |
| [Anti-Hallucination](./skills/astra-anti-hallucination/SKILL.md) | Отделить подтверждённые выводы от предположений | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/14-astra-anti-hallucination.zip) |
| [Production Ready](./skills/astra-production-ready/SKILL.md) | Проверить сборку, запуск, миграции и возможность отката | [ZIP](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/15-astra-production-ready.zip) |

[Открыть все 15 примеров запросов →](./docs/EXAMPLES.md)

## 💡 Как выбрать навык

- **Чат стал слишком длинным.** В конце работы попроси **Context Compressor** сделать сводку. В следующем чате передай её **Session Recovery** вместе с текущими файлами. Он сверит, что успело измениться.
- **В проекте сотни файлов.** Начни со **Smart File Reader**. Когда найдёшь место сбоя, переходи к **Smart Debugging**. Если ошибка затрагивает несколько модулей, проверка должна охватить и их.
- **Готовишь обновление.** Попроси **Code Reviewer** проверить изменения. Затем **Production Ready** поможет понять, какие проверки остались перед запуском.

<a id="benchmark"></a>
## 📊 Где v2 экономит токены

**В трёх задачах с тяжёлыми журналами v2 сэкономила 10 245 токенов.** В остальных 12 исходных задачах все данные уже были в запросе, и добавление инструкций стоило ещё 1 294 токена. По сумме этих 15 задач экономия составила **4,31 %** относительно работы без навыков.

| GPT-6.3 Astra · Codex CLI | Без навыков | v1.0 | v2.0 | v2 к базе |
| --- | ---: | ---: | ---: | ---: |
| 12 задач с готовыми данными | 131 403 | 134 666 | 132 697 | +0,98 % |
| 3 задачи с выбором файлов и логов | 76 439 | 78 070 | 66 194 | −13,40 % |
| **Все 15 исходных задач** | **207 842** | **212 736** | **198 891** | **−4,31 %** |
| **Отдельный тест на коде 3 проектов** | **70 377** | **71 798** | **72 317** | **+2,76 %** |

**На реальном коде** проверяли Smart File Reader по одному вопросу об aiogram, Requests и Flask. Все варианты сразу нашли нужные методы. В Requests и Flask v2 дополнительно запросила вызывающие функции. Это дало больше контекста и увеличило расход. В этой серии базовый вариант оказался экономнее во всех трёх задачах.

**Качество по заданным критериям** совпало у всех трёх вариантов. Каждый выполнил 45 из 45 требований исходного набора и 9 из 9 требований по открытому коду. Дополнительно мы запустили тест на двойную отправку из ответа v2. Он выявил два вызова до исправления и прошёл после удаления повторной регистрации.

> Один прогон на вариант и задачу. Для прежних задач базу и v1 взяли из предыдущего замера. В серии с открытым кодом заново проверили все три варианта на девяти файлах, без запуска приложений. Считали вход и выход вместе, включая служебный контекст CLI и кэш. В запрос явно добавляли один подходящий навык. Списание лимитов ChatGPT и автоматический выбор навыков не измерялись.

[Подробные результаты и повторный запуск](./benchmarks/v2/README.md) · [Ответы по коду](./benchmarks/v2/real.jsonl) · [Замер v1](./benchmarks/v1/README.md) · [Скачать v1.0](https://github.com/svod011929/GPT-Top-Skill-s/raw/refs/heads/main/downloads/Astra_Optimization_Pack_v1.0.zip)

<a id="faq"></a>
## 💬 Частые вопросы

<details>
<summary><b>Нужно ли каждый раз писать название?</b></summary>

После установки ChatGPT может сам выбрать подходящий навык по смыслу задачи. Если нужен конкретный порядок работы, укажи название в запросе. Например, «Используй Astra Code Reviewer и проверь только изменения в последнем коммите».

</details>

<details>
<summary><b>Будут ли лимиты расходоваться медленнее?</b></summary>

В [тестах](#benchmark) результат зависел от задачи. Наибольшая экономия получилась там, где удалось пропустить длинные журналы. Для простых задач можно обойтись без дополнительной инструкции. На больших проектах сравнивай весь путь до готового результата, включая повторное чтение файлов и исправления. По числу токенов в Codex нельзя предсказать списание лимита ChatGPT.

</details>

<details>
<summary><b>Сохранится ли вся переписка?</b></summary>

Сводка сохраняет выбранные факты и решения. Навыки не увеличивают контекстное окно и не дают доступ к недоступным чатам. Для продолжения сохрани сводку или файл проекта там, где сможешь открыть его в следующем чате. Перед передачей удали пароли, токены и персональные данные.

</details>

<details>
<summary><b>Нужны ли сервер, API-ключ или подписка на сторонний сервис?</b></summary>

Сам комплект не требует сервера и не запускает сторонний код. Нужен клиент с поддержкой Skills. Доступ к файлам, поиску, памяти и запуску тестов зависит от выбранного окружения и разрешений. [Справка OpenAI](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

</details>

---

## 🔎 Источники и проверка

В наборе собраны самостоятельно написанные инструкции на английском языке. Запросы можно писать по-русски. Подходы к работе с контекстом, планированию, памяти и проверке кода описаны в [списке источников](./docs/SOURCES.md).

[Исходники навыков](./skills) · [Результаты проверки и SHA-256](./downloads/VALIDATION.json) · [Сообщить о проблеме](https://github.com/svod011929/GPT-Top-Skill-s/issues)

<p align="center">
  <a href="https://github.com/svod011929"><img src="https://img.shields.io/badge/GitHub-KodoDrive-7C3AED?style=flat-square&amp;logo=github&amp;logoColor=white" alt="KodoDrive на GitHub" /></a>
  <a href="https://t.me/DDDDEVELOPER"><img src="https://img.shields.io/badge/Telegram-@DDDDEVELOPER-26A5E4?style=flat-square&amp;logo=telegram&amp;logoColor=white" alt="Telegram @DDDDEVELOPER" /></a>
</p>
