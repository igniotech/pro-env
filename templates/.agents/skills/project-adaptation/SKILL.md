---
name: Project Adaptation
description: Inspect an unknown software project and propose evidence-based updates to its starter guidance resources for user approval
---

# Project adaptation workflow

Use this skill when asked to adapt the starter project resources after the software project has been explored. The project may be frontend, backend, web, full-stack, or another kind of software. Do not assume its category, technology, architecture, tools, or conventions before inspecting evidence.

## Scope

This workflow proposes updates only to these root files:

- `AGENTS.md` — durable, project-specific instructions and verified project context.
- `MEMORY.md` — concise current state, decisions that were actually made, and useful lessons; **60 lines maximum**.
- `constitution.md` — proposed durable principles for the project, subject to user approval.

Do not modify `.opencode/agents/`, `.opencode/commands/`, the scaffolding script, source code, specifications, or other files as part of this workflow unless the user explicitly expands the scope.

## Inspect before proposing

1. Read the three target files and the project's `AGENTS.md` guidance where present.
2. Explore relevant project evidence, which may include top-level documentation, manifests and configuration, source directories and entry points, existing tests, and documented build or verification instructions. Choose evidence relevant to the actual project; do not assume every category or file exists.
3. Use available read-only inspection. Do not run project code, shell commands, or external research unless the user explicitly asks and the applicable permissions allow it.
4. For every proposed project fact, identify its evidence (file and relevant section or location when possible). Mark uncertain conclusions as questions or omit them; never present assumptions as established facts.

## Prepare proposals

- **`AGENTS.md`:** Propose replacing only generic placeholders with supported information, such as the project's purpose, software type, technology, important structure, conventions, and verified build/test/verification procedures. Do not invent rules or list unverified commands.
- **`MEMORY.md`:** Propose a brief initial state based only on what inspection establishes. Record decisions only when a decision and its rationale are evidenced; do not fabricate project history or lessons. Keep the complete proposed file at or below 60 lines, including headings and notes.
- **`constitution.md`:** Propose only a small set of durable, verifiable principles that follow from clear project goals, documented constraints, or user-stated values. Do not turn inferred preferences into non-negotiable rules. Mark unresolved value choices for the user instead of deciding them.

Preserve useful existing content. Avoid rewriting sections that are already accurate, adding generic filler, or expanding beyond the user's requested adaptation. Keep the proposal in English unless the user requests another language.

## Approval and application boundary

Do not edit any target file during this workflow. Present:

1. A concise summary of findings and the evidence supporting them.
2. Proposed changes per file, preferably as focused diffs or clearly delimited replacement sections.
3. Questions or decisions the user must resolve.
4. Confirmation that no files were changed and a request for explicit approval.

Treat approval as applying only to the proposal the user approved. This workflow runs with the read-only `plan` agent; it cannot apply project-file changes. After approval, tell the user to switch the session to `build` and explicitly request application of the approved changes. The build agent must not broaden the approved scope or silently resolve remaining questions. Recheck the `MEMORY.md` 60-line limit after applying changes.
