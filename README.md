# ClinicalVariantAgent

MCP access to ClinVar, MyVariant.info, gnomAD-style resources, dbSNP, and pharmacogenomics references for guarded clinical variant evidence review.

This repository is a BioRouter `.brxt` extension following the same root-manifest, Python-package, and bundled-skill convention used by `SPOKEAgent` and `UCSFOMOPAgent`.

## Tools

- `get_clinicalvariantagent_status`: show configured environment, API targets, and local command availability without revealing secrets.
- `list_clinicalvariantagent_api_targets`: list named external API bases.
- `call_clinicalvariantagent_api`: call a guarded API endpoint; write-capable HTTP methods require `allow_mutation=true`.
- `plan_clinicalvariantagent_command`: inspect whether a local command is allowlisted and what approval is needed.
- `run_clinicalvariantagent_command`: run an allowlisted command without shell expansion after explicit `allow_execute=true` approval.
- `summarize_clinicalvariantagent_resource`: summarize a JSON payload or export while preserving provenance fields.

## Configuration

| Variable | Required | Secret | Purpose |
|---|---:|---:|---|
| `CLINICAL_VARIANT_CONTACT_EMAIL` | false | false | Contact email for public variant APIs when needed |
| `CLINICAL_VARIANT_LOG_LEVEL` | false | false | Logging level |


## Build

```bash
uv sync
scripts/build_brxt.sh
```

The bundle is written to `dist/clinicalvariantagent.brxt`.

## Install in BioRouter

```bash
biorouter extension install dist/clinicalvariantagent.brxt
```

## License

Apache-2.0. See `LICENSE`.
