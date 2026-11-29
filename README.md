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

A **WebODM cookbook** — drone imagery processing into maps and models. Not yet started in the Docker remainder on Node-1 and Node-3 (port target 18087 on Node-1, 18087 on Node-3). Patterns are planned from the design, not yet from verified runs. It is intended for Drone and imagery practitioners who turn photos into orthomosaics and elevation models. Validate each pattern against your own data, software versions, and operating environment before adopting it.

## Repository role and status

**Status:** Active, public — first pattern pass landed. The offline pattern below is runnable; live-tool passes remain planned.

**What this repository is:** WebODM patterns — see the table below.

**What it contributes:** Part of the ZQM Computing geospatial portfolio. The umbrella index for the series is [geospatial-cookbooks](https://github.com/ZQM-Computing/geospatial-cookbooks).

**Standing:** This repository is maintained independently. Automated checks cover only the paths and environments configured in its workflows; they do not establish production readiness or operational certification.

## Who this is for

Drone and imagery practitioners who turn photos into orthomosaics and elevation models.

## Prerequisites

None of the items below are required for the offline pattern; they apply to live-tool passes.

- WebODM via Docker Compose
- A drone image set you own
- Bash or PowerShell

## Patterns

One offline pattern is runnable now. It uses bundled fixture data; no credentials, network calls, or upstream binaries are required.

| # | Example | What it demonstrates | Status |
|---|---------|----------------------|--------|
| 01 | `examples/pattern.py` | Flatten a WebODM task status into a completion record. | Runnable offline with bundled fixture |
| 02+ | planned live-tool passes | Documented in the original roadmap notes | Not written |

## Repository layout

```text
webodm-cookbook/
├── examples/          # runnable offline pattern
├── tests/             # stdlib unittest checks
├── README.md
└── LICENSE
```

## Verification

Run from the repository root:

```bash
python examples/pattern.py
python -m unittest discover -s tests
```

The pattern contains original MIT code only; the upstream tool keeps its own license and is not bundled here.

## Contributing

A contributing guide lands with the first pattern pass. Report security issues to <zqmcomputing@gmail.com> — please do not open a public issue for those.

## More from this series

- [cog-cookbook](https://github.com/ZQM-Computing/cog-cookbook) — Cloud Optimized GeoTIFF creation, validation, TiTiler serving
- [titiler-cookbook](https://github.com/ZQM-Computing/titiler-cookbook) — Dynamic map tiles, STAC endpoints, cloud-native raster serving
- [geoserver-cookbook](https://github.com/ZQM-Computing/geoserver-cookbook) — Publishing, styling, federation, and securing OGC services
