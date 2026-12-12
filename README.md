# rgthree's ComfyUI Nodes (Offline & OOM-Guarded)

Maintained offline fork of [rgthree/rgthree-comfy](https://github.com/rgthree/rgthree-comfy) (MIT License), hardened for offline ComfyUI deployments, lightweight startup, and preflight RAM/VRAM OOM prevention.

## Compatibility

- Preserves all **24** upstream `NODE_CLASS_MAPPINGS` IDs (`class_type`), `INPUT_TYPES`, `RETURN_TYPES`, `WEB_DIRECTORY = "./web/comfyui"` frontend extensions, and `/rgthree/*` HTTP routes.
- Zero external dependencies (`dependencies = []`), zero `install.py` / `prestartup_script.py` hooks, zero outbound network calls by default.

## Key Stability & Anti-OOM Hardening

1. **Zero network & lightweight startup**:
   - Removed destructive startup `shutil.rmtree` cleanup and recursive startup `glob` scan in `__init__.py`; removed dead `prestartup_script.py`.
   - Replaced fragile TOML regex parser with stdlib `tomllib` in `py/pyproject.py`; `get_logo_svg()` always serves the bundled local SVG instead of fetching from GitHub over `aiohttp`.
   - Removed eager `import requests` and all outbound `civitai.com` HTTP calls in `py/server/utils_info.py` (strictly offline; reads local `.safetensors` headers and cached `.rgthree-info.json` only).
   - Guarded `PromptServer.instance` route registration so headless/offline imports work safely; tolerated read-only container filesystems in `py/config.py`.
2. **Preflight RAM/VRAM OOM guards (`_offline_memory.py`)**:
   - **`Image Resize (rgthree)`**: Eliminated redundant full-batch `image.clone()` before `common_upscale`, clamped tiny percentage dimensions to `>= 1`, vectorized padding assignment, and added `check_allocation` preflight checks for both upscale and padding buffers.
   - **`SDXL Empty Latent Image (rgthree)`**: Preflight `check_allocation` before allocating latent batches.
   - **`Image Inset Crop (rgthree)`**: Guarded zero-sized crops (`inset_top >= inset_bottom` / `inset_left >= inset_right`).
   - **`Power Puter (rgthree)`**: Preflight `check_allocation` in `batch()` before iteratively concatenating image/latent batches.

## License & Attribution

Upstream project: [rgthree/rgthree-comfy](https://github.com/rgthree/rgthree-comfy) (upstream commit `449c58fcdd61`, MIT License).  
See [LICENSE](./LICENSE) and [PACKAGING.md](./PACKAGING.md).
