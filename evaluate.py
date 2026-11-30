"""Run a small, transparent retrieval smoke evaluation on the bundled corpus."""
from app.main import engine

CASES = [
    ("How are API tokens stored securely?", "DOC-002"),
    ("What are the rules for personal data retention?", "DOC-003"),
    ("What should be checked before a release?", "DOC-005"),
    ("How should frontend pages be accessible?", "DOC-004"),
]

if __name__ == "__main__":
    hits = 0
    for question, expected in CASES:
        results = engine.search(question, limit=3)
        found = any(doc["id"] == expected for doc in results)
        hits += int(found)
        print(f"{'PASS' if found else 'FAIL'} | expected={expected} | retrieved={[d['id'] for d in results]}")
    print(f"Recall@3 on bundled smoke set: {hits}/{len(CASES)} ({hits/len(CASES):.0%})")
