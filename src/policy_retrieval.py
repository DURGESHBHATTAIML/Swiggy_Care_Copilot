from pathlib import Path
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parent.parent
POLICY_FILE = ROOT / "data" / "raw" / "policies.md"
REPORT_FILE = ROOT / "docs" / "policy_retrieval_report.md"


def load_policy_sections():
    if not POLICY_FILE.exists():
        raise FileNotFoundError(
            f"Policy file missing: {POLICY_FILE}"
        )

    text = POLICY_FILE.read_text(encoding="utf-8")
    lines = text.splitlines()

    sections = []
    current_title = "Introduction"
    current_lines = []
    start_line = 1

    def save_section():
        content = "\n".join(current_lines).strip()
        if content:
            sections.append({
                "title": current_title,
                "text": content,
                "source": "data/raw/policies.md",
                "line": start_line
            })

    for number, line in enumerate(lines, start=1):
        if re.match(r"^#{1,6}\s+", line):
            save_section()
            current_title = line.lstrip("#").strip()
            current_lines = []
            start_line = number
        else:
            current_lines.append(line)

    save_section()

    if not sections:
        raise ValueError("Policy document contains no usable text")

    return sections


class PolicyRetriever:
    def __init__(self):
        self.sections = load_policy_sections()

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )

        self.documents = [
            section["title"] + " " + section["text"]
            for section in self.sections
        ]

        self.matrix = self.vectorizer.fit_transform(
            self.documents
        )

    def search(self, question, top_k=3):
        if not question.strip():
            return []

        question_vector = self.vectorizer.transform(
            [question]
        )

        scores = cosine_similarity(
            question_vector,
            self.matrix
        )[0]

        ranked = scores.argsort()[::-1]

        results = []

        for index in ranked[:top_k]:
            score = float(scores[index])

            if score <= 0.20:
                continue

            section = self.sections[index]

            results.append({
                "title": section["title"],
                "text": section["text"],
                "source": section["source"],
                "line": section["line"],
                "score": score
            })

        return results


def answer_policy_question(question, retriever):
    results = retriever.search(question)

    if not results:
        return (
            "No relevant policy passage was found. "
            "The question requires manual review."
        )

    best = results[0]

    return (
        f"Question: {question}\n\n"
        f"Relevant policy: {best['title']}\n\n"
        f"Policy passage:\n{best['text']}\n\n"
        f"Source: {best['source']}\n"
        f"Starting line: {best['line']}\n"
        f"Similarity score: {best['score']:.4f}"
    )


def main():
    retriever = PolicyRetriever()

    questions = [
        "What is the refund policy for missing items?",
        "What happens when food delivery is late?",
        "What is the policy for payment problems?"
    ]

    report = [
        "# Part D: Policy Retrieval Report",
        "",
        "## Approach",
        "",
        "TF-IDF vectorization and cosine similarity.",
        "Policy passages are retrieved from data/raw/policies.md.",
        "No new policy rules are generated.",
        "Similarity scores measure text similarity, not factual correctness.",
        "",
        "## Retrieval examples",
        ""
    ]

    for question in questions:
        result = answer_policy_question(
            question,
            retriever
        )

        print("\n" + "=" * 50)
        print(result)
        report.append(result)
        report.append("\n---\n")

    report.append(
        "## Limitations\n\n"
        "Retrieval uses lexical similarity. "
        "Relevant passages may be missed, and retrieved "
        "passages must be checked against the question. "
        "This is not a generative language model."
    )

    REPORT_FILE.parent.mkdir(exist_ok=True)

    REPORT_FILE.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\nPART D RETRIEVAL COMPLETED")
    print("Policy sections loaded:", len(retriever.sections))
    print("Report saved:", REPORT_FILE)


if __name__ == "__main__":
    main()