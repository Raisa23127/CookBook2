import sys
import sqlite3
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QMessageBox

class ClearShoppingListApp(QWidget):
    """Приложение с одной кнопкой для очистки списка покупок"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Очистить список покупок")
        self.setGeometry(100, 100, 300, 200)
        
        layout = QVBoxLayout()
        
        # ОДНА КНОПКА - Очистить список покупок
        self.clear_button = QPushButton("🧹 Очистить список покупок (DELETE)")
        self.clear_button.clicked.connect(self.clear_shopping_list)
        self.clear_button.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 15px;
                border-radius: 5px;
                margin: 10px;
            }
            QPushButton:hover {
                background-color: #d32f2f;
            }
        """)
        layout.addWidget(self.clear_button)
        
        # Подсказка
        from PyQt6.QtWidgets import QLabel
        hint = QLabel("Нажмите кнопку чтобы выполнить\nDELETE FROM Shopping_List")
        hint.setStyleSheet("color: #666; padding: 10px;")
        layout.addWidget(hint)
        
        self.setLayout(layout)
    
    def clear_shopping_list(self):
        """Выполняем DELETE FROM Shopping_List"""
        # 1. Подтверждение
        reply = QMessageBox.question(
            self,
            "Очистка списка покупок",
            "УДАЛИТЬ ВСЕ записи из списка покупок?\n\n"
            "Это действие нельзя отменить!",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply != QMessageBox.StandardButton.Yes:
            print("Очистка отменена")
            return
        
        try:
            # 2. Подключаемся к базе
            conn = sqlite3.connect('cookbook.db')
            cursor = conn.cursor()
            
            # 3. Выполняем DELETE запрос
            cursor.execute("DELETE FROM Shopping_List")
            
            # 4. Получаем количество удаленных строк
            deleted_count = cursor.rowcount
            
            # 5. Сохраняем изменения
            conn.commit()
            conn.close()
            
            # 6. Показываем результат
            QMessageBox.information(
                self,
                "Успешно!",
                f"Список покупок очищен!\n\n"
                f"Удалено записей: {deleted_count}\n"
                f"Выполнен запрос: DELETE FROM Shopping_List"
            )
            
            print(f"✅ DELETE выполнен! Удалено записей: {deleted_count}")
            
        except Exception as e:
            QMessageBox.critical(self, "Ошибка", f"Не удалось очистить список:\n{str(e)}")

# Запуск
if __name__ == "__main__":
    print("Демонстрация кнопки 'Очистить список покупок'")
    print("Нажмите кнопку для выполнения DELETE FROM Shopping_List")
    
    app = QApplication(sys.argv)
    window = ClearShoppingListApp()
    window.show()
    sys.exit(app.exec())