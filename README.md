
# 🔍 Mini Search Engine

A CLI search engine built from scratch in Python using an **inverted index** — the same core data structure that powers Google, Elasticsearch, and every real search engine. Index a collection of documents once, then search them instantly regardless of collection size.

---

## ✨ Features

- 🔍 **AND search** — find documents containing *all* query words
- 🔎 **OR search** — find documents containing *any* query word
- 📊 **Ranked results** — matches sorted by relevance score (word frequency)
- 📄 **Document browser** — view all indexed documents
- 📈 **Index stats** — total words indexed, document count, average words per document
- ⚡ **Instant lookups** — O(1) word lookup after a one-time O(n) index build
- 🚫 **Stop word filtering** — common words ("the", "a", "is") excluded automatically

---

## 🛠️ Tech Stack

- Python 3.10+
- `re` — tokenization via regex
- `collections.defaultdict` — building the inverted index
- No external dependencies

---

## 📁 Project Structure

```
search_engine/
├── main.py              ← entry point + sample documents
├── config.py             ← constants and stop words
├── exceptions.py         ← custom exceptions
├── core/
│   ├── document_store.py ← stores raw documents
│   └── index.py           ← the inverted index — tokenizing, building, searching, ranking
└── ui/
    ├── display.py         ← all print/display functions
    └── cli.py             ← menu loop and user interaction
```

---

## 📖 How It Works — The Inverted Index

Instead of scanning every document on every search (O(n) per search), the engine builds a dictionary **once** that maps each word directly to the documents containing it:

```python
# Slow — scan every document every search
documents = {"doc1": "the cat sat", "doc2": "the dog ran"}
# search("cat") → must read doc1 AND doc2 every time — O(n)

# Fast — inverted index, built once
index = {
    "cat": {"doc1"},
    "sat": {"doc1"},
    "dog": {"doc2"},
    "ran": {"doc2"},
}
# search("cat") → index["cat"] → {"doc1"} — O(1)
```

Building the index costs O(n) — done once, at startup. Every search after that is O(1) per word, using Python set operations:
- **AND search** → set intersection (`set_a & set_b`)
- **OR search** → set union (`set_a | set_b`)

---

## 🚀 Getting Started

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/search-engine.git
cd search-engine
```

**2. Run the app**
```bash
python main.py
```

No external dependencies to install — pure Python standard library.

---

## 🖥️ Usage

```
==================================================
  🔍 MINI SEARCH ENGINE
==================================================
  Indexed 8 documents in 0.000412s

  1. 🔍 Search (all words must match)
  2. 🔎 Search (any word matches)
  3. 📊 Index stats
  4. 📄 View all documents
  0. 👋 Exit
==================================================
  Choose: 1
  Query: python decorator

==================================================
  🔍 RESULTS FOR: 'python decorator'
==================================================
  1. [score:  5] Understanding Decorators
     Decorators wrap functions to add behavior. Python decorator...

  2. [score:  2] Advanced Python Tips
     This article covers python tricks including decorator patterns...
==================================================
  2 results found
==================================================
```

---

## 📚 What I Learned

- Building an inverted index — the core data structure behind real search engines
- Why set operations (`intersection`, `union`) beat linear list scanning at scale
- The practical difference between O(n) and O(1) lookups, applied to a real project
- Tokenization with regex word boundaries (`\b\w+\b`)
- Ranking results by relevance rather than just returning matches
- Separating storage (`DocumentStore`) from search logic (`SearchIndex`) — single responsibility

---

## 📄 License

MIT License — free to use and modify.
