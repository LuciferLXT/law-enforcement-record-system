"""
Excel导出服务
"""
import os
from typing import List
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, numbers
from models.record_model import RecordModel


class ExcelService:
    """Excel导出服务"""
    
    HEADERS = [
        "序号", "时间", "交易方名称", "交易方账号", "交易方机构",
        "交易对手方名称", "交易对手方账号", "交易对手方机构", "金额", "交易单号"
    ]
    
    @classmethod
    def export_records(cls, records: List[RecordModel], output_path: str) -> bool:
        """导出流水记录到Excel"""
        try:
            wb = Workbook()
            ws = wb.active
            ws.title = "流水清单"
            
            # 写入表头
            for col_idx, header in enumerate(cls.HEADERS, start=1):
                cell = ws.cell(row=1, column=col_idx, value=header)
                cell.font = Font(bold=True)
                cell.alignment = Alignment(horizontal='center', vertical='center')
            
            # 写入数据
            thin_border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
            
            for row_idx, record in enumerate(records, start=2):
                data_row = [
                    row_idx - 1,                    # 序号
                    record.date,                    # 时间
                    record.payer_name,              # 交易方名称
                    record.payer_account,           # 交易方账号
                    record.payer_org,               # 交易方机构
                    record.counterparty_name,       # 交易对手方名称
                    record.counterparty_account,    # 交易对手方账号
                    record.counterparty_org,        # 交易对手方机构
                    record.amount,                  # 金额
                    record.trade_no                 # 交易单号
                ]
                
                for col_idx, value in enumerate(data_row, start=1):
                    cell = ws.cell(row=row_idx, column=col_idx, value=value)
                    cell.border = thin_border
                    cell.alignment = Alignment(horizontal='center', vertical='center')
                    
                    # 金额列完整保留，设置为数字格式
                    if col_idx == 9:
                        cell.number_format = '0.00'
            
            # 自动列宽
            for col in ws.columns:
                max_length = 0
                column = col[0].column_letter
                for cell in col:
                    try:
                        if cell.value:
                            cell_length = len(str(cell.value))
                            if cell_length > max_length:
                                max_length = cell_length
                    except:
                        pass
                adjusted_width = min(max_length + 4, 50)
                ws.column_dimensions[column].width = adjusted_width
            
            wb.save(output_path)
            return True
        except Exception as e:
            print(f"导出Excel失败: {e}")
            return False
