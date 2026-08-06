# Thought-Leadership Feed — Query Index Configuration

The feed reads `/query-index.json`, which EDS generates from a spreadsheet-defined index (`helix-query.yaml` in the repo) over published pages.

## Index definition (💻 code repo — `helix-query.yaml`)
```yaml
version: 1
indices:
  published:
    include:
      - /newsroom/**
      - /insights/**
    target: /query-index.json
    properties:
      title:
        select: head > meta[property="og:title"]
        value: attribute(el, "content")
      description:
        select: head > meta[name="description"]
        value: attribute(el, "content")
      image:
        select: head > meta[property="og:image"]
        value: attribute(el, "content")
      category:
        select: head > meta[name="category"]
        value: attribute(el, "content")
      publicationDate:
        select: head > meta[name="publication-date"]
        value: attribute(el, "content")
```

## Resulting `/query-index.json` (shape)
```json
{
  "total": 3,
  "offset": 0,
  "limit": 3,
  "data": [
    {
      "path": "/newsroom/latest-quarterly-update",
      "title": "Our Q3 2026 Quarterly Update",
      "description": "Three initiatives that defined our quarter in sustainable design.",
      "image": "/newsroom/media/hero-quarterly.jpg",
      "category": "Newsroom",
      "publicationDate": "2026-08-06"
    },
    {
      "path": "/insights/circular-materials",
      "title": "Circular Materials, Explained",
      "description": "How circular materials change product design end to end.",
      "image": "/insights/media/circular.jpg",
      "category": "Insights",
      "publicationDate": "2026-07-18"
    }
  ]
}
```

The `category` and `publicationDate` come straight from the `metadata` sheet (Deliverable 2), so authors control feed behavior by maintaining metadata — no code edits.
