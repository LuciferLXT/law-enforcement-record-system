"""
笔录生成服务
"""
from datetime import datetime
from typing import List
from models.record_model import RecordModel


class TranscriptService:
    """笔录文字生成服务"""
    
    @staticmethod
    def format_datetime(date_str: str) -> str:
        """将日期字符串格式化为 YYYY年MM月DD日HH时MM分SS秒"""
        try:
            # 尝试多种格式
            for fmt in ["%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d", "%Y/%m/%d %H:%M:%S", "%Y/%m/%d %H:%M", "%Y/%m/%d"]:
                try:
                    dt = datetime.strptime(date_str.strip(), fmt)
                    return dt.strftime("%Y年%m月%d日%H时%M分%S秒")
                except ValueError:
                    continue
            # 如果都失败，原样返回
            return date_str
        except Exception:
            return date_str
    
    @staticmethod
    def format_amount(amount: float) -> str:
        """格式化金额，保留完整精度"""
        # 去掉末尾的0，但保留小数部分
        if amount == int(amount):
            return f"{int(amount)}"
        else:
            return f"{amount}"
    
    @classmethod
    def generate_single_record(cls, index: int, record: RecordModel) -> str:
        """生成单条流水笔录"""
        dt_str = cls.format_datetime(record.date)
        amount_str = cls.format_amount(record.amount)
        
        # 判断是否有交易对手方信息
        has_counterparty = (record.counterparty_name and record.counterparty_name.strip() != "") or \
                           (record.counterparty_account and record.counterparty_account.strip() != "")
        
        # 机构字段处理（为空则不显示括号）
        payer_org_part = f"（{record.payer_org}）" if record.payer_org else ""
        
        if has_counterparty:
            # 标准格式
            counterparty_name = record.counterparty_name if record.counterparty_name else ""
            counterparty_account = record.counterparty_account if record.counterparty_account else ""
            counterparty_org_part = f"（{record.counterparty_org}）" if record.counterparty_org else ""
            return f"第{index}笔：{dt_str}通过 {record.payer_name} {record.payer_account}{payer_org_part} 转账给 {counterparty_name} {counterparty_account}{counterparty_org_part} {amount_str}元。"
        else:
            # 特殊格式（无交易对手方，以交易单号为准）
            trade_no = record.trade_no if record.trade_no else ""
            return f"第{index}笔：{dt_str}通过 {record.payer_name} {record.payer_account}{payer_org_part}转账，交易单号{trade_no}完成转账{amount_str}元。"
    
    @classmethod
    def generate_transcript(cls, records: List[RecordModel]) -> str:
        """生成完整笔录"""
        if not records:
            return ""
        
        lines = []
        for i, record in enumerate(records, start=1):
            lines.append(cls.generate_single_record(i, record))
        
        return "\n".join(lines)
