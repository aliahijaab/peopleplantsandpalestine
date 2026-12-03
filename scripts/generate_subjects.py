from pathlib import Path
from collections import Counter
from urllib.parse import quote
import re
import yaml

# File locations
ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
RESOURCES = CONTENT / "resources"
VOCABULARY = ROOT / "templates" / "controlled-vocabulary.yaml"
SUBJECT_PAGE = CONTENT / "Browse by Subject.md"

# Website path
TAG_BASE = "/peopleplantsandpalestine/tags/"

# Automation markers
START = "<!-- AUTO-SUBJECTS-START -->"
END = "<!-- AUTO-SUBJECTS-END -->"


def read_metadata(path):
    """Read YAML frontmatter from a resource file."""

    text = path.read_text(encoding="utf-8-sig").lstrip()

    match = re.match(
        r"\A---\s*\n(.*?)\n---\s*(?:\n|$)",
        text,
        re.DOTALL
    )

    if not match:
        raise ValueError(
            f"Missing frontmatter: {path.name}"
        )

    metadata = yaml.safe_load(match.group(1))

    if not isinstance(metadata, dict):
        raise ValueError(
            f"Invalid metadata: {path.name}"
        )

    return metadata


def load_vocabulary():
    """Load approved terms and preferred display labels."""

    data = yaml.safe_load(
        VOCABULARY.read_text(encoding="utf-8-sig")
    )

    groups = data.get("groups", {})
    labels = data.get("labels", {})

    if not isinstance(groups, dict) or not groups:
        raise ValueError("Invalid vocabulary groups")

    if not isinstance(labels, dict):
        raise ValueError("Invalid vocabulary labels")

    approved = set()

    for group, terms in groups.items():

        if not isinstance(terms, list):
            raise ValueError(
                f"Invalid vocabulary group: {group}"
            )

        for term in terms:

            if not isinstance(term, str) or not term.strip():
                raise ValueError(
                    f"Invalid term in group: {group}"
                )

            if term in approved:
                raise ValueError(
                    f"Duplicate vocabulary term: {term}"
                )

            approved.add(term)

    return groups, labels, approved


def collect_tags(approved):
    """Count resource tags and identify unapproved terms."""

    counts = Counter()
    unknown = {}

    resource_files = sorted(RESOURCES.rglob("*.md"))

    if not resource_files:
        raise ValueError("No resource files found")

    for path in resource_files:

        metadata = read_metadata(path)
        tags = metadata.get("tags", [])

        if not isinstance(tags, list):
            raise ValueError(
                f"Invalid tags in {path.name}"
            )

        # Count each term only once per resource.
        resource_tags = set()

        for tag in tags:

            if not isinstance(tag, str):
                raise ValueError(
                    f"Invalid tag in {path.name}"
                )

            tag = tag.strip()

            if not tag:
                continue

            resource_tags.add(tag)

            if tag not in approved:
                unknown.setdefault(tag, []).append(
                    path.name
                )

        counts.update(resource_tags)

    # Report unapproved terms without stopping deployment.
    for tag, files in sorted(unknown.items()):

        print(
            f"::warning::Unapproved tag '{tag}' "
            f"in {', '.join(files)}"
        )

    return counts


def display_label(term, labels):
    """Convert a tag into a readable display label."""

    if term in labels:
        return labels[term]

    return term.replace("-", " ").capitalize()


def generate_subject_index(groups, labels, counts):
    """Generate grouped Markdown links to active subjects."""

    lines = []

    for group, terms in groups.items():

        active_terms = [
            term for term in terms
            if counts[term] > 0
        ]

        # Skip groups that have no assigned terms.
        if not active_terms:
            continue

        active_terms.sort(
            key=lambda term:
            display_label(term, labels).casefold()
        )

        lines.append(f"## {group}")
        lines.append("")

        for term in active_terms:

            label = display_label(term, labels)
            count = counts[term]
            url = TAG_BASE + quote(term, safe="-")

            lines.append(
                f"- [{label}]({url}) ({count})"
            )

        lines.append("")

    if not lines:
        lines.append(
            "*The subject index is still growing.*"
        )

    return "\n".join(lines).strip()


def update_subject_page(generated):
    """Replace content between the automation markers."""

    text = SUBJECT_PAGE.read_text(
        encoding="utf-8-sig"
    )

    if (
        text.count(START) != 1
        or text.count(END) != 1
        or text.index(START) > text.index(END)
    ):
        raise ValueError(
            "Invalid automation markers in Browse by Subject.md"
        )

    before, remaining = text.split(START, 1)
    _, after = remaining.split(END, 1)

    updated = (
        before
        + START
        + "\n\n"
        + generated
        + "\n\n"
        + END
        + after
    )

    SUBJECT_PAGE.write_text(
        updated,
        encoding="utf-8"
    )


if __name__ == "__main__":

    groups, labels, approved = load_vocabulary()

    counts = collect_tags(approved)

    generated = generate_subject_index(
        groups,
        labels,
        counts
    )

    update_subject_page(generated)

    active_count = sum(
        1 for term in approved
        if counts[term] > 0
    )

    print(
        f"Subject index generated successfully "
        f"with {active_count} active vocabulary terms."
    )
