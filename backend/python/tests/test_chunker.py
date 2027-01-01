"""
Unit tests for PDF section hierarchy detection, cross-page continuation,
metadata accuracy, and deterministic chunk IDs (no database required).
"""

from app.rag.chunker import chunk_pages, parse_document_sections
from app.rag.retriever import detect_projects, detect_sections


SAMPLE_PAGES = [
    {
        "page_number": 1,
        "text": (
            "Pranav Sharma | Personal Knowledge Base v1.4\n"
            "Page 1\n"
            "PRANAV SHARMA\n"
            "Version 1.4 | Updated 31 December 2026\n"
            "Grounding principle\n"
            "Use only documented facts."
        ),
    },
    {
        "page_number": 2,
        "text": (
            "Pranav Sharma | Personal Knowledge Base v1.4\n"
            "Page 2\n"
            "1. Professional Profile\n"
            "Name: Pranav Sharma\n"
            "2. Education\n"
            "SRMU B.Tech CSE.\n"
            "3. Skills and Technical Interests\n"
            "Python and Node.js.\n"
            "4. Projects\n"
            "4.1 Pranav AI — Personal Portfolio Intelligence Assistant\n"
            "Architecture overview."
        ),
    },
    {
        "page_number": 3,
        "text": (
            "Pranav Sharma | Personal Knowledge Base v1.4\n"
            "Page 3\n"
            "Continuation of Pranav AI implementation details."
        ),
    },
    {
        "page_number": 4,
        "text": (
            "Pranav Sharma | Personal Knowledge Base v1.4\n"
            "Page 4\n"
            "4. Projects (continued)\n"
            "4.2 Inkloom AI — CodeNexus 2026 Team Project\n"
            "Python Data Science & ML microservice and NLP microservice.\n"
            "4.3 TerraTrends — Earth and Climate Analytics\n"
            "NASA datasets with OLS and Mann-Kendall analysis."
        ),
    },
    {
        "page_number": 5,
        "text": (
            "Pranav Sharma | Personal Knowledge Base v1.4\n"
            "Page 5\n"
            "4. Projects (continued)\n"
            "4.4 Flyvora — Airfare Price Index\n"
            "Smart India Hackathon 2026 prototype.\n"
            "1. Personal Node.js implementation\n"
            "GitHub: https://github.com/PranavUI3/Flyvora\n"
            "Node.js and Express REST APIs.\n"
            "2. Collaborative Python implementation\n"
            "GitHub: https://github.com/vanshmodanwal01/Flyvora\n"
            "Python/Django backend.\n"
            "5. Achievements, Events, and Learning\n"
            "NASA Space Apps Challenge 2026.\n"
            "End of Knowledge Base — Version 1.4"
        ),
    },
]


def test_hierarchy_and_cross_page_continuation():
    sections = parse_document_sections(SAMPLE_PAGES)
    titles = [s["section"] for s in sections]

    assert "4. Projects (continued)" not in titles
    assert "4. Projects" not in titles  # empty parent heading should not emit a chunk
    assert titles.count("General") == 1  # only page 1 cover metadata

    pranav_ai = next(s for s in sections if s["section"].startswith("4.1 Pranav AI"))
    assert pranav_ai["page_number"] == 2
    assert pranav_ai["page_numbers"] == [2, 3]
    assert "Continuation of Pranav AI" in pranav_ai["text"]

    inkloom = next(s for s in sections if s["section"].startswith("4.2 Inkloom AI"))
    terratrends = next(s for s in sections if s["section"].startswith("4.3 TerraTrends"))
    assert inkloom["major_section"] == "4. Projects"
    assert terratrends["major_section"] == "4. Projects"
    assert inkloom["parent_section"] == inkloom["section"]
    assert terratrends["parent_section"] == terratrends["section"]

    flyvora_intro = next(s for s in sections if s["section"].startswith("4.4 Flyvora"))
    flyvora_node = next(s for s in sections if s["section"] == "1. Personal Node.js implementation")
    flyvora_py = next(s for s in sections if s["section"] == "2. Collaborative Python implementation")

    assert flyvora_node["parent_section"] == flyvora_intro["section"]
    assert flyvora_py["parent_section"] == flyvora_intro["section"]
    assert flyvora_node["major_section"] == "4. Projects"
    assert flyvora_py["major_section"] == "4. Projects"

    achievements = next(s for s in sections if s["section"].startswith("5. Achievements"))
    assert achievements["parent_section"] == achievements["section"]
    assert "End of Knowledge Base" not in achievements["text"]


def test_deterministic_unique_chunk_ids_and_headers():
    chunks_a = chunk_pages(SAMPLE_PAGES, document_name="Test-KB")
    chunks_b = chunk_pages(SAMPLE_PAGES, document_name="Test-KB")

    ids_a = [c["chunk_id"] for c in chunks_a]
    ids_b = [c["chunk_id"] for c in chunks_b]

    assert ids_a == ids_b
    assert len(ids_a) == len(set(ids_a))

    flyvora_node = next(
        c for c in chunks_a if c["metadata"]["section"] == "1. Personal Node.js implementation"
    )
    assert flyvora_node["text"].startswith(
        "4.4 Flyvora — Airfare Price Index\n1. Personal Node.js implementation\n"
    )
    assert flyvora_node["metadata"]["parent_section"] == "4.4 Flyvora — Airfare Price Index"


def test_detect_projects_and_sections():
    assert detect_sections("What is TerraTrends?") == ["terratrends"]
    assert detect_sections("What did Pranav build in Inkloom AI?") == ["inkloom_ai"]
    assert detect_sections("What is the difference between the two Flyvora versions?") == ["flyvora"]
    assert detect_sections("Compare TerraTrends and Flyvora") == ["terratrends", "flyvora"]
    assert detect_sections("What is Pranav's education?") == []

    flyvora_cfg = detect_projects("Flyvora backend")[0]
    assert flyvora_cfg["min_score"] == 0.30


def main():
    test_hierarchy_and_cross_page_continuation()
    test_deterministic_unique_chunk_ids_and_headers()
    test_detect_projects_and_sections()
    print("ALL CHUNKER UNIT TESTS PASSED!")


if __name__ == "__main__":
    main()
