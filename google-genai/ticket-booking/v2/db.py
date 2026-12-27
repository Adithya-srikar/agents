import json
from pathlib import Path

DATA = Path(__file__).parent/"data"

def load(collection):
    text = (DATA/ f"{collection}.json").read_text(encoding="utf-8")
    return json.loads(text)

def find(collection, query):
    results = []
    for doc in load(collection):
        if all(doc.get(key) == value for key, value in query.items()):
            results.append(doc)
    return results

def insert_one(collection, doc):
    docs = load(collection)
    docs.append(doc)
    (DATA / f"{collection}.json").write_text(json.dumps(docs, indent=2), encoding="utf-8")

def update_one(collection, query, changes):
    docs = load(collection)
    for doc in docs:
        if all(doc.get(key) == value for key, value in query.items()):
            doc.update(changes)
            (DATA / f"{collection}.json").write_text(json.dumps(docs, indent=2), encoding="utf-8")
            return True
    return False

if __name__ == "__main__":
    for show in find("shows", {"movie": "Interstellar", "city": "Hyderabad"}):
        print(show["_id"], show["theatre"], show["time"])