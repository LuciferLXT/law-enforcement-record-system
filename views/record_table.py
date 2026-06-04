"""
流水记录表格视图
"""
from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem,
    QAbstractItemView, QHeaderView, QMenu
)
from PySide6.QtCore import Qt, Signal
from typing import List
from models.record_model import RecordModel


class RecordTable(QWidget):
    """流水记录表格"""
    
    record_selected = Signal(int)  # 选中记录索引
    record_double_clicked = Signal(int)  # 双击记录索引
    record_delete_requested = Signal(int)  # 删除记录请求
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._setup_ui()
    
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        self.table = QTableWidget()
        self.table.setColumnCount(10)
        self.table.setHorizontalHeaderLabels([
            "序号", "交易时间", "交易方名称", "交易方账号", "交易方机构",
            "交易对手方名称", "交易对手方账号", "交易对手方机构", "金额", "交易单号"
        ])
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setAlternatingRowColors(True)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setContextMenuPolicy(Qt.CustomContextMenu)
        self.table.customContextMenuRequested.connect(self._show_context_menu)
        self.table.itemSelectionChanged.connect(self._on_selection_changed)
        self.table.itemDoubleClicked.connect(self._on_double_clicked)
        
        layout.addWidget(self.table)
    
    def set_records(self, records: List[RecordModel]):
        """设置表格数据"""
        self.table.setRowCount(len(records))
        for i, record in enumerate(records):
            self.table.setItem(i, 0, QTableWidgetItem(str(i + 1)))
            self.table.setItem(i, 1, QTableWidgetItem(record.date))
            self.table.setItem(i, 2, QTableWidgetItem(record.payer_name))
            self.table.setItem(i, 3, QTableWidgetItem(record.payer_account))
            self.table.setItem(i, 4, QTableWidgetItem(record.payer_org))
            self.table.setItem(i, 5, QTableWidgetItem(record.counterparty_name))
            self.table.setItem(i, 6, QTableWidgetItem(record.counterparty_account))
            self.table.setItem(i, 7, QTableWidgetItem(record.counterparty_org))
            self.table.setItem(i, 8, QTableWidgetItem(str(record.amount)))
            self.table.setItem(i, 9, QTableWidgetItem(record.trade_no))
    
    def get_selected_row(self) -> int:
        """获取当前选中行，-1表示未选中"""
        selected = self.table.selectedIndexes()
        if selected:
            return selected[0].row()
        return -1
    
    def clear_selection(self):
        """清除选择"""
        self.table.clearSelection()
    
    def _on_selection_changed(self):
        row = self.get_selected_row()
        if row >= 0:
            self.record_selected.emit(row)
    
    def _on_double_clicked(self, item):
        row = item.row()
        self.record_double_clicked.emit(row)
    
    def _show_context_menu(self, position):
        row = self.table.indexAt(position).row()
        if row < 0:
            return
        menu = QMenu(self)
        edit_action = menu.addAction("编辑")
        delete_action = menu.addAction("删除")
        
        action = menu.exec(self.table.viewport().mapToGlobal(position))
        if action == edit_action:
            self.record_double_clicked.emit(row)
        elif action == delete_action:
            self.record_delete_requested.emit(row)
