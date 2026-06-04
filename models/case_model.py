"""
案件数据模型
"""
from dataclasses import dataclass, field
from typing import List
from .record_model import RecordModel


@dataclass
class CaseModel:
    """案件数据"""
    case_name: str = ""                        # 案件名称
    records: List[RecordModel] = field(default_factory=list)  # 流水记录列表
    file_path: str = ""                        # 保存的文件路径（非序列化字段）
    
    def to_dict(self) -> dict:
        return {
            "case_name": self.case_name,
            "records": [r.to_dict() for r in self.records]
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'CaseModel':
        records = [RecordModel.from_dict(r) for r in data.get("records", [])]
        return cls(
            case_name=data.get("case_name", ""),
            records=records
        )
    
    def add_record(self, record: RecordModel) -> None:
        self.records.append(record)
    
    def update_record(self, index: int, record: RecordModel) -> None:
        if 0 <= index < len(self.records):
            self.records[index] = record
    
    def delete_record(self, index: int) -> None:
        if 0 <= index < len(self.records):
            del self.records[index]
    
    def clear_records(self) -> None:
        self.records.clear()
    
    def get_record(self, index: int) -> RecordModel:
        return self.records[index]
    
    @property
    def record_count(self) -> int:
        return len(self.records)
