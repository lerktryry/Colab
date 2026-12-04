
def main():

    try:
        # 1.  Создание и настройка класса
        import config
        from src.analyzer import OrderAnalyzer

        analyzer = OrderAnalyzer()

        print("Начало обработки CSV-файлов")

        # 2. Обработка файлов
        results, successful_files, failed_files = analyzer.process_all_files()
        # 3. Сохранение отчета и вывод статистики
        report_path = analyzer.save_report(results)

        print("Обработка завершена")
        print(f"Всего файлов: {successful_files + failed_files}")
        print(f"Успешно обработано: {successful_files}")
        print(f"Файлов с ошибками: {failed_files}")
        print(f"Отчет сохранен: {report_path}")
        print(f"Журнал ошибок: {config.LOGS_DIR / config.LOG_FILE}")

    # Ошибки выполнения программы
    except Exception as error:
        print(f"Ошибка выполнения программы: {error}")

if __name__ == "__main__":
    main()
