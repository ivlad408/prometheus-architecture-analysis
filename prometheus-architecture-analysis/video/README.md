# Сценарій демонстраційного відео (до 4 хвилин)

**Тема:** Аналіз архітектури системи моніторингу Prometheus  
**Студент:** Лось В.В., група КНТ-116м  
**Репозиторій:** https://github.com/ivlad408/prometheus-architecture-analysis

> Перед записом перейдіть у каталог `prometheus-architecture-analysis`. Не озвучуйте показники як фактичні вимірювання, якщо вони не підтверджені живою демонстрацією або журналом запуску.

| Час | Що показувати | Що пояснити |
|---|---|---|
| 0:00–0:35 | Звіт і кореневий README | Мета роботи, об'єкт аналізу, структура матеріалів. |
| 0:35–1:20 | `2.1.png` | Pull-модель Prometheus та основні підсистеми: discovery, scrape, TSDB, PromQL, rules, notifier. |
| 1:20–2:10 | Таблиці/графіки у звіті та консоль | Запуск `python scripts/analyze_metrics.py`. Пояснити, що CSV архітектурного профілю містить аналітичні оцінки, а файл продуктивності — синтетичні дані (n=500). |
| 2:10–3:30 | Живий Prometheus на `http://localhost:9090/targets` і вкладка запитів | Показати власний target зі статусом UP та запит `up`. Windows Exporter на `localhost:9182` буде UP лише якщо він встановлений і запущений. |
| 3:30–4:00 | Висновки звіту та GitHub README | Підсумувати архітектурні переваги, обмеження й можливі розширення. |

## Підготовка демонстрації

З кореня репозиторію:

```powershell
cd prometheus-architecture-analysis
py -m pip install -r requirements.txt
py scripts/analyze_metrics.py
```

Для практичного показу запустіть Prometheus із конфігурацією `config/prometheus.yml`, потім відкрийте `http://localhost:9090/targets`. Windows Exporter — окремий процес; наявність його адреси в конфігурації сама по собі не означає, що target має статус UP.

Офіційна інструкція: https://prometheus.io/docs/introduction/first_steps/
