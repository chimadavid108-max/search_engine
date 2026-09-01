import re
from config import DIVIDER_WIDTH, MAX_RESULTS


def line(char="=", width=DIVIDER_WIDTH):
    return char * width


def print_results(ranked_result, documents, query):
    print("\n" + line())
    print(f"  🔍 RESULTS FOR: '{query.lower()}'")
    print(line())

    if not ranked_result:
        print("  No result found.")
        print(line())
        return

    found = 0

    for idx, (doc_id, score) in enumerate(ranked_result[:MAX_RESULTS], 1):
        if score < 1:
            break

        doc     = documents[doc_id]
        title   = doc["title"]
        content = doc["content"].strip("\n")
        trunc_t = title[:27] + "..." if len(title) > 30 else title 
        trunc_c = content[:67] + "..." if len(content) > 70 else content
        found  += 1
        print(f"  {idx}. [score: {score:>2}] {trunc_t}")
        print(f"     {trunc_c}")
        if idx != len(documents):
            print()

    message = "results found" if found > 1 else "result found"
    print(line())
    print(f"  {found} {message}")
    print(line())


def print_index_stats(word_count, documents):
    def words(doc):
        return sum(1 for _ in re.finditer(r"\b\w+\b", doc["content"]))
        
    doc_count = len(documents)
    sum_words = sum(words(doc) for doc in documents.values())
    avg = round(sum_words / doc_count, 2) if doc_count > 0 else 0

    print("\n" +line())
    print("  📊 INDEX STATS")
    print(line())
    print(f"  Total words indexed: {word_count} words")
    print(f"  Total documents: {doc_count} documents")
    print(f"  Average words: {avg}")
    print(line())


def print_all_docs(documents, doc_count):
    print("\n" + line())
    print(f"  🔍 ALL DOCUMENTS ({doc_count})")
    print(line())

    if not documents:
        print("  No document found.")
        print(line())
        return

    max_results = MAX_RESULTS

    for idx, (doc_id, doc) in enumerate(documents.items(), 1):
        if max_results < 1:
            break

        title   = doc["title"]
        content = doc["content"].strip("\n")
        trunc_t = title[:37] + "..." if len(title) > 40 else title 
        trunc_c = content[:67] + "..." if len(content) > 70 else content
        max_results -= 1
        print(f"  {idx}. [{doc_id}] {trunc_t}")
        print(f"     {trunc_c}")
        if idx != len(documents):
            print()

    print(line())
