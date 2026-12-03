---
name: sdd
description: Always use this when working with Spec-Driven Development in this project (`constitution.md` or any file inside `specs/`) — drafting, reviewing, or changing specs, plans, and tasks, or implementing and validating tasks from a spec.
---

# Spec-Driven Development (SDD)

## Workflow

Constitution → Spec → Clarification → Plan → Tasks → Implementation → Validation → Change (when needed).

- Never move to the next phase without the user's explicit approval.
- The spec is authoritative: if something is not in the spec, do not implement it. If a decision is missing, stop and ask.
- Requirement changes must be made first in the spec, then in the plan and tasks, and finally in the code.
- Each spec lives in its own directory: `specs/NNN-name/` with `spec.md`, `plan.md`, and `tasks.md`.
- At the end of each phase, update `MEMORY.md`.

## Spec Template (`spec.md`)

```
# Spec NNN — <Name>
Status: draft | approved | implemented

## Context and Objective
## Users
## User Stories (optional; follow the project's development conventions)
- US-1. As a <role>, I want <action> so that <benefit>.
## Definitions (only if terms could be interpreted in multiple ways)
## Functional Requirements
## Non-Functional Requirements
## Edge Cases
## Out of Scope
## Completion Criteria
## Open Questions
- [NEEDS CLARIFICATION] <question>
```

The spec describes the WHAT and the WHY. No tech stack, architecture, or file names.

## Requirements

Write requirements in a clear, unambiguous, and verifiable format appropriate to the project.

Use EARS (Easy Approach to Requirements Syntax) when it improves the clarity of behavioral requirements. Do not force a particular format when another approach communicates the requirement more effectively.

Define measurable acceptance criteria wherever applicable.

## Plan (`plan.md`)

Define the implementation approach appropriate to the project and requirements. Include relevant architecture, components, files and responsibilities, interfaces, algorithms, technical decisions and alternatives, dependencies, and testing strategy as needed.

- Justify significant technical decisions and explain relevant alternatives considered.
- Identify which functional and non-functional requirements each part addresses.
- Follow the project's established conventions and technical constraints.
- Avoid unnecessary detail or imposing patterns that do not fit the problem.

## Tasks (`tasks.md`)

```
- [ ] **Tn. <Description>.** FR-x, FR-y
  - Done when: <verifiable check>.
```

Break work into manageable, dependency-ordered tasks. If the task list becomes too large or the scope too broad, propose splitting the spec when doing so would improve clarity or execution. Unless project conventions specify otherwise, aim for a maximum of 10 tasks per spec.

## Implementation

Implement one task at a time, following the project's established development and testing practices. Validate each task against its completion criteria, update its status, and stop before proceeding to the next task.
