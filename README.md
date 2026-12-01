# Clinical Variant

A Biorouter extension for ClinVar, MyVariant.info and ClinPGx.

Final release. ClinVar, MyVariant.info and ClinPGx lookups, now covered by BioMCP, which replaces this extension. It keeps working until you switch, and gets no further updates.

Current version: **0.2.0**

> **Sunset.** Clinical Variant is now part of BioMCP (BAAM id biomcpagent). This extension gets no further updates. Why: Variant, gene and clinical evidence lookups now live in BioMCP, which covers ClinVar, MyVariant, MyGene, ClinicalTrials.gov and more. Use instead: Install BioMCP from BAAM. For raw NCBI or Ensembl identifier lookups, Public Bio Databases also works.

This is a Biorouter extension (a `.brxt` bundle) built on the BRXT adapter kit
1.0.0. Install it from BAAM in Biorouter, or from a file:

```bash
biorouter extension install dist/clinicalvariantagent.brxt
```

## Tools

- `clinicalvariant_status`: shows which targets are configured, their routes and which settings are present. It never shows a value and makes no network call.
- `clinicalvariant_get`: reads from a target. It sends `GET`, or `POST` on routes declared as reads, and is marked read only, so Biorouter's Smart approval runs it without asking.

## Targets

| Target | Base URL | Credential | Reads | Writes |
| --- | --- | --- | --- | --- |
| `clinvar_eutils` | `https://eutils.ncbi.nlm.nih.gov/entrez/eutils` | none | GET `/*.fcgi` | none |
| `myvariant` | `https://myvariant.info/v1` | none | GET `/**` | none |
| `clinpgx` | `https://api.clinpgx.org/v1` | none | GET `/**` | none |

## Settings

| Variable | Required | Secret | Purpose |
| --- | --- | --- | --- |
| `CLINICAL_VARIANT_CONTACT_EMAIL` | no | no | Contact email sent to NCBI, which asks callers to identify themselves |
| `CLINICAL_VARIANT_LOG_LEVEL` | no | no | Logging level |

## How it protects your credentials

- Each credential is attached only to requests for its own target's host. A full URL
  that names another host, a path starting with `//`, plain `http` and a redirect to
  another host are all refused, so a prompt that names a URL cannot move a key off
  the service it belongs to.
- Reads use `GET`, or `POST` on the routes declared as reads. Writes go through a
  separate tool that Biorouter asks you to approve every time, and only to declared
  routes.
- The extension never runs a local command. Use Biorouter's Developer shell for that.
- Credential values never appear in tool results, error messages or logs.

## Develop and release

```bash
uv sync
uv run python -m unittest discover -s tests -v   # contract tests and leak suite
uv run python scripts/build_brxt.py               # writes dist/clinicalvariantagent.brxt and SHA256SUMS
uv run python scripts/version.py X.Y.Z            # moves every version string together
```

Push a tag `vX.Y.Z` equal to the manifest version to publish a release. The release
workflow refuses any other tag. Do not edit `src/clinicalvariantagent/_kit/` or `tests/kit_testing/`:
they are vendored from the kit in the Biorouter repository
(`scripts/brxt-adapter-kit/`, documented in `docs/extensions/brxt-adapter-kit.md`).

## Provenance and credits

Made by the Baranzini Lab (Wanjun Gu, UCSF).

Original work of the Baranzini Lab.

Its content now lives in biorouter-biomcp.

Version 0.2.0 was the final release under the historical ID `clinicalvariantagent`. The catalog lists the successor as BioMCP for Biorouter.

The extension and the Biorouter BRXT adapter kit 1.0.0 used for this release are licensed under Apache-2.0.

### Data and services

The catalog credits the following services for version 0.1.0.

- **ClinPGx API** was provided by ClinPGx (formerly PharmGKB). The recorded ClinPGx policy covers its predecessor PharmGKB and licenses ClinPGx data under CC BY-SA 4.0. [ClinPGx data usage policy](https://www.clinpgx.org/page/dataUsagePolicy)
- **NCBI E-utilities** was provided by the National Center for Biotechnology Information, US National Library of Medicine. NLM claims no copyright in PubMed abstracts. Publishers or authors may hold those rights. NCBI places no restrictions on the molecular data it holds, and submitters may claim rights in their data. NCBI’s policy asks scripts to identify the tool and contact email, respect rate and scheduling limits, and show its disclaimer and copyright notice to users. [NCBI policies](https://www.ncbi.nlm.nih.gov/home/about/policies/)
- **MyVariant.info API** was provided by Scripps Research (Su and Wu labs). The service aggregates BioThings data. Each underlying provider retains its own terms. [MyVariant.info documentation](https://docs.myvariant.info/en/latest/)

### Contributors

- Wanjun Gu, Baranzini Lab, UCSF: author

This extension's copyright line and licence are in `LICENSE` and `NOTICE`.

Curated and organized by Wanjun Gu, Baranzini Lab, UCSF.

## License

Apache-2.0. See `LICENSE` and `NOTICE`.
