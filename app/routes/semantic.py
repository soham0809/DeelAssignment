from fastapi import APIRouter
from pydantic import BaseModel
from app.data_loader import load_transactions
from app.services.semantic_search import search_similar_transactions

router = APIRouter()

class SearchQuery(BaseModel):
    query: str
    top_k: int = 10

@router.post("/semantic-search")
def semantic_search(search: SearchQuery):
    transactions_df = load_transactions()
    results, total_tokens = search_similar_transactions(
        search.query, 
        transactions_df, 
        search.top_k
    )
    
    return {
        "transactions": [{"id": r["id"], "embedding": r["embedding"]} for r in results],
        "total_number_of_tokens_used": total_tokens
    }
