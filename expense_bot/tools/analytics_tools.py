from typing import Dict
from .storage import load_db

def total_expenses() -> Dict:
    db = load_db()
    
    total = sum(t["amount"] for t in db["transactions"] if t["amount"] < 0)
    
    return {
        "status": "success",
        "total_expenses": total
    }
