# WebODM processing workflow: flight data, task options, and accuracy checks

> **Evidence boundary.** This page is design guidance written from the
> upstream WebODM and OpenDroneMap model. It is not runtime-validated in
> this repository: the only runnable pattern here is the offline
> task-status fixture in `examples/pattern.py`, which needs no WebODM
> stack, Docker, or drone imagery. Verify option names and defaults against
> the WebODM release you pin, and process a small authorised dataset before
> trusting any setting on production imagery.

## The stack and the unit of work

WebODM is the web interface and project manager; the photogrammetry itself
runs in processing nodes (NodeODM) that wrap the OpenDroneMap pipeline.
Work is organised as projects containing tasks, where a task is one
processing run over one image set with one set of options. That structure is
your friend for reproducibility: reprocessing the same images with different
options is a new task, not an overwrite, so results can be compared and the
settings that produced a delivered orthophoto remain on record. Record the
WebODM and node versions with every deliverable, because pipeline defaults
change between releases and "the same options" can produce different output
after an upgrade.

Processing is CPU, memory, and disk hungry in proportion to image count and
resolution. A few hundred twenty-megapixel images is a substantial job;
feature extraction and dense reconstruction dominate the time, and running
out of memory mid-task is the classic failure. Start with a subset to prove
the pipeline and settings, watch resource use, and only then commit the full
set. Keep the raw images immutable and separate from task outputs, with
enough free disk for several times the input size in intermediate products.

## Input quality decides output quality

Photogrammetry cannot rescue a bad flight. Aim for high overlap — around
seventy-five percent frontlap and sixty-five percent sidelap as a starting
point for mapping flights — consistent altitude, sharp images without
motion blur, and even lighting without deep shadow or blown highlights.
Water, glass, uniform vegetation, and repetitive patterns such as crop rows
or roof tiles confuse feature matching; expect holes or warped surfaces
there and plan ground control or supplementary angles accordingly. Check
that EXIF GPS positions and camera model are present and sane before
upload: images stripped of geotags by an intermediate tool still process,
but the result floats without position or scale until ground control fixes
it. Rolling-shutter cameras on fast flights introduce systematic distortion;
if your camera needs readout correction, enable it deliberately rather than
discovering a domed elevation model later.

Ground control points are how accuracy is earned. Surveyed GCPs, marked
accurately in the images through the interface or a GCP file in the
documented format, anchor the model to real coordinates and remove the
systematic tilt and scale error that onboard GPS alone leaves. Keep some
surveyed points back as independent checkpoints that are not used in
processing; the checkpoint residuals are your honest accuracy statement,
while GCP residuals only show how well the model fit the points it was given.
Report both, with the coordinate reference system, and never quote the
software's internal precision estimates as surveyed accuracy.

## Options that matter

The option list is long; a handful drive most outcomes. Feature quality and
point-cloud quality trade processing time and memory against detail — raise
them for final deliverables, lower them for quick previews, and say which
you did. Orthophoto resolution should be chosen from the ground sampling
distance your flight actually achieved; requesting much finer pixels than
the imagery supports inflates files without adding information. Enable the
digital surface model and, where the pipeline can classify ground points
reliably, the terrain model, understanding that DTM quality depends on
ground classification succeeding under vegetation and structures. Mesh and
textured-model outputs serve visualisation; the orthophoto, elevation
models, and point cloud serve measurement, and they should be validated as
measurement products. For large areas, split-merge processing divides the
job across submodels; it needs sufficient overlap between submodels and
extra care at seams, so treat it as an advanced option to validate on a
subset first.

Outputs to expect per task include the orthophoto GeoTIFF, elevation model
GeoTIFFs, a point cloud, a textured mesh, and a processing report. Check
the report every time: camera calibration residuals, GPS error statistics,
and area coverage catch problems that the pretty orthophoto hides. The
offline fixture in this repository flattens a task status into id, status,
progress, and orthophoto name; in real operations, log at least that much
per task, plus options, versions, image count, and checkpoint results, so
any output file can be traced to the run that made it.

## Validation before delivery

Open the orthophoto in a GIS against independent reference data: road
centrelines, parcel boundaries, or a previous survey. Look for seams,
double images at building edges, warped straight lines, and elevation
artefacts over water and vegetation. Confirm the CRS is what the client
expects — WebODM typically works in the appropriate UTM zone — and that
units, nodata handling, and band interpretation survive export. Compare
checkpoint coordinates against the model and state the result plainly,
including where it fails tolerance.

## Failure modes, privacy, and security

Expect tasks to fail from insufficient overlap, featureless imagery, memory
exhaustion, and corrupt or geotag-stripped inputs; the processing log names
the stage, and the fix is usually in the flight or the options, not in
retrying unchanged. Imagery is sensitive: it shows property, people, and
operations from above. Process only imagery you own or are authorised to
process, fly within applicable aviation rules and permissions, keep the
WebODM interface behind authentication and TLS rather than exposed with
default credentials, and agree retention and sharing terms for raw images
and derived products before the flight, not after delivery. A beautiful
orthophoto with unclear rights or unmeasured accuracy is a liability
wearing a deliverable's clothes.
