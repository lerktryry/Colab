
# Подключение библиотеки
from pathlib import Path

# Определение пути к основной папке (директории) проекта
BASE_DIR = Path(__file__).resolve().parent
# Определение пути к папкам проекта
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"
# Файл итогового отчета
OUTPUT_FILE = "summary_report.csv"
# Файл журнала ошибок
LOG_FILE = "errors.log"
# Файлы, подлежащие обработке (формат, кодировка)
FILE_PATTERN = "*.csv"
CSV_ENCODING = "utf-8-sig"
CSV_SEPARATOR = ","
# Определение параметров фильтрации заказов
STATUS_COLUMN = "status"
DELIVERED_STATUS = "Delivered"
AMOUNT_COLUMN = "total_amount"
# Округление значение метрик
ROUND_PRECISION = 2
# Журнал ошибок
LOG_LEVEL = "ERROR"
LOG_ENCODING = "utf-8"
LOG_FORMAT = "%(asctime)s | %(levelname)s | %(message)s"

# Определение списка обязательных столбцов исходных CSV-файлов
REQUIRED_COLUMNS = [
    "order_id",
    "person_id",
    "order_date",
    "status",
    "total_amount",
    "currency",
    "payment_method",
    "shipping_method",
    "notes"
]

# Определение названия и порядка столбцов итогового отчета
REPORT_COLUMNS = [
    "filename",
    "total_revenue",
    "average_order_value",
    "order_count"
]
