from typing import List, Dict
from datetime import datetime

class OrderProcessor:
    def __init__(self):
        self.orders = []
        self.processed_count = 0
    
    def add_order(self, order_id: str, amount: float, items: List[str]) -> bool:
        """添加订单到处理队列"""
        if order_id and amount > 0:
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
        
        return {
            "processed": self.processed_count,
            "total_amount": total_amount
        }
    
    def get_order_status(self, order_id: str) -> str:
        """查询订单状态"""
        for order in self.orders:
            if order["order_id"] == order_id:
                return "processed" if self.processed_count > 0 else "pending"
        return "not_found"
    
    def calculate_discount(self, amount: float, user_level: int) -> float:
        """根据用户等级计算折扣"""
        if user_level == 1:
            return amount * 0.95
        elif user_level == 2:
            return amount * 0.90
        elif user_level == 3:
            return amount * 0.85
        return amount
