# Project Environment Template Initializer (Pro Env)

Copy the reusable files and agent resources stored under `templates/` into an existing project with a single Python script. 

The default templates include project guidance documents, OpenCode agent definitions, agent skills, and starter documentation directories. Customize them by adding or organizing files and directories under `templates/`; the initializer discovers them at runtime. Removing a template does not remove a previously copied file from a target project.

## Who is this for?

This project is primarily intended for developers who are learning to work with AI coding agents and want a ready-to-use starting environment. It provides a simple way to introduce reusable agent configurations, project guidance, and specialized workflows without having to set everything up from scratch.

## Getting started

1. Get the absolute path to the target project directory. On Windows, you can right-click the directory and select **"Copy as path."**
2. Navigate to the initializer directory, run the script from the explorer or CLI: 

```bash
python project_environment_template_initializer.py
```
3. Paste the path into the CLI prompt and press Enter.

All resources stored in the initializer's template directory will be replicated in the target project. The initializer copies the contents of `templates/` into that directory, preserving paths relative to `templates/`.

## Installation

### Direct installation and execution

**Windows (PowerShell)**

```powershell
irm https://raw.githubusercontent.com/igniotech/pro-env/main/install.ps1 | iex
```

**macOS / Linux**

```bash
bash -c "$(curl -fsSL https://raw.githubusercontent.com/igniotech/pro-env/main/install.sh)"
```

### Download and run manually

**Windows (PowerShell)**

Download:

```powershell
irm https://raw.githubusercontent.com/igniotech/pro-env/main/install.ps1 -OutFile install.ps1
```

Execute:

```powershell
.\install.ps1
```

**macOS / Linux**

Download:

```bash
curl -fsSLO https://raw.githubusercontent.com/igniotech/pro-env/main/install.sh
```

Execute:

```bash
bash install.sh
```

Both methods download and run the initializer, which then prompts for the target project directory.

### Installation limitations

Direct installation uses the default templates and removes the downloaded source files afterward. To customize templates, modify the initializer, or reuse your own version, clone the repository instead.

| | Direct installation | Repository clone |
|---|---|---|
| Downloads repository | Temporarily | Permanently |
| Copies default templates | Yes | Yes |
| Customize templates | No | Yes |
| Modify initializer | No | Yes |
| Reuse initializer | Download again | Run locally |
| Requires Git | No | Yes |

## Requirements

- Python 3.10 or newer.
- No third-party Python packages.
- Git is required only if you choose to clone the repository for local customization.

# Included default environment

## What gets copied

- Every file under `templates/`, including root-level files such as `.gitignore`, `AGENTS.md`, `MEMORY.md`, and `constitution.md`.
- Every directory under `templates/`, including empty directories. Directories and files are discovered automatically; template names are not hard-coded in the script.
- Hidden directories and files, such as `.agents/` and `.opencode/`.

The separate `starting-project.md` kickoff prompt is outside `templates/`, so it is not copied by the initializer.

## Existing files and verification

The initializer does not overwrite existing paths. Existing directories are reused; existing files, symlinks, and other conflicting paths are left unchanged and reported. The initializer does not delete target files that are not present in the templates. It also refuses to use the directory containing the initializer script as the destination.

After copying, the initializer checks target files within subdirectories whose relative paths exist as directories in both `templates/` and the target project. A target file is reported if it has no corresponding template file or its contents differ. Root-level files such as `MEMORY.md` are not included in this mismatch check: they are project-wide starter documents, not agent-resource files to validate as a group. The check reports differences; it does not overwrite or remove files.

A nonzero exit status indicates invalid input, a missing `templates/` directory, or a copy failure. Existing-path conflicts and reported mismatches do not by themselves produce a nonzero exit status.

## Repository layout

```text
project_environment_template_initializer.py   # Interactive initializer
starting-project.md                           # Optional project-kickoff prompt; not copied
templates/                                    # Template source; copied without overwriting existing paths
  .agents/                                    # Agent skills
  .opencode/                                  # OpenCode configuration and agents
  dev_docs/                                   # Documentation directories, including empty ones
  .gitignore
  AGENTS.md
  MEMORY.md
  constitution.md
```

## Default skills in project

The following skills are included under `templates/.agents/skills/`:

- **SDD** (`sdd`) — Guides spec-driven development from requirements and planning through approved implementation and validation.
- **Project adaptation** (`project-adaptation`) — Inspects an unfamiliar project and proposes evidence-based updates to its starter guidance for approval.
- **Diagram style** (`diagram-style`) — Applies consistent visual styling and readability conventions when creating or editing diagrams.
- **Mermaid Markdown artifact** (`mermaid-markdown-artifact`) — Specifies how to save Mermaid diagrams as Markdown files with a short description above each diagram.
- **Diagram request** (`diagram-request`) — Creates a diagram suited to the requested subject and scope, saving it under `dev_docs/diagrams/` by default.
- **Full project diagram** (`full-project-diagram`) — Analyzes project code and documentation to create a structured set of high-level Mermaid diagrams.

# Default agents in project

The diagrams below show the default agents, their roles, and their configured delegation relationships. Their definitions are provided in `templates/` and copied when the corresponding target paths are available; existing target paths are preserved.

## Specification-driven development (SDD)

The SDD coordinator delegates planning, approved implementation, and independent review to three specialized subagents.

```mermaid
---
config:
  theme: dark
  flowchart:
    curve: basis
    nodeSpacing: 35
    rankSpacing: 55
---
flowchart TB
  sdd["SDD coordinator<br/><b>Primary</b><br/>Coordinates the specification-to-review workflow"]
  planner["Planner<br/><b>Subagent</b><br/>Drafts specifications, plans, and task lists"]
  implementer["Implementer<br/><b>Subagent</b><br/>Implements one approved task and verifies it"]
  reviewer["Reviewer<br/><b>Subagent</b><br/>Checks specifications and implementation independently"]

  sdd --> planner
  sdd --> implementer
  sdd --> reviewer

  classDef primary fill:#dbeafe,stroke:#60a5fa,color:#172554,stroke-width:2px
  classDef subagent fill:#dcfce7,stroke:#4ade80,color:#14532d
  class sdd primary
  class planner,implementer,reviewer subagent
```

## Code quality

The code quality coordinator requests two complementary analyses: structural architecture review and behavior-preserving refactoring analysis.

```mermaid
---
config:
  theme: dark
  flowchart:
    curve: basis
    nodeSpacing: 35
    rankSpacing: 55
---
flowchart TB
  quality["Code quality coordinator<br/><b>Primary</b><br/>Coordinates architecture and refactoring analysis"]
  architecture_reviewer["Architecture reviewer<br/><b>Subagent</b><br/>Assesses simplicity, boundaries, and maintainability"]
  refactoring_analyst["Refactoring analyst<br/><b>Subagent</b><br/>Finds worthwhile simplifications while preserving behavior"]

  quality --> architecture_reviewer
  quality --> refactoring_analyst

  classDef primary fill:#dbeafe,stroke:#60a5fa,color:#172554,stroke-width:2px
  classDef subagent fill:#dcfce7,stroke:#4ade80,color:#14532d
  class quality primary
  class architecture_reviewer,refactoring_analyst subagent
```

## Cybersecurity

The cybersecurity coordinator delegates to three agents covering implementation, sensitive data, and system architecture.

```mermaid
---
config:
  theme: dark
  flowchart:
    curve: basis
    nodeSpacing: 35
    rankSpacing: 55
---
flowchart TB
  cyber["Cybersecurity coordinator<br/><b>Primary</b><br/>Coordinates and consolidates security inspections"]
  implementation_security["Implementation security<br/><b>Subagent</b><br/>Audits application code, APIs, and dependencies"]
  sensitive_data_security["Sensitive data security<br/><b>Subagent</b><br/>Audits secrets, sensitive information, and access"]
  architecture_security["Architecture security<br/><b>Subagent</b><br/>Audits exposure, trust boundaries, and connectivity"]

  cyber --> implementation_security
  cyber --> sensitive_data_security
  cyber --> architecture_security

  classDef primary fill:#dbeafe,stroke:#60a5fa,color:#172554,stroke-width:2px
  classDef subagent fill:#dcfce7,stroke:#4ade80,color:#14532d
  class cyber primary
  class implementation_security,sensitive_data_security,architecture_security subagent
```

## Support

If you find this project useful and would like to show your appreciation, you can leave a tip on Ko-fi:

[Buy me a coffee](https://ko-fi.com/igniotech)