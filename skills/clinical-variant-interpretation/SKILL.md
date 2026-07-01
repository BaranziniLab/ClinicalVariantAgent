---
name: clinical-variant-interpretation
description: Use ClinicalVariantAgent when working with clinical variant resources data, APIs, local tools, provenance, or reproducibility checks from inside BioRouter.
license: Apache-2.0
user-invocable: false
---

# ClinicalVariantAgent Skill

Use this extension for variant evidence gathering. It does not provide medical advice; report database identifiers, review status, and evidence limitations.

## Operating rules

- Start with `get_clinicalvariantagent_status` to confirm configured API targets, optional credentials, and command availability.
- Use `list_clinicalvariantagent_api_targets` before constructing API paths.
- Prefer read-only `GET` API calls while exploring.
- Do not use mutation-capable API methods unless the user explicitly approves the exact platform, resource, and expected side effect.
- Use `plan_clinicalvariantagent_command` before local or remote execution.
- Do not run `run_clinicalvariantagent_command` unless the user has approved the exact command, arguments, working directory, and side effects.
- Preserve accession IDs, DOIs, PMIDs, PMCID, versions, timestamps, file paths, command lines, and URLs in final reports.
- Never print API tokens, passwords, bearer headers, cookies, SSH keys, or session secrets.
