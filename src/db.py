from pymongo import MongoClient

def get_db_client(mongo_uri):
    if not mongo_uri:
        # fallback to local mongo for dev (not recommended in prod)
        mongo_uri = "mongodb+srv://vinee0247:Vineeth8247@pythonproject.insxkbc.mongodb.net/?appName=pythonproject"
    client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
    # quick check
    client.admin.command('ping')
    return client
