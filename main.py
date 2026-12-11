from ui.cli import run

SAMPLE_DOCS = [
    (
        "doc1",
        "Understanding Decorators",
        "Decorators wrap functions to add behavior. Python decorator syntax uses the @ symbol. A decorator takes a function and returns a function.",
    ),
    (
        "doc2",
        "Introduction to Generators",
        "Generators use yield to produce values lazily. Unlike a list, a generator does not store all values in memory at once.",
    ),
    (
        "doc3",
        "Advanced Python Tips",
        "This article covers python tricks including decorator patterns, generator expressions, and context managers for clean code.",
    ),
    (
        "doc4",
        "Web Scraping Basics",
        "Web scraping extracts data from websites using requests and BeautifulSoup. Always respect robots.txt when scraping.",
    ),
    (
        "doc5",
        "Building REST APIs",
        "REST APIs use HTTP methods like GET and POST. FastAPI makes building APIs in python fast and simple.",
    ),
    (
        "doc6",
        "Context Managers Explained",
        "A context manager handles setup and teardown automatically using the with statement. You can build one using enter and exit methods.",
    ),
    (
        "doc7",
        "Binary Search Algorithm",
        "Binary search finds a target in a sorted list in logarithmic time by repeatedly halving the search space.",
    ),
    (
        "doc8",
        "Iterators and Iterables",
        "An iterable produces an iterator. An iterator implements next and remembers its position between calls.",
    ),
]

if __name__ == "__main__":
    run(SAMPLE_DOCS)
