import subprocess
import sys
from pathlib import Path

def main():
    """Точка входа для запуска веб-интерфейса Streamlit."""
    print("Запуск TaskPrioritizer...")
    
    # Проверяем, существует ли файл app.py
    app_path = Path("ui/app.py")
    if not app_path.exists():
        print(f"Ошибка: Файл {app_path} не найден. Проверьте структуру проекта.")
        sys.exit(1)
        
    # Запускаем streamlit как подпроцесс
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", str(app_path)])
    except KeyboardInterrupt:
        print("\nРабота приложения завершена.")
    except Exception as e:
        print(f"Произошла ошибка при запуске: {e}")

if __name__ == "__main__":
    main()