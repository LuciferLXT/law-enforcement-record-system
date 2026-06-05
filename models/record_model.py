"""
流水记录数据模型
"""
from dataclasses import dataclass, asdict, field
from typing import Optional, Tuple


@dataclass
class RecordModel:
    """单笔流水记录"""
    date: str = ""                    # 交易时间 (YYYY-MM-DD HH:MM:SS)
    payer_name: str = ""              # 交易方名称
    payer_account: str = ""           # 交易方账号
    payer_org: str = ""               # 交易方机构
    counterparty_name: str = ""       # 交易对手方名称
    counterparty_account: str = ""    # 交易对手方账号
    counterparty_org: str = ""        # 交易对手方机构
    amount: float = 0.0               # 金额
    trade_no: str = ""                # 交易单号
    
    def to_dict(self) -> dict:
        return asdict(self)
    
    @classmethod
    def from_dict(cls, data: dict) -> 'RecordModel':
        return cls(**data)
    
    def validate(self) -> Tuple[bool, str]:
        """校验数据合法性，返回 (是否通过, 错误信息)"""
        if not self.date or self.date.strip() == "":
            return False, "交易时间不能为空"
        
        if not self.payer_name or self.payer_name.strip() == "":
            return False, "交易方名称不能为空"
        
        if not self.payer_account or self.payer_account.strip() == "":
            return False, "交易方账号不能为空"
        
        if not self.payer_org or self.payer_org.strip() == "":
            return False, "交易方机构不能为空"
        
        if self.amount <= 0:
            return False, "金额必须大于0"
        
        # 校验规则：若交易对手方名称为空且交易对手方账号为空，则交易单号必须填写
        counterparty_empty = (not self.counterparty_name or self.counterparty_name.strip() == "") and \
                             (not self.counterparty_account or self.counterparty_account.strip() == "")
        if counterparty_empty and (not self.trade_no or self.trade_no.strip() == ""):
            return False, "交易对手方信息为空时，交易单号必须填写"
        
        return True, ""
