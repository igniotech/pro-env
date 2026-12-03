---
name: diagram-style
description: Apply the preferred visual style when creating or editing Mermaid diagrams.
---
## Preferred visual style

Use a polished, structured Mermaid flowchart style with a dark canvas, muted dark subgraph containers, pastel-colored nodes, and smooth connectors. The overall appearance should feel cohesive, readable, and professionally designed rather than like a default Mermaid diagram.

### Theme and layout
- Use Mermaid's `dark` theme.
- Configure flowcharts with `curve: basis`, `nodeSpacing: 35`, and `rankSpacing: 55` as starting defaults.
- Prefer `flowchart TB` for workflows with distinct stages; use `LR` inside subgraphs when it improves readability.
- Organize complex diagrams into meaningful, titled subgraphs with subtle dark backgrounds and muted borders.
- Maintain visual hierarchy and balanced spacing. Avoid unnecessarily long edges, tangled crossings, and overcrowded regions.

### Node styling
- Use rounded rectangles for entry points and important terminal states, e.g. `(["HTTP Client"])`.
- Use standard rectangles for actions and processes, and diamonds for decisions.
- Define reusable `classDef` styles and assign classes consistently by semantic role:
  - **Entry points:** pale blue fill, blue border, dark blue text.
  - **Processes and services:** pale green fill, green border, dark green text.
  - **Decisions:** pale purple fill, purple border, dark purple text.
  - **Responses and ordinary outcomes:** light gray fill, gray border, dark gray text.
  - **Warnings and error outcomes:** pale pink fill, pink border, dark burgundy text.
  - **Databases and persistent storage:** pale amber fill, amber border, dark brown text.
- Use approximately 2px borders for important entry points and database nodes; use normal-weight borders for other nodes.
- Keep the palette restrained and consistent. Do not assign arbitrary colors to individual nodes when a semantic class is appropriate.

### Connectors and labels
- Prefer smooth, curved connectors using the configured `basis` curve.
- Use solid arrows for normal control flow or dependencies and dashed arrows for secondary, exceptional, or indirect relationships.
- Label decision branches and non-obvious relationships concisely.
- Keep edge labels readable and use Mermaid-compatible syntax, quoting labels where appropriate.
- Avoid decorative connections that do not represent evidence-supported relationships.

### Typography and node content
- Use concise, descriptive labels with line breaks to separate an operation from its details.
- Include file paths, API endpoints, responsibilities, constraints, and important limits when relevant to the diagram's purpose.
- Use HTML line breaks (`<br/>`) sparingly to create readable multi-line labels.
- Prefer meaningful descriptions over unexplained abbreviations, but avoid paragraphs inside nodes.

### Quality bar
- Prioritize readability, semantic color consistency, and clear grouping over visual complexity.
- Use a consistent visual language across diagrams in the project.
- Preserve factual accuracy: visual polish must never introduce unsupported components, relationships, steps, or behavior.
- Ensure Mermaid syntax is compatible with the project's renderer. Quote node labels containing special characters such as `{id}` when needed, and prefer established Mermaid syntax for labeled dashed edges.
- Treat the following configuration as the default starting point, adapting it when the diagram's structure requires it:

```yaml
---
config:
  theme: dark
  flowchart:
    curve: basis
    nodeSpacing: 35
    rankSpacing: 55
---
```

Apply this style by default unless the user explicitly requests a different visual treatment.
