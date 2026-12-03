from pathlib import Path
import yaml
import re

# Repository paths
ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
RESOURCES = CONTENT / "resources"

# Approved thematic pages
THEMES = [
    "Palestinian Ethnoecologies",
    "Diasporic Initiatives",
    "Traditional Knowledge",
    "Seed Stewardship",
    "Cultural Heritage and Memory",
    "Land and Place",
    "Botanical Collections and Archives",
]

# Resource categories and display order
RESOURCE_TYPES = {
    "publication": "Publications",
    "initiative": "Organizations and Initiatives",
    "collection": "Collections and Repositories",
    "multimedia": "Multimedia and Cultural Resources",
}

START = "<!-- AUTO-RESOURCES-START -->"
END = "<!-- AUTO-RESOURCES-END -->"


def read_metadata(path):
    """Extract YAML frontmatter from a Markdown file."""
    text = path.read_text(encoding="utf-8-sig").lstrip()
    match = re.match(
        r"\A---\s*\n(.*?)\n---\s*(?:\n|$)",
        text,
        re.DOTALL
    )

    if not match:
        raise ValueError(f"Missing frontmatter: {path.name}")

    metadata = yaml.safe_load(match.group(1))

    if not isinstance(metadata, dict):
        raise ValueError(f"Invalid metadata: {path.name}")

    return metadata


def collect_resources():
    """Collect resources and their thematic annotations."""
    listings = {
        theme: {kind: [] for kind in RESOURCE_TYPES}
        for theme in THEMES
    }

    for path in sorted(RESOURCES.rglob("*.md")):
        metadata = read_metadata(path)

        title = metadata.get("title") or path.stem
        kind = metadata.get("resourceType")
        annotations = metadata.get("themeAnnotations")

        if kind not in RESOURCE_TYPES:
            raise ValueError(
                f"Missing or invalid resourceType: {path.name}"
            )

        if not isinstance(annotations, dict):
            raise ValueError(
                f"Missing themeAnnotations: {path.name}"
            )

        target = path.relative_to(CONTENT).with_suffix("").as_posix()
        assigned = False

        for theme, annotation in annotations.items():

            if theme not in THEMES:
                raise ValueError(
                    f"Unknown theme '{theme}' in {path.name}"
                )

            if annotation is None or annotation == "":
                continue

            if not isinstance(annotation, str):
                raise ValueError(
                    f"Invalid annotation in {path.name}: {theme}"
                )

            if not annotation.strip():
                continue

            listings[theme][kind].append({
                "title": str(title),
                "target": target,
                "annotation": annotation.strip(),
            })

            assigned = True

        if not assigned:
            raise ValueError(
                f"No thematic annotations: {path.name}"
            )

    return listings


def generate_listing(groups):
    """Generate grouped Markdown resource listings."""
    lines = []

    for kind, heading in RESOURCE_TYPES.items():

        resources = sorted(
            groups[kind],
            key=lambda item: item["title"].casefold()
        )

        if not resources:
            continue

        lines.append(f"### {heading}")
        lines.append("")

        for resource in resources:
            title = resource["title"]
            target = resource["target"]
            annotation = resource["annotation"]

            lines.append(
                f"**[[{target}|{title}]]**"
            )
            lines.append("")
            lines.append(annotation)
            lines.append("")

    if not lines:
        lines.append(
            "*This part of the garden is still growing.*"
        )

    return "\n".join(lines).strip()


def update_theme_pages(listings):
    """Replace content between the automation markers."""
    updates = []

    for theme in THEMES:
        path = CONTENT / f"{theme}.md"
        text = path.read_text(encoding="utf-8")

        if (
            text.count(START) != 1
            or text.count(END) != 1
            or text.index(START) > text.index(END)
        ):
            raise ValueError(
                f"Invalid automation markers: {path.name}"
            )

        before, remaining = text.split(START, 1)
        _, after = remaining.split(END, 1)

        generated = generate_listing(listings[theme])

        updated = (
            before
            + START
            + "\n\n"
            + generated
            + "\n\n"
            + END
            + after
        )

        updates.append((path, updated))

    # Write only after all seven pages have been validated.
    for path, updated in updates:
        path.write_text(updated, encoding="utf-8")
        print(f"Updated: {path.name}")


if __name__ == "__main__":
    listings = collect_resources()
    update_theme_pages(listings)
    print("Thematic resource listings generated successfully.")
