"""
案件文件读写服务
"""
import json
import os
from typing import Optional
from models.case_model import CaseModel


class CaseService:
    """案件数据读写服务"""
    
    @staticmethod
    def new_case(case_name: str = "") -> CaseModel:
        """创建新案件"""
        return CaseModel(case_name=case_name)
    
    @staticmethod
    def save_case(case: CaseModel, file_path: str) -> bool:
        """保存案件到JSON文件"""
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(case.to_dict(), f, ensure_ascii=False, indent=2)
            case.file_path = file_path
            return True
        except Exception as e:
            print(f"保存案件失败: {e}")
            return False
    
    @staticmethod
    def load_case(file_path: str) -> Optional[CaseModel]:
        """从JSON文件加载案件"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            case = CaseModel.from_dict(data)
            case.file_path = file_path
            return case
        except Exception as e:
            print(f"加载案件失败: {e}")
            return None
    
    @staticmethod
    def get_case_name_from_path(file_path: str) -> str:
        """从文件路径提取案件名称"""
        base = os.path.basename(file_path)
        name, _ = os.path.splitext(base)
        return name
