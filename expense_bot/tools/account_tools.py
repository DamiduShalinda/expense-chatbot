from typing import Dict
from .storage import load_db, save_db

def create_account(name: str, balance: float) -> Dict:
    db = load_db()
    
    account = {
        "id": len(db["accounts"]) + 1,
        "name": name,
        "balance": balance
    }
    
    db["accounts"].append(account)
    save_db(db)
    
    return {"status": "success", "account": account}


def list_accounts() -> Dict:
    db = load_db()
    return {"status": "success", "accounts": db["accounts"]}
