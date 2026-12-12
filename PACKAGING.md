# rgthree-comfy-offline 1.0.1 Packaging & Acceptance Record

## Provenance
- **Maintenance Repository**: https://github.com/allenflux/rgthree-comfy-offline
- **Upstream Repository**: https://github.com/rgthree/rgthree-comfy
- **Upstream Commit**: `449c58fcdd61` (upstream version `1.0.2608312342`)
- **Package Name / Version**: `rgthree-comfy-offline` `1.0.1` (`PublisherId = "thirdparty"`)
- **License**: MIT License (original `LICENSE` and upstream attribution retained)

## Dependencies
- **Bundled / Vendored Dependencies**: None (`dependencies = []`)
- **Base-Image Dependencies Used**: `torch`, `numpy`, `aiohttp`, `comfy.memory_management`, `comfy.system_memory`, `comfy.model_management`, `comfy.utils`.
- **Bundled Static Assets**: All `web/` JS/CSS/WASM/SVG assets (including `web/common/media/rgthree.svg` and `web/lib/tree-sitter`) are bundled locally; zero remote CDN or GitHub asset fetches occur.

## Stability, Offline & Anti-OOM Changes
1. **Strictly offline & zero startup side effects**:
   - Removed destructive startup `shutil.rmtree` cleanup and recursive startup `glob` scan in `__init__.py`; removed dead `prestartup_script.py`.
   - Replaced fragile TOML regex parsing with stdlib `tomllib` in `py/pyproject.py`; `get_logo_svg()` serves bundled local `web/common/media/rgthree.svg` directly with zero outbound HTTP calls.
   - Removed eager `import requests` and all outbound `civitai.com` HTTP requests (including the blocking `timeout=5000` call) in `py/server/utils_info.py`; reads local `.safetensors` headers and cached `.rgthree-info.json` only.
   - Deferred `comfy_extras.nodes_latent` import in `py/power_puter.py` to avoid circular import errors at startup.
   - Guarded `PromptServer.instance` accesses so headless/offline imports never fail, and tolerated read-only container filesystems in `py/config.py`.
2. **Preflight RAM/VRAM OOM guards (`_offline_memory.py`)**:
   - **`Image Resize (rgthree)`**: Removed redundant full-batch `image.clone()`, clamped tiny percentage dimensions to `>= 1`, vectorized padding copy, and added preflight `check_allocation` for both upscale and padding buffers.
   - **`SDXL Empty Latent Image (rgthree)`**: Added preflight `check_allocation` before latent allocation.
   - **`Image Inset Crop (rgthree)`**: Guarded zero-sized crops (`inset_top >= inset_bottom` / `inset_left >= inset_right`).
   - **`Power Puter (rgthree)`**: Added preflight `check_allocation` in `batch()` before iterative concatenation.

## Target Verification Environment
- **Container Image**: `comfyui:0.46.0-5090-test` overlaid with ComfyUI branch including `comfy.memory_management.check_cpu_allocation` and `comfy.system_memory`
- **Platform**: `linux/amd64`, glibc `2.39`, Python `3.12.3`, PyTorch `2.14.1+cu130` (`--cpu --offline --network none`)
- **Container Cgroup Limit**: `2,621,440,000` bytes (`2500 MiB`)

## Startup, Workflow & Memory Acceptance Measurements
- **Cold-start (`--cpu --offline --network none`)**: API ready in `6.672s`, `import_time=0.0s`, idle `VmRSS=1,129,428 kB`, 24/24 nodes registered, `/rgthree/logo.svg` HTTP 200 offline.
- **Node Manifest (`comfy-nodes.json`)**: `version: 1`, **24/24** nodes verified across distinct `PYTHONHASHSEED` values with zero schema drift.
- **Unit & Fault-Injection Suite (`tests/test_offline_rgthree.py`)**: 5/5 tests PASSED (`3.58s`), covering zero-subprocess/zero-requests startup, offline SVG, `Image Resize` crop/pad/contain + CPU OOM refusal & recovery, `Image Inset Crop`, `SDXL Empty Latent Image` guard, `Power Puter batch()` guard, and CUDA VRAM budget injection.
- **Live ComfyUI `/prompt` Acceptance (2500 MiB isolated container, `--network none`)**:
  - **Normal workflow**: `EmptyImage -> Image Resize (rgthree) -> Image Inset Crop (rgthree) -> Image Comparer (rgthree)` -> `PASS`.
  - **Over-budget OOM test**: `Image Resize (rgthree)` (`16x 16384x16384`, `48.00 GiB` requested vs `1.68 GiB` available) -> rejected in `4 ms` **before allocation** via `RAMPressureInterrupt`.
  - **Recovery workflow**: Follow-up small workflow in the same ComfyUI process -> `PASS`.
  - **Observed Container Metrics**: `cgroup_limit=2,621,440,000 B`, `cgroup_peak=842,125,312 B` (`803 MiB`), `VmHWM=1,136,640 kB`, `oom_kill_delta=0`.
- **Scope Note**: CUDA budget refusal was verified by fault injection; physical GPU execution and private Registry signing/upload remain to be run in the target GPU / Registry signing environment.

## Acceptance Summary
| Category | Status | Scope / Evidence |
| --- | --- | --- |
| 制品 (Artifact) | 通过 | ZIP root contains `__init__.py`, `pyproject.toml`, `comfy-nodes.json`, `LICENSE`, `PACKAGING.md`; no `install.py`/`prestartup_script.py` |
| 安装 (Install) | 通过 | Pure offline unpack with zero `pip`/`uv`/install hooks; `dependencies = []` |
| 启动 (Cold Start) | 通过 | `0.0s` import, zero startup subprocesses/network, 24/24 nodes registered |
| 运行 (Workflow) | 通过 | 5/5 unit tests + live ComfyUI `/prompt` resize/crop/comparer & offline `/rgthree/logo.svg` verified |
| 资源 (RAM / VRAM) | 通过 (CPU实测 / CUDA注入) | 48.00 GiB over-budget refused before allocation (`RAMPressureInterrupt`), `oom_kill_delta=0`, recovery passed |
| 索引 (Registry Index) | 未验收 | Pending upload & signed verification submission to private Registry |
