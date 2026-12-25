# Аналіз архітектури Prometheus

Атестаційна робота: **«Аналіз архітектури вільного програмного забезпечення на прикладі системи моніторингу Prometheus»**.

## Структура

- `config/prometheus.yml` — приклад конфігурації self-monitoring і додаткового target Windows Exporter.
- `data/prometheus_metrics.csv` — аналітичний профіль 10 підсистем.
- `data/performance_metrics.csv` — синтетичний набір із 500 записів затримок.
- `scripts/analyze_metrics.py` — перевірка вхідних CSV, перерахунок індексу нестабільності та описова статистика.
- `report/` — пояснювальна записка.
- `video/README.md` — сценарій демонстраційного відео.
- `2.1.png`, `3.1.png`–`3.4.png`, `4.1.jpg`–`4.7.jpg` — графічні матеріали.

## Встановлення та запуск аналізу

Потрібен Python 3.10 або новіший.

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
py -m pip install -r requirements.txt
py scripts/analyze_metrics.py
```

Скрипт знаходить вхідні файли відносно власного розташування, тому його можна запускати з будь-якого робочого каталогу. Результат обчислення індексу нестабільності буде створено в `results/static_metrics_calculated.csv`.

## Запуск Prometheus у Windows

1. Завантажте офіційний бінарний дистрибутив Prometheus для Windows: https://prometheus.io/download/
2. Розпакуйте архів.
3. Із кореня репозиторію запустіть Prometheus, вказавши фактичний шлях до розпакованого `prometheus.exe`:

```powershell
$PrometheusExe = "C:\\prometheus\\prometheus.exe"
$Config = (Resolve-Path ".\\prometheus-architecture-analysis\\config\\prometheus.yml").Path
& $PrometheusExe "--config.file=$Config"
```

Замініть `C:\\prometheus\\prometheus.exe` на фактичне розташування бінарного файлу.

4. Відкрийте http://localhost:9090/targets. Для базової перевірки виконайте запит `up`.

Конфігурація містить два targets:
- Prometheus: `localhost:9090` — працює разом із самим Prometheus.
- Windows Exporter: `localhost:9182` — стане `UP` лише після встановлення та запуску Windows Exporter.

Для Windows використовуйте саме [Windows Exporter](https://github.com/prometheus-community/windows_exporter), а не Node Exporter (він призначений переважно для Unix-подібних систем). Якщо Windows Exporter не встановлено, його target буде `DOWN`; Prometheus при цьому продовжить працювати та збирати власні метрики.

## Методологічні обмеження

Див. [DATA_PROVENANCE.md](DATA_PROVENANCE.md). Коротко: архітектурні показники в CSV є наданими аналітичними оцінками, доки їх не буде підтверджено повторюваним статичним аналізом; latency CSV є синтетичним набором і не повинен подаватися як реальний benchmark. Сам скрипт перераховує індекс нестабільності за формулою `I = Fan-out / (Fan-in + Fan-out)`, але не вимірює CC, CBO чи test coverage з вихідного коду.

## Відтворюваність

Зберігайте версію Python, версії залежностей, ОС, версію Prometheus, точну конфігурацію та журнали експериментів. Для тверджень про фактичні затримки/ресурси додавайте сирі результати вимірювань і опис методики.

## Ліцензія та джерела

Prometheus — проєкт із відкритим вихідним кодом; див. https://github.com/prometheus/prometheus. Для використання коду та матеріалів дотримуйтеся відповідних ліцензій і вимог атрибуції.
