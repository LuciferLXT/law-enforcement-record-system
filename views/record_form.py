"""
流水录入表单视图
"""
from PySide6.QtWidgets import (
    QWidget, QFormLayout, QLineEdit, QDoubleSpinBox,
    QDateTimeEdit, QHBoxLayout, QPushButton, QGroupBox, QVBoxLayout
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QKeyEvent
from models.record_model import RecordModel


class RecordForm(QWidget):
    """流水录入/编辑表单"""
    
    save_requested = Signal()      # 保存/新增请求
    update_requested = Signal()    # 更新请求
    cancel_requested = Signal()    # 取消编辑请求
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._editing_index = -1
        self._setup_ui()
    
    def _setup_ui(self):
        main_layout = QVBoxLayout(self)
        
        group = QGroupBox("流水录入")
        layout = QFormLayout(group)
        
        # 交易时间
        self.date_edit = QDateTimeEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setDisplayFormat("yyyy-MM-dd HH:mm:ss")
        self.date_edit.setDateTime(self.date_edit.dateTime().currentDateTime())
        layout.addRow("交易时间 *", self.date_edit)
        
        # 交易方名称
        self.payer_name_edit = QLineEdit()
        self.payer_name_edit.setPlaceholderText("请输入交易方名称")
        layout.addRow("交易方名称 *", self.payer_name_edit)
        
        # 交易方账号
        self.payer_account_edit = QLineEdit()
        self.payer_account_edit.setPlaceholderText("请输入交易方账号")
        layout.addRow("交易方账号 *", self.payer_account_edit)
        
        # 交易方机构
        self.payer_org_edit = QLineEdit()
        self.payer_org_edit.setPlaceholderText("请输入交易方机构")
        layout.addRow("交易方机构 *", self.payer_org_edit)
        
        # 交易对手方名称
        self.counterparty_name_edit = QLineEdit()
        self.counterparty_name_edit.setPlaceholderText("请输入交易对手方名称")
        layout.addRow("交易对手方名称", self.counterparty_name_edit)
        
        # 交易对手方账号
        self.counterparty_account_edit = QLineEdit()
        self.counterparty_account_edit.setPlaceholderText("请输入交易对手方账号")
        layout.addRow("交易对手方账号", self.counterparty_account_edit)
        
        # 交易对手方机构
        self.counterparty_org_edit = QLineEdit()
        self.counterparty_org_edit.setPlaceholderText("请输入交易对手方机构")
        layout.addRow("交易对手方机构", self.counterparty_org_edit)
        
        # 金额
        self.amount_spin = QDoubleSpinBox()
        self.amount_spin.setDecimals(2)
        self.amount_spin.setMaximum(999999999999.99)
        self.amount_spin.setMinimum(0.01)
        self.amount_spin.setValue(0.01)
        self.amount_spin.setSingleStep(100)
        layout.addRow("金额 *", self.amount_spin)
        
        # 交易单号
        self.trade_no_edit = QLineEdit()
        self.trade_no_edit.setPlaceholderText("请输入交易单号（交易对手方为空时必填）")
        layout.addRow("交易单号", self.trade_no_edit)
        
        # 按钮区域
        btn_layout = QHBoxLayout()
        self.save_btn = QPushButton("新增流水")
        self.update_btn = QPushButton("更新流水")
        self.cancel_btn = QPushButton("取消编辑")
        self.clear_btn = QPushButton("清空表单")
        
        self.save_btn.clicked.connect(self.save_requested.emit)
        self.update_btn.clicked.connect(self.update_requested.emit)
        self.cancel_btn.clicked.connect(self._on_cancel)
        self.clear_btn.clicked.connect(self.clear_form)
        
        btn_layout.addWidget(self.save_btn)
        btn_layout.addWidget(self.update_btn)
        btn_layout.addWidget(self.cancel_btn)
        btn_layout.addWidget(self.clear_btn)
        
        layout.addRow(btn_layout)
        main_layout.addWidget(group)
        
        self._update_button_state()
    
    def get_record(self) -> RecordModel:
        """获取表单数据"""
        return RecordModel(
            date=self.date_edit.dateTime().toString("yyyy-MM-dd HH:mm:ss"),
            payer_name=self.payer_name_edit.text().strip(),
            payer_account=self.payer_account_edit.text().strip(),
            payer_org=self.payer_org_edit.text().strip(),
            counterparty_name=self.counterparty_name_edit.text().strip(),
            counterparty_account=self.counterparty_account_edit.text().strip(),
            counterparty_org=self.counterparty_org_edit.text().strip(),
            amount=self.amount_spin.value(),
            trade_no=self.trade_no_edit.text().strip()
        )
    
    def set_record(self, record: RecordModel):
        """填充表单数据（用于编辑）"""
        from PySide6.QtCore import QDateTime
        dt = QDateTime.fromString(record.date, "yyyy-MM-dd HH:mm:ss")
        if dt.isValid():
            self.date_edit.setDateTime(dt)
        else:
            # 尝试其他格式
            dt = QDateTime.fromString(record.date, "yyyy-MM-dd HH:mm")
            if dt.isValid():
                self.date_edit.setDateTime(dt)
            else:
                dt = QDateTime.fromString(record.date, "yyyy-MM-dd")
                if dt.isValid():
                    self.date_edit.setDateTime(dt)
        
        self.payer_name_edit.setText(record.payer_name)
        self.payer_account_edit.setText(record.payer_account)
        self.payer_org_edit.setText(record.payer_org)
        self.counterparty_name_edit.setText(record.counterparty_name)
        self.counterparty_account_edit.setText(record.counterparty_account)
        self.counterparty_org_edit.setText(record.counterparty_org)
        self.amount_spin.setValue(record.amount)
        self.trade_no_edit.setText(record.trade_no)
    
    def clear_form(self):
        """清空表单"""
        from PySide6.QtCore import QDateTime
        self.date_edit.setDateTime(QDateTime.currentDateTime())
        self.payer_name_edit.clear()
        self.payer_account_edit.clear()
        self.payer_org_edit.clear()
        self.counterparty_name_edit.clear()
        self.counterparty_account_edit.clear()
        self.counterparty_org_edit.clear()
        self.amount_spin.setValue(0.01)
        self.trade_no_edit.clear()
        self._editing_index = -1
        self._update_button_state()
    
    def start_edit(self, index: int):
        """开始编辑模式"""
        self._editing_index = index
        self._update_button_state()
    
    def is_editing(self) -> bool:
        """是否处于编辑模式"""
        return self._editing_index >= 0
    
    def get_editing_index(self) -> int:
        """获取当前编辑的索引"""
        return self._editing_index
    
    def _on_cancel(self):
        self.clear_form()
        self.cancel_requested.emit()
    
    def _update_button_state(self):
        """更新按钮状态"""
        editing = self.is_editing()
        self.save_btn.setVisible(not editing)
        self.update_btn.setVisible(editing)
        self.cancel_btn.setVisible(editing)
    
    def keyPressEvent(self, event: QKeyEvent):
        if event.key() == Qt.Key_Return and event.modifiers() == Qt.ControlModifier:
            if self.is_editing():
                self.update_requested.emit()
            else:
                self.save_requested.emit()
        else:
            super().keyPressEvent(event)
