from fastapi import APIRouter, HTTPException
from app.data_loader import load_transactions, load_users
from app.services.matcher import match_users_to_transaction

router = APIRouter()

@router.get("/match/{transaction_id}")
def match_transaction(transaction_id: str):
    transactions_df = load_transactions()
    users_df = load_users()
    
    txn = transactions_df[transactions_df['id'] == transaction_id]
    
    if txn.empty:
        raise HTTPException(status_code=404, detail="Transaction not found")
    
    description = txn.iloc[0]['description']
    matches = match_users_to_transaction(description, users_df)
    
    return {
        "users": matches,
        "total_number_of_matches": len(matches)
    }
