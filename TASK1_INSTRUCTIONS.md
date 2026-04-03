# Task 1 — Nanobot Agent Setup & Testing

## Files Created

- `nanobot/config.json` — конфигурация nanobot с MCP сервером
- `nanobot/workspace/skills/lms/SKILL.md` — skill prompt для LMS
- `REPORT.md` — шаблон отчёта (заполни ответами агента)

## Part A — Bare Agent (без MCP)

### 1. Запусти агента с вопросами:

```bash
cd ~/se-toolkit-lab-8/nanobot

# Вопрос про agentic loop
/root/.local/bin/uv run nanobot agent --logs --session cli:task1a-loop -c ./config.json -m "What is the agentic loop?"

# Вопрос про labs
/root/.local/bin/uv run nanobot agent --logs --session cli:task1a-labs -c ./config.json -m "What labs are available in our LMS?"
```

### 2. Скопируй ответы в `REPORT.md` в секцию **Task 1A**

---

## Part B — Agent with LMS Tools (с MCP)

### 1. Запусти агента с MCP инструментами:

```bash
cd ~/se-toolkit-lab-8/nanobot

# Вопрос про labs
NANOBOT_LMS_BACKEND_URL=http://localhost:42002 NANOBOT_LMS_API_KEY=12345 \
  /root/.local/bin/uv run nanobot agent --logs --session cli:task1b-labs -c ./config.json -m "What labs are available?"

# Вопрос про health
NANOBOT_LMS_BACKEND_URL=http://localhost:42002 NANOBOT_LMS_API_KEY=12345 \
  /root/.local/bin/uv run nanobot agent --logs --session cli:task1b-health -c ./config.json -m "Is the LMS backend healthy?"

# Сложный вопрос
NANOBOT_LMS_BACKEND_URL=http://localhost:42002 NANOBOT_LMS_API_KEY=12345 \
  /root/.local/bin/uv run nanobot agent --logs --session cli:task1b-pass-rates -c ./config.json -m "Which lab has the lowest pass rate?"
```

### 2. Скопируй ответы в `REPORT.md` в секцию **Task 1B**

---

## Part C — Skill Prompt

### 1. Запусти агента с skill prompt:

```bash
cd ~/se-toolkit-lab-8/nanobot

# Вопрос без указания lab
/root/.local/bin/uv run nanobot agent --logs --session cli:task1c -c ./config.json -m "Show me the scores"
```

### 2. Скопируй ответ в `REPORT.md` в секцию **Task 1C**

---

## Проверка Acceptance Criteria

- [ ] Nanobot установлен в `nanobot/` проекте
- [ ] Агент отвечает на общие вопросы
- [ ] MCP инструменты настроены, агент возвращает реальные данные
- [ ] LMS skill направляет использование инструментов
- [ ] `REPORT.md` содержит ответы из всех трёх частей

---

## Troubleshooting

### Если агент не отвечает:
1. Проверь, что Qwen Code API запущен: `docker ps | grep qwen-code-api`
2. Проверь логи: `docker logs se-toolkit-lab-8-qwen-code-api-1 --tail 20`

### Если MCP инструменты не работают:
1. Проверь, что backend запущен: `curl http://localhost:42002/docs`
2. Проверь, что mcp-lms установлен: `/root/.local/bin/uv pip list | grep mcp-lms`

### Если skill prompt не применяется:
1. Проверь, что файл существует: `cat ~/se-toolkit-lab-8/nanobot/workspace/skills/lms/SKILL.md`
2. Убедись, что frontmatter правильный (name, description, always: true)
