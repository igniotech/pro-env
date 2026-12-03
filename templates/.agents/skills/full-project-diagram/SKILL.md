---
name: full-project-diagram
description: Analyze a project's source code and documentation to create a structured collection of high-level Mermaid diagrams that explain its architecture, components, workflows, and interactions from multiple perspectives. Prioritize clarity, completeness, and accessibility for both technical and non-technical audiences.
---

# Full Project Diagram

## Purpose

Analyze the current state of the project and produce a structured collection of diagrams that explain how the project is organized and how its different parts work together.

Focus primarily on the actual source code, rather than agent-specific configuration and instruction files (e.g., `.opencode`, `.codex`, or similar directories).

The objective is to build an understandable visual representation of the project from multiple architectural and behavioral perspectives.

**Prioritize high-level understanding over implementation-level detail.**

Diagrams should explain broader responsibilities, relationships, dependencies, and workflows rather than reproduce every internal logic or code-level operation, unless explicitly requested by the user.

All diagrams must be understandable to audiences with different levels of expertise, including beginners, senior developers, and non-technical stakeholders. Prefer clear terminology, meaningful labels, and intuitive structures over technical complexity.

## Method

Use Mermaid syntax embedded in Markdown files.

Each diagram must:
- Be contained in a fenced `mermaid` code block.
- Have a short description immediately above the diagram explaining what it represents.
- Focus on a clearly defined subject and perspective.
- Remain readable without requiring excessive zooming or navigation.

Save diagrams as `.md` files, not `.mmd` files.

## Output Location

Create a dedicated directory for the diagram collection:

`dev_docs/diagrams/`

Organize the project breakdown into appropriate files and nested directories, following the conventions described below.

## Diagram Coverage

Analyze the project and identify which of the following UML diagram types are applicable.

Create one or more diagrams for each applicable case, depending on the complexity and usefulness of the representation.

Do not force diagrams for concepts that are absent, insufficiently supported, or not meaningful in the current project.

A diagram is justified only when its subject is explicitly documented or can be clearly inferred from the source code.

| UML Diagram | Purpose |
|---|---|
| Use Case Diagram | Represents system functionalities and the actors interacting with them. |
| Class Diagram | Represents classes, their attributes, methods, and relationships. |
| Sequence Diagram | Shows interactions between components or objects over time. |
| Activity Diagram | Represents workflows, processes, and decision flows. |
| State Machine Diagram | Represents the states of an object or system and the transitions between them. |
| Component Diagram | Shows the main software components, their responsibilities, and dependencies. |
| Deployment Diagram | Represents the infrastructure, execution environments, and software deployment architecture. |
| Communication Diagram | Shows interactions between objects or components and the messages exchanged between them. |

A project does not need to implement every UML-representable concept. Its current maturity, architecture, and design decisions determine which diagrams are appropriate.

## Breaking Down Complex Components

When a major component (e.g., backend, frontend, or another relevant subsystem) has substantial architectural complexity, multiple layers, or several interacting workflows, break it down into multiple focused diagrams.

In such cases:

1. Create a dedicated subdirectory for that component and diagram type.
2. Start with a high-level `00_` diagram summarizing the component's main responsibilities and how they relate to one another.
3. Follow with numbered diagrams covering the individual responsibilities, workflows, or subsystems.
4. Order the diagrams according to a recommended reading sequence, allowing someone unfamiliar with the project to progressively understand the component.

Use this breakdown only when it provides meaningful clarity. Avoid unnecessary fragmentation of simple components.

### Example

Consider a backend containing:
- LLM orchestration.
- Agentic tool execution.
- Firestore integration.
- Identity and authentication.

These responsibilities involve multiple coexisting workflows and interactions, making a more detailed breakdown worthwhile.

Suggested structure:

`dev_docs/diagrams/full-project-breakdown/backend-activity-diagram/`

- `00-backend-responsibilities.md` — High-level overview of the backend's responsibilities and their relationships.
- `01-llm-workflow.md` — How requests enter the backend, pass through orchestration, are processed by the LLM, and produce responses.
- `02-llm-tools.md` — How the LLM orchestration layer discovers, invokes, and processes tool executions.
- `03-identity-workflow.md` — Authentication and identity-related workflows.
- `04-firestore-service.md` — Firestore integration, including clients, API adapters, and relevant service boundaries.

The numbered diagrams should complement the overview rather than repeat it. Each should provide additional understanding of its specific subject.

## Naming Conventions

Use descriptive, consistent filenames that identify both the subject and the diagram type.

For standalone diagrams, follow this convention:

`{subject}-{diagram-type}.md`

Examples:

- `shopping-system-use-case-diagram.md`
- `shopping-system-class-diagram.md`
- `shopping-system-component-diagram.md`
- `shopping-system-sequence-diagram.md`

For diagrams that require a dedicated breakdown:

- Include the diagram type in the directory name.
- Use numbered filenames to establish the recommended reading order.
- Name each file after the specific subject it represents.

Example:

`business-logic-activity-diagram/`

- `00-backend-responsibilities.md`
- `01-authentication.md`
- `02-shopping-workflow.md`
- `03-payment-processing.md`

Avoid redundant or excessively long filenames.

## Diagram Layout and Readability

Choose horizontal or vertical layouts according to the nature and complexity of each diagram.

For workflow diagrams specifically:

- Use horizontal or vertical layouts when appropriate.
- When a workflow contains more than 8 sequentially chained components or steps, prefer a vertical layout to preserve readability and avoid excessive zooming.
- For shorter chains of 8 or fewer components, choose whichever orientation provides the clearest representation.
- This rule applies to chained workflow structures, not diagrams whose nature inherently favors horizontal layouts.

For example, sequence diagrams are inherently time-oriented and should retain their natural horizontal structure.

Always prioritize readability in the diagram viewer over compactness or minimizing the number of nodes.

## General Quality Guidelines

- Represent the actual project, not an idealized or assumed architecture.
- Base diagrams on implemented code and reliable documentation.
- Distinguish clearly between implemented, documented-but-unimplemented, and inferred elements when relevant.
- Maintain consistency in component names and terminology across diagrams.
- Show meaningful relationships and dependencies without introducing unnecessary implementation details.
- Avoid duplicating the same information across multiple diagrams.
- Prefer multiple focused diagrams over a single oversized diagram when complexity warrants it.
- Ensure the collection provides a coherent understanding of the project, starting from its broad architecture and progressively moving into its relevant subsystems.

The final result should function as a visual documentation layer for the project: a structured, accessible explanation of what the system consists of, what its parts are responsible for, and how they work together.