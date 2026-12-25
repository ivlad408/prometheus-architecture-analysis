# Prometheus Architecture Analysis

Атестаційний проєкт з аналізу архітектури системи моніторингу Prometheus.

**Основні матеріали:** каталог [prometheus-architecture-analysis/](prometheus-architecture-analysis/). Перейдіть у нього для запуску скриптів і перегляду звіту.

## Швидкий старт

```powershell
cd prometheus-architecture-analysis
py -m pip install -r requirements.txt
py scripts/analyze_metrics.py
```

Докладні пояснення щодо походження даних, обмежень аналізу, запуску Prometheus і структури файлів наведені в [README проєкту](prometheus-architecture-analysis/README.md).

## Важливо щодо інтерпретації результатів

У наборі даних є аналітичні оцінки архітектурних метрик та синтетичні затримки. Вони не є автоматично підтвердженими результатами профілювання вихідного коду або live-навантажувального тесту. Див. [DATA_PROVENANCE.md](prometheus-architecture-analysis/DATA_PROVENANCE.md).

## Офіційна документація

- https://prometheus.io/docs/introduction/first_steps/
- https://prometheus.io/docs/prometheus/latest/configuration/configuration/
