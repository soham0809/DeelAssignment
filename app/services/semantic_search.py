from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

def count_tokens(text):
    return len(model.tokenizer.encode(text))

def search_similar_transactions(query, transactions_df, top_k=10):
    query_embedding = model.encode([query])[0]
    query_tokens = count_tokens(query)
    
    results = []
    total_tokens = query_tokens
    
    for _, txn in transactions_df.iterrows():
        desc = str(txn['description'])
        txn_embedding = model.encode([desc])[0]
        total_tokens += count_tokens(desc)
        
        similarity = cosine_similarity(
            [query_embedding], 
            [txn_embedding]
        )[0][0]
        
        results.append({
            'id': txn['id'],
            'embedding': txn_embedding.tolist(),
            'similarity': float(similarity)
        })
    
    results.sort(key=lambda x: x['similarity'], reverse=True)
    return results[:top_k], total_tokens
