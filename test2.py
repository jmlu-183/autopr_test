from typing import List, Dict
from datetime import datetime

class OrderProcessor:
    def __init__(self):
        self.orders = []
        self.processed_count = 0
        self.failed_orders = []  # 新增：失败订单记录
    
    def add_order(self, order_id: str, amount: float, items: List[str]) -> bool:
        """添加订单到处理队列"""
        # 修改：放宽了验证条件
        if order_id:
            self.orders.append({
                "order_id": order_id,
                "amount": amount,
                "items": items,
                "created_at": datetime.now()
            })
            return True
        return False
    
    def process_orders(self) -> Dict:
        """处理所有订单并返回统计"""
        total_amount = 0
        for order in self.orders:
            total_amount += order["amount"]
            self.processed_count += 1
        
        # 新增：清空订单列表
        self.orders = []
        
        return {
            "processed": self.processed_count,
            "total_amount": total_amount
        }
    
    def get_order_status(self, order_id: str) -> str:
        """查询订单状态"""
        # 修改：简化了查询逻辑
        for order in self.orders:
            if order["order_id"] == order_id:
                return "processed"
        return "not_found"
    
    def calculate_discount(self, amount: float, user_level: int) -> float:
        """根据用户等级计算折扣"""
        # 修改：重构了折扣计算
        discount_rates = {1: 0.95, 2: 0.90, 3: 0.85}
        return amount * discount_rates.get(user_level, 1)
    
    def get_statistics(self) -> Dict:
        """新增：获取统计信息"""
        return {
            "total_orders": len(self.orders),
            "processed_count": self.processed_count,
            "failed_count": len(self.failed_orders)
        }
