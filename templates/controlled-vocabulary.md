# Controlled Vocabulary
People, Plants, and Palestine

Version 1.0

## Purpose

The controlled vocabulary supports consistent description
and subject-based discovery across the digital garden.
It allows researchers to identify relationships between
resources that may otherwise be situated within different
thematic pages, disciplines, or resource types.

The vocabulary is maintained in
`templates/controlled-vocabulary.yaml`, which serves as
the authoritative source of approved terms, subject
groupings, and preferred display labels.

The vocabulary is provisional and will develop alongside
the collection.

## Relationship to thematic organization

Each resource is assigned to one thematic page through
its `themeAnnotations` metadata.

Subject tags provide additional access points that allow
resources to be discovered across thematic boundaries.

A resource may be assigned multiple subject tags without
being formally listed under multiple thematic pages.
Contextual links, backlinks, and the graph provide further
opportunities for associative browsing.

## Vocabulary structure

The vocabulary is organized into the following groupings:

- Knowledge and Knowledge Transmission
- Agriculture and Food Systems
- Plants and Ecology
- Cultural Heritage and Memory
- Diaspora and Displacement
- Land and Political Ecology
- Collections and Information Practices
- Plant Names
- Geographic Coverage
- Resource Types

These groupings are navigational aids rather than rigid
hierarchical classifications. Their purpose is to make
the vocabulary easier to browse.

## Assigning terms

### Subject relevance

Assign terms that reflect substantive aspects of a
resource's content, purpose, or context.

Avoid assigning terms solely because they are mentioned
in passing.

Aim for approximately four to eight substantive subject
terms per resource, in addition to relevant geographic
and resource type terms. This is a guideline rather than
a fixed requirement.

### Specificity

Use the most specific appropriate term available.

Broader and narrower terms may both be assigned where
they provide meaningfully different access points.

Avoid unnecessary duplication of closely related terms.

### Resource types

Assign the broad resource type and, where appropriate,
a more specific format or organizational type.

For example, a short film may be assigned both
`multimedia` and `short-film`.

### Geographic coverage

Assign geographic terms according to the substantive
geographic focus of the resource rather than simply
the location of its publisher or holding institution.

Multiple geographic terms may be assigned where relevant.

Distinguish historical geographic descriptions from
contemporary political and administrative boundaries
where this distinction is meaningful.

### Plant names

Use plant names as access points when a resource
substantively addresses a particular plant or group
of plants.

Recognize that vernacular plant names may refer to
multiple species and may vary between communities,
regions, and languages.

Do not assume that a vernacular name corresponds to
a single scientific taxon without sufficient evidence.

### Knowledge systems and cultural context

Assign terms such as `traditional-knowledge`,
`indigenous-knowledge`, and `community-knowledge`
with attention to the language, context, and
self-description of the resource and its contributors.

These terms are not interchangeable.

Avoid imposing terminology that misrepresents the
knowledge practices or identities of communities.

## Formatting conventions

- Use lowercase letters.
- Separate words with hyphens.
- Use approved preferred terms.
- Do not include hashtags in YAML metadata.
- Avoid duplicate spelling variants.
- Use preferred display labels for capitalization,
  punctuation, and transliteration where appropriate.

Example:

```yaml
tags:
  - multimedia
  - short-film
  - sumac
  - wild-plants
  - knowledge-transmission
  - land
```

## Introducing new terms

When an existing term does not adequately describe
a resource:

1. Review the existing controlled vocabulary.
2. Determine whether an existing term is sufficient.
3. Consider the proposed term's meaning and scope.
4. Identify its appropriate vocabulary grouping.
5. Add the approved term to the YAML vocabulary.
6. Add a preferred display label if required.
7. Assign the term to relevant resources.
8. Record significant vocabulary changes.

New terms should respond to the needs of the collection
and its users rather than being introduced automatically
from every new resource.

## Vocabulary maintenance

Review the vocabulary periodically as the collection
develops.

Review should consider:

- Unused or redundant terms.
- Inconsistent term assignment.
- Emerging research areas.
- Changes in terminology and community preferences.
- Alternative names and multilingual access points.
- Opportunities to improve subject relationships.

Terms should not be removed or renamed without reviewing
their existing use across resource records.

## Public subject index

The Browse by Subject page is generated automatically
from resource metadata and the controlled vocabulary.

Only terms assigned to at least one resource are
displayed. Resource counts are calculated automatically.

The complete vocabulary remains available in the
project repository, including terms that have not yet
been assigned.

## Change log

### Version 1.0

Initial vocabulary established for the prototype of
People, Plants, and Palestine.
