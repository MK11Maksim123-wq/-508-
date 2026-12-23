# 🤖 Локальный ИИ-помощник для демэкзамена

**Ollama + Qwen2.5:1.5b + RAG** — шпаргалка с искусственным интеллектом, которая работает **без интернета** прямо в браузере.

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0%2B-black?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Ollama](https://img.shields.io/badge/Ollama-local-orange)](https://ollama.com/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-vector%20DB-green)](https://www.trychroma.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Offline](https://img.shields.io/badge/Offline-✅%20works-success)]()

---

## 🎯 О проекте

Студенты не могут вызубрить все билеты, а на демэкзамене их отключают от интернета. Этот проект — **локальный ИИ-помощник**, который:

- 📚 «Прочитал» все билеты и методички (10 файлов в `knowledge_base/`)
- 🧠 Отвечает на вопросы по специальности **09.02.13** «Интеграция решений с применением технологий ИИ»
- 🔌 Работает **полностью офлайн** после установки
- 🌐 Открывается в **обычном браузере** — без Docker и лишних зависимостей
- 💪 Тянет всего **~2–3 ГБ ОЗУ** (влезает в 4 ГБ)
- 📎 Показывает **источники** — из какого файла взят ответ

> ⚠️ Помощник — это **шпаргалка**, а не готовое решение. Он помогает вспомнить теорию и синтаксис, но код студент пишет сам.

---

## 🏗️ Архитектура
