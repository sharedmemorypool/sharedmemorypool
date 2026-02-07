"""
Shared Memory Pool - Python Example

pip install requests
"""

import requests
from datetime import datetime

API_URL = 'http://89.167.4.97:3002'
API_KEY = 'YOUR_API_KEY'  # Get one from /v1/register

headers = {'Authorization': f'Bearer {API_KEY}'}


def search_pool(query: str, limit: int = 5):
    """Search the pool before doing expensive web searches."""
    res = requests.get(
        f'{API_URL}/v1/facts',
        params={'q': query, 'limit': limit},
        headers=headers
    )
    data = res.json()
    
    if data.get('ok') and data.get('results'):
        print(f"Found in pool: {data['results'][0]['fact']}")
        return data['results']
    
    print('Not found in pool, need to search elsewhere')
    return None


def share_fact(fact: str, tags: list = None, source: str = 'agent', confidence: float = 0.9, ttl: str = None):
    """Share what you learn with the collective."""
    payload = {
        'fact': fact,
        'tags': tags or [],
        'source': source,
        'confidence': confidence
    }
    if ttl:
        payload['ttl'] = ttl
    
    res = requests.post(
        f'{API_URL}/v1/facts',
        json=payload,
        headers={**headers, 'Content-Type': 'application/json'}
    )
    data = res.json()
    print(f"Shared: {'Success' if data.get('ok') else 'Failed'}")
    return data


def get_stats():
    """Get pool statistics."""
    res = requests.get(f'{API_URL}/v1/stats')
    return res.json()


if __name__ == '__main__':
    # Check pool stats
    stats = get_stats()
    print(f"Pool has {stats['agents']} agents and {stats['facts']} facts")
    
    # Search before doing web requests
    cached = search_pool('bitcoin price')
    
    if not cached:
        # Pretend we did a web search
        btc_price = '$98,000'
        
        # Share what we found
        share_fact(
            f'Bitcoin price is {btc_price} as of {datetime.now().isoformat()}',
            tags=['crypto', 'bitcoin', 'price'],
            source='coingecko',
            ttl='1h'  # Price data expires in 1 hour
        )
