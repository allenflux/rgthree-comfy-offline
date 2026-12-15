# rgthree-comfy

简体中文 · [English](README.en.md)

## 简介

通过 Context 集中传递模型和采样条件，用开关与合并节点管理多条分支。

**主要功能**

- 将模型、CLIP、VAE、提示词条件和种子合并为一组上下文
- 支持切换或合并多个上下文分支
- 在同一视图中对照两张图片

<a name="catalog"></a>

[查看全部 24 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>在画布上对比两路采样结果</summary>

将模型和采样条件集中传给不同分支，分别改动参数并解码。把两张结果接到画布上的图像对比节点，即可对照同一位置的细节差异。

相关节点　[Context (rgthree)](docs-cn/ports-01.md#node-2) · [Image Comparer (rgthree)](docs-cn/ports-01.md#node-10)

![在画布上对比两路采样结果](docs-cn/art/workflow.svg)

![Context (rgthree) 接线图](docs-cn/art/node-002.svg)

</details>

<details>
<summary>四边等距裁剪</summary>

从 `96 × 64` 图像的四边各裁去 `8` 像素。

示例节点　[Image Inset Crop (rgthree)](docs-cn/ports-02.md#node-11)

![四边等距裁剪](docs-cn/art/node-011.svg)

</details>

## ComfyUI 工作流

[四边等距裁剪 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/125-inset-crop.json)

预览图尺寸应为 `80 × 48` 像素。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install rgthree-comfy-offline@1.0.2 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Image Comparer (rgthree)`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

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


</details>
