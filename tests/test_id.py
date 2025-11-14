import json
from app import app

def test_index():
    client = app.test_client()
    r = client.get('/')
    assert r.status_code == 200

def test_add_and_list(monkeypatch):
    # monkeypatch DB to avoid real Mongo during unit tests
    class DummyClient:
        def __init__(self): self.store=[]
        def __getitem__(self, name): 
            return self
        def insert_one(self, doc): self.store.append(doc)
        def find(self, *args, **kwargs): return iter(self.store)
        def close(self): pass
        admin = type('X', (), {'command': lambda *a, **k: True})

    monkeypatch.setattr('src.db.MongoClient', lambda uri, serverSelectionTimeoutMS: DummyClient())
    client = app.test_client()
    r = client.post('/api/items', json={'name': 'alpha'})
    assert r.status_code == 201
    r = client.get('/api/items')
    assert r.status_code == 200
