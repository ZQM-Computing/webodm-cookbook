# WebODM Cookbook

<!-- ZQM-START -->
<!-- markdownlint-disable MD033 -->
<p align="center">
  <strong>ZQM Computing — Geospatial Engineering & Scientific Computing</strong><br>
  <a href="https://github.com/ZQM-Computing">ZQM Computing</a>
</p>
<!-- markdownlint-enable MD033 -->
<!-- ZQM-END -->

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)


## Purpose and scope

A **WebODM cookbook** — drone imagery processing into maps and models. Not yet started in the Docker remainder on Node-1 and Node-3 (port target 18087 on Node-1, 18087 on Node-3). Patterns are planned from the design, not yet from verified runs. It is intended for Drone and imagery practitioners who turn photos into orthomosaics and elevation models. Validate each pattern against your own data, software versions, and operating environment before adopting it.

Drone and imagery practitioners who turn photos into orthomosaics and elevation models.

## Status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** WebODM patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository is maintained independently. Automated checks cover only the paths and environments configured in its workflows; they do not establish production readiness or operational certification.

## Installation

See [docs/installation.md](docs/installation.md) for software setup, platform prerequisites, and verification boundaries.

For flight-data quality, task options, and accuracy checks, see [docs/processing-workflow.md](docs/processing-workflow.md).

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- WebODM via Docker Compose
- A drone image set you own
- Bash or PowerShell

## Quickstart

The offline fixture pattern is the runnable entry point. Run it from the repository root:

```bash
python examples/pattern.py
```

## Examples / Patterns

### Patterns

One offline pattern is runnable now. It uses bundled fixture data; no credentials, network calls, or upstream binaries are required.

| # | Example | What it demonstrates | Status |
|---|---------|----------------------|--------|
| 01 | `examples/pattern.py` | Flatten a WebODM task status into a completion record. | Runnable offline with bundled fixture |
| 02+ | planned live-tool passes | Documented in the original roadmap notes | Not written |
### Repository layout

```text
webodm-cookbook/
├── examples/          # runnable offline pattern
├── tests/             # stdlib unittest checks
├── README.md
└── LICENSE
```

## Validation

### Offline checks

Run from the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

## Coordinate reference systems and spatial semantics

This README does not establish one repository-wide CRS/SRID, axis order, or unit convention. Each spatial example must document its input/output CRS, units, axis order, and transformation behavior before use.

## Data provenance and licensing

The offline pattern uses bundled fixture data.

The pattern contains original MIT code only; the upstream tool keeps its own license and is not bundled here.

Review drone imagery ownership, privacy, and source permissions before any live-data workflow.

## Performance and operational limits

No representative performance benchmark, capacity guarantee, or production workload limit is established by this README. Validate memory, storage, network, and dataset-scale requirements in the target environment.

## Security

Do not commit credentials, private datasets, tokens, or sensitive operational configuration. Review authentication, network exposure, and least-privilege settings before using any live-tool or service-backed pattern. This README does not certify production security.

## Relationships

- [cog-cookbook](https://github.com/ZQM-Computing/cog-cookbook) — Cloud Optimized GeoTIFF creation, validation, TiTiler serving
- [titiler-cookbook](https://github.com/ZQM-Computing/titiler-cookbook) — Dynamic map tiles, STAC endpoints, cloud-native raster serving
- [geoserver-cookbook](https://github.com/ZQM-Computing/geoserver-cookbook) — Publishing, styling, federation, and securing OGC services

Related cookbook links are documentation references unless a specific pattern documents and validates a build dependency, runtime dependency, data flow, or deployment relationship.

## Maintenance

Maintained independently by ZQM Computing. Fleet and version statements are dated observations; verify current versions and runtime state before adopting a pattern.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## License

MIT — see [LICENSE](LICENSE).
