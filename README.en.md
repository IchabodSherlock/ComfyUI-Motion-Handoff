# Motion Handoff

[中文（默认）](README.md) · MIT

Supply a decoded RGB batch from one take, ordered by presentation time. Use an inclusive in-point after the last cut and an exclusive out-point (-1 = end). Send anchor and motion_reference to supported first-frame and video-reference inputs respectively. No audio, retiming, cut detection, invented frames or continuation guarantee.

## Install and check

Clone this repository into ComfyUI's `custom_nodes` directory, then restart an idle instance. Look under `shot tools`. From the repository run `python smoke_test.py` with ComfyUI's Python. Tests use synthetic tensors, not production media. No network calls, weights or private project data are included. Released as a production utility, not a claim of invention.
