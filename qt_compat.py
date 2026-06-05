"""
Qt 兼容导入层
优先使用 PySide2（兼容 Win7），回退到 PySide6（macOS/Win10+）
"""

try:
    from PySide2.QtWidgets import (
        QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
        QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox,
        QFileDialog, QSplitter, QFormLayout, QDoubleSpinBox,
        QDateTimeEdit, QGroupBox, QTableWidget, QTableWidgetItem,
        QAbstractItemView, QHeaderView, QMenu, QShortcut
    )
    from PySide2.QtCore import Qt, Signal, QDateTime
    from PySide2.QtGui import QKeySequence, QKeyEvent
    QT_BINDING = 'PySide2'
except ImportError:
    from PySide6.QtWidgets import (
        QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
        QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox,
        QFileDialog, QSplitter, QFormLayout, QDoubleSpinBox,
        QDateTimeEdit, QGroupBox, QTableWidget, QTableWidgetItem,
        QAbstractItemView, QHeaderView, QMenu
    )
    from PySide6.QtGui import QKeySequence, QShortcut, QKeyEvent
    from PySide6.QtCore import Qt, Signal, QDateTime
    QT_BINDING = 'PySide6'


def setup_highdpi(app):
    """设置高DPI（仅在PySide6下生效）"""
    if QT_BINDING == 'PySide6':
        try:
            QApplication.setHighDpiScaleFactorRoundingPolicy(
                Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
            )
        except Exception:
            pass
