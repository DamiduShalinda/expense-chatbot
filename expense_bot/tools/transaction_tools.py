from typing import Dict
from .storage import load_db, save_db

def add_transaction(account_id: int, amount: float, category: str) -> Dict:
    db = load_db()
    
    # Validate account
    account = next((a for a in db["accounts"] if a["id"] == account_id), None)
    if account is None:
        return {"status": "error", "error_message": "Account not found"}

    transaction = {
        "id": len(db["transactions"]) + 1,
        "account_id": account_id,
        "amount": amount,
        "category": category,
    }

    # Update account balance
    account["balance"] += amount

    db["transactions"].append(transaction)
    save_db(db)

    return {"status": "success", "transaction": transaction}
