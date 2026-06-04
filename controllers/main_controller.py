"""
主控制器
"""
import os
from PySide6.QtWidgets import QApplication
from models.case_model import CaseModel
from models.record_model import RecordModel
from services.case_service import CaseService
from services.transcript_service import TranscriptService
from services.excel_service import ExcelService
from views.main_window import MainWindow


class MainController:
    """主控制器，协调视图与模型/服务"""
    
    def __init__(self):
        self.case = CaseModel()
        self.view = MainWindow()
        self._bind_signals()
        self._refresh_ui()
    
    def _bind_signals(self):
        """绑定视图信号到控制器方法"""
        # 案件管理
        self.view.new_case_requested.connect(self.on_new_case)
        self.view.open_case_requested.connect(self.on_open_case)
        self.view.save_case_requested.connect(self.on_save_case)
        self.view.save_as_case_requested.connect(self.on_save_as_case)
        
        # 流水操作
        self.view.add_record_requested.connect(self.on_add_record)
        self.view.update_record_requested.connect(self.on_update_record)
        self.view.record_table.record_double_clicked.connect(self.on_edit_record)
        self.view.record_table.record_delete_requested.connect(self.on_delete_record)
        self.view.clear_records_requested.connect(self.on_clear_records)
        
        # 输出操作
        self.view.generate_transcript_requested.connect(self.on_generate_transcript)
        self.view.copy_transcript_requested.connect(self.on_copy_transcript)
        self.view.export_excel_requested.connect(self.on_export_excel)
    
    def show(self):
        self.view.show()
    
    def _refresh_ui(self):
        """刷新UI显示"""
        self.view.set_case_name(self.case.case_name)
        self.view.record_table.set_records(self.case.records)
        self.view.record_form.clear_form()
    
    def _has_unsaved_changes(self) -> bool:
        """检查是否有未保存的更改（简化处理，实际可对比文件内容）"""
        return True
    
    # === 案件管理 ===
    def on_new_case(self):
        if self.case.records and self.case.file_path:
            if not self.view.confirm("新建案件", "当前案件未保存，是否继续新建？"):
                return
        
        self.case = CaseService.new_case()
        self._refresh_ui()
        self.view.show_info("新建案件", "已创建新案件，请填写案件名称和流水信息。")
    
    def on_open_case(self):
        path = self.view.ask_open_path()
        if not path:
            return
        
        loaded = CaseService.load_case(path)
        if loaded:
            self.case = loaded
            self._refresh_ui()
            self.view.show_info("打开案件", f"成功打开案件：{self.case.case_name}")
        else:
            self.view.show_error("打开失败", "无法读取案件文件，请检查文件格式。")
    
    def on_save_case(self):
        if not self.case.file_path:
            self.on_save_as_case()
            return
        
        self.case.case_name = self.view.get_case_name()
        if CaseService.save_case(self.case, self.case.file_path):
            self.view.show_info("保存成功", f"案件已保存到：{self.case.file_path}")
        else:
            self.view.show_error("保存失败", "无法保存案件文件。")
    
    def on_save_as_case(self):
        default_name = f"{self.view.get_case_name() or '未命名案件'}.json"
        path = self.view.ask_save_path(default_name)
        if not path:
            return
        
        self.case.case_name = self.view.get_case_name()
        if CaseService.save_case(self.case, path):
            self.view.show_info("保存成功", f"案件已保存到：{path}")
        else:
            self.view.show_error("保存失败", "无法保存案件文件。")
    
    # === 流水管理 ===
    def on_add_record(self):
        record = self.view.record_form.get_record()
        valid, msg = record.validate()
        if not valid:
            self.view.show_warning("数据校验失败", msg)
            return
        
        self.case.add_record(record)
        self.view.record_table.set_records(self.case.records)
        self.view.record_form.clear_form()
        self.view.show_info("新增成功", "流水记录已添加。")
    
    def on_edit_record(self, row: int):
        if row < 0 or row >= len(self.case.records):
            return
        
        record = self.case.get_record(row)
        self.view.record_form.set_record(record)
        self.view.record_form.start_edit(row)
    
    def on_update_record(self):
        index = self.view.record_form.get_editing_index()
        if index < 0 or index >= len(self.case.records):
            return
        
        record = self.view.record_form.get_record()
        valid, msg = record.validate()
        if not valid:
            self.view.show_warning("数据校验失败", msg)
            return
        
        self.case.update_record(index, record)
        self.view.record_table.set_records(self.case.records)
        self.view.record_form.clear_form()
        self.view.show_info("更新成功", "流水记录已更新。")
    
    def on_delete_record(self):
        row = self.view.record_table.get_selected_row()
        if row < 0:
            self.view.show_warning("未选择", "请先选中要删除的流水记录。")
            return
        
        if not self.view.confirm("确认删除", f"确定要删除第 {row + 1} 条流水记录吗？"):
            return
        
        self.case.delete_record(row)
        self.view.record_table.set_records(self.case.records)
        self.view.record_form.clear_form()
    
    def on_clear_records(self):
        if not self.case.records:
            self.view.show_info("提示", "当前没有流水记录。")
            return
        
        if not self.view.confirm("确认清空", "确定要清空所有流水记录吗？此操作不可撤销。"):
            return
        
        self.case.clear_records()
        self.view.record_table.set_records(self.case.records)
        self.view.record_form.clear_form()
        self.view.show_info("清空成功", "所有流水记录已清空。")
    
    # === 输出操作 ===
    def on_generate_transcript(self):
        if not self.case.records:
            self.view.show_warning("无数据", "当前没有流水记录，无法生成笔录。")
            return
        
        transcript = TranscriptService.generate_transcript(self.case.records)
        self.view.set_transcript(transcript)
        self.view.show_info("生成成功", "笔录已生成，您可以复制或导出。")
    
    def on_copy_transcript(self):
        if self.view.copy_transcript_to_clipboard():
            self.view.show_info("复制成功", "笔录内容已复制到剪贴板。")
        else:
            self.view.show_warning("无内容", "没有可复制的笔录内容，请先生成笔录。")
    
    def on_export_excel(self):
        if not self.case.records:
            self.view.show_warning("无数据", "当前没有流水记录，无法导出Excel。")
            return
        
        path = self.view.ask_export_excel_path()
        if not path:
            return
        
        if ExcelService.export_records(self.case.records, path):
            self.view.show_info("导出成功", f"Excel已导出到：{path}")
        else:
            self.view.show_error("导出失败", "无法导出Excel文件。")
