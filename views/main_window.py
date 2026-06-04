"""
主窗口视图
"""
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTextEdit, QMessageBox,
    QFileDialog, QSplitter, QApplication
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QClipboard, QKeySequence, QShortcut

from views.record_form import RecordForm
from views.record_table import RecordTable


class MainWindow(QMainWindow):
    """主窗口"""
    
    # 案件管理信号
    new_case_requested = Signal()
    open_case_requested = Signal()
    save_case_requested = Signal()
    save_as_case_requested = Signal()
    
    # 流水操作信号
    add_record_requested = Signal()
    update_record_requested = Signal()
    delete_record_requested = Signal()
    clear_records_requested = Signal()
    
    # 输出操作信号
    generate_transcript_requested = Signal()
    copy_transcript_requested = Signal()
    export_excel_requested = Signal()
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("执法笔录流水辅助生成系统")
        self.setMinimumSize(1200, 800)
        self._setup_ui()
        self._setup_shortcuts()
    
    def _setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        # === 顶部：案件管理区域 ===
        case_layout = QHBoxLayout()
        
        case_layout.addWidget(QLabel("案件名称:"))
        self.case_name_edit = QLineEdit()
        self.case_name_edit.setPlaceholderText("请输入案件名称")
        case_layout.addWidget(self.case_name_edit, stretch=1)
        
        self.new_case_btn = QPushButton("新建案件")
        self.open_case_btn = QPushButton("打开案件")
        self.save_case_btn = QPushButton("保存案件")
        self.save_as_btn = QPushButton("另存为")
        
        self.new_case_btn.clicked.connect(self.new_case_requested.emit)
        self.open_case_btn.clicked.connect(self.open_case_requested.emit)
        self.save_case_btn.clicked.connect(self.save_case_requested.emit)
        self.save_as_btn.clicked.connect(self.save_as_case_requested.emit)
        
        case_layout.addWidget(self.new_case_btn)
        case_layout.addWidget(self.open_case_btn)
        case_layout.addWidget(self.save_case_btn)
        case_layout.addWidget(self.save_as_btn)
        
        layout.addLayout(case_layout)
        
        # === 中间区域：表单 + 表格 ===
        splitter = QSplitter(Qt.Vertical)
        
        # 流水录入表单
        self.record_form = RecordForm()
        self.record_form.save_requested.connect(self.add_record_requested.emit)
        self.record_form.update_requested.connect(self.update_record_requested.emit)
        splitter.addWidget(self.record_form)
        
        # 流水表格
        self.record_table = RecordTable()
        self.record_table.record_double_clicked.connect(self._on_edit_record)
        splitter.addWidget(self.record_table)
        
        splitter.setSizes([350, 450])
        layout.addWidget(splitter, stretch=1)
        
        # === 底部：笔录输出 + 操作按钮 ===
        output_layout = QVBoxLayout()
        
        output_label_layout = QHBoxLayout()
        output_label_layout.addWidget(QLabel("生成笔录:"))
        output_label_layout.addStretch()
        output_layout.addLayout(output_label_layout)
        
        self.transcript_edit = QTextEdit()
        self.transcript_edit.setPlaceholderText("点击\"生成笔录\"按钮，生成的笔录文字将显示在这里...")
        self.transcript_edit.setMinimumHeight(120)
        output_layout.addWidget(self.transcript_edit)
        
        # 操作按钮
        btn_layout = QHBoxLayout()
        self.generate_btn = QPushButton("生成笔录")
        self.copy_btn = QPushButton("一键复制笔录")
        self.export_btn = QPushButton("导出Excel")
        self.clear_all_btn = QPushButton("批量清空流水")
        
        self.generate_btn.clicked.connect(self.generate_transcript_requested.emit)
        self.copy_btn.clicked.connect(self.copy_transcript_requested.emit)
        self.export_btn.clicked.connect(self.export_excel_requested.emit)
        self.clear_all_btn.clicked.connect(self.clear_records_requested.emit)
        
        btn_layout.addWidget(self.generate_btn)
        btn_layout.addWidget(self.copy_btn)
        btn_layout.addWidget(self.export_btn)
        btn_layout.addStretch()
        btn_layout.addWidget(self.clear_all_btn)
        
        output_layout.addLayout(btn_layout)
        layout.addLayout(output_layout)
    
    def _setup_shortcuts(self):
        QShortcut(QKeySequence("Ctrl+N"), self, activated=self.new_case_requested.emit)
        QShortcut(QKeySequence("Ctrl+O"), self, activated=self.open_case_requested.emit)
        QShortcut(QKeySequence("Ctrl+S"), self, activated=self.save_case_requested.emit)
        QShortcut(QKeySequence("Ctrl+Shift+S"), self, activated=self.save_as_case_requested.emit)
    
    def _on_edit_record(self, row: int):
        """表格双击编辑，由controller处理"""
        # controller会连接这个信号
        pass
    
    # === 案件名称操作 ===
    def get_case_name(self) -> str:
        return self.case_name_edit.text().strip()
    
    def set_case_name(self, name: str):
        self.case_name_edit.setText(name)
        self.setWindowTitle(f"执法笔录流水辅助生成系统 - {name}" if name else "执法笔录流水辅助生成系统")
    
    # === 笔录操作 ===
    def set_transcript(self, text: str):
        self.transcript_edit.setPlainText(text)
    
    def get_transcript(self) -> str:
        return self.transcript_edit.toPlainText()
    
    def copy_transcript_to_clipboard(self):
        text = self.get_transcript()
        if text:
            QApplication.clipboard().setText(text)
            return True
        return False
    
    # === 对话框 ===
    def show_info(self, title: str, message: str):
        QMessageBox.information(self, title, message)
    
    def show_warning(self, title: str, message: str):
        QMessageBox.warning(self, title, message)
    
    def show_error(self, title: str, message: str):
        QMessageBox.critical(self, title, message)
    
    def confirm(self, title: str, message: str) -> bool:
        reply = QMessageBox.question(self, title, message,
                                     QMessageBox.Yes | QMessageBox.No,
                                     QMessageBox.No)
        return reply == QMessageBox.Yes
    
    def ask_save_path(self, default_name: str = "") -> str:
        path, _ = QFileDialog.getSaveFileName(
            self, "保存案件", default_name or "未命名案件.json",
            "JSON文件 (*.json)"
        )
        return path
    
    def ask_open_path(self) -> str:
        path, _ = QFileDialog.getOpenFileName(
            self, "打开案件", "",
            "JSON文件 (*.json)"
        )
        return path
    
    def ask_export_excel_path(self, default_name: str = "流水清单.xlsx") -> str:
        path, _ = QFileDialog.getSaveFileName(
            self, "导出Excel", default_name,
            "Excel文件 (*.xlsx)"
        )
        return path
