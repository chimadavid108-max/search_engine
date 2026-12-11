import time
from config import APP_NAME
from exceptions import DocumentNotFoundError
from core.document_store import DocumentStore
from core.index import SearchIndex
from ui.display import line, print_results, print_index_stats, print_all_docs


def run(data):
    print(line())
    print(f"  🔍 {APP_NAME.upper()}")
    print(line())

    if not data:
        print("  ❌ No document found.")
        return

    doc_store = DocumentStore()
    s_index = SearchIndex()

    for doc_id, title, content in data:
        try:
            doc_store.add_document(doc_id, title, content)
        except ValueError as e:
            print(f"  ⚠️ Skipped '{doc_id}': {e}")

    documents = doc_store.all_documents()
    docs_count = doc_store.documents_count()

    start = time.perf_counter()
    s_index.build_index(documents)
    elapsed = time.perf_counter() - start

    print(f"  Indexed {docs_count} documents in {elapsed:.6f}s\n")
    print(line())

    while True:
        try:
            print("\n  1. 🔍 Search (all words must match)")
            print("  2. 🔎 Search (any word matches)")
            print("  3. 📊 Index stats")
            print("  4. 📄 View all documents")
            print("  0. 👋 Exit")
            print(line())

            choice = input("  Choose: ").strip()

            if choice in ("1", "2"):
                query = input("  Query: ").strip()
                doc_ids = (
                    s_index.search(query)
                    if choice == "1"
                    else s_index.search_any(query)
                )
                ranked = s_index.rank_results(doc_ids, query, documents)
                print_results(ranked, documents, query)

            elif choice == "3":
                print_index_stats(s_index.word_count(), documents)

            elif choice == "4":
                print_all_docs(documents, docs_count)

            elif choice == "0":
                print("  👋 Goodbye.")
                break

            else:
                print("  ❌ Invalid choice.")

        except (ValueError, DocumentNotFoundError) as e:
            print(f"  ❌ {e}")
