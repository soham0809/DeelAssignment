import pandas as pd
from rapidfuzz import fuzz, process
import re

def extract_names_from_description(description):
    if pd.isna(description):
        return []
    
    common_patterns = [
        r'From\s+([A-Za-z\s\.]+?)\s+for',
        r'Payment from\s+([A-Za-z\s\.]+?)\s+for',
        r'Transfer from\s+([A-Za-z\s\.]+?)\s+for',
        r'Received from\s+([A-Za-z\s\.]+?)\s+for',
    ]
    
    for pattern in common_patterns:
        match = re.search(pattern, description, re.IGNORECASE)
        if match:
            return [match.group(1).strip()]
    return []

def normalize_name(name):
    if pd.isna(name):
        return ""
    name = re.sub(r'[^\w\s]', ' ', str(name))
    name = re.sub(r'\s+', ' ', name)
    return name.strip().lower()

def match_users_to_transaction(transaction_desc, users_df, threshold=60):
    extracted_names = extract_names_from_description(transaction_desc)
    
    if not extracted_names:
        return []
    
    results = []
    search_name = normalize_name(extracted_names[0])
    
    for _, user in users_df.iterrows():
        user_name = normalize_name(user['name'])
        
        if not user_name:
            continue
        
        ratio = fuzz.ratio(search_name, user_name)
        partial_ratio = fuzz.partial_ratio(search_name, user_name)
        token_sort_ratio = fuzz.token_sort_ratio(search_name, user_name)
        
        match_metric = max(ratio, partial_ratio, token_sort_ratio)
        
        if match_metric >= threshold:
            results.append({
                'id': user['id'],
                'match_metric': round(match_metric, 2)
            })
    
    results.sort(key=lambda x: x['match_metric'], reverse=True)
    return results
