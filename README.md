<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="rgthree-comfy · 在画布上切换采样分支并对比结果"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/125-inset-crop.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

通过 Context 集中传递模型和采样条件，用开关与合并节点管理多条分支。配合 LoRA 堆栈、尺寸检查和图像对比工具，可直接在画布上检查不同分支的结果。

## 使用示例

![汇集模型和采样条件 → 建立两条参数分支 → 分别采样并解码 → 在画布对比图像](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.0.2**　·　**24** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install rgthree-comfy-offline@1.0.2 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Any Switch (rgthree)**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Any Switch (rgthree)](docs-cn/ports-01.md#node-1) | `Any Switch (rgthree)` | 0 / 0 | `*` |
| [Context (rgthree)](docs-cn/ports-01.md#node-2) | `Context (rgthree)` | 0 / 9 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Big (rgthree)](docs-cn/ports-01.md#node-3) | `Context Big (rgthree)` | 0 / 23 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Merge (rgthree)](docs-cn/ports-01.md#node-4) | `Context Merge (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Merge Big (rgthree)](docs-cn/ports-01.md#node-5) | `Context Merge Big (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Switch (rgthree)](docs-cn/ports-01.md#node-6) | `Context Switch (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Switch Big (rgthree)](docs-cn/ports-01.md#node-7) | `Context Switch Big (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Display Any (rgthree)](docs-cn/ports-01.md#node-8) | `Display Any (rgthree)` | 1 / 0 | 执行终点 |
| [Display Int (rgthree)](docs-cn/ports-01.md#node-9) | `Display Int (rgthree)` | 1 / 0 | 执行终点 |
| [Image Comparer (rgthree)](docs-cn/ports-01.md#node-10) | `Image Comparer (rgthree)` | 0 / 2 | `IMAGE` |
| [Image Inset Crop (rgthree)](docs-cn/ports-02.md#node-11) | `Image Inset Crop (rgthree)` | 6 / 0 | `IMAGE` |
| [Image or Latent Size (rgthree)](docs-cn/ports-02.md#node-12) | `Image or Latent Size (rgthree)` | 0 / 0 | `INT` |
| [Image Resize (rgthree)](docs-cn/ports-02.md#node-13) | `Image Resize (rgthree)` | 6 / 0 | `IMAGE` · `INT` |
| [KSampler Config (rgthree)](docs-cn/ports-02.md#node-14) | `KSampler Config (rgthree)` | 5 / 0 | `INT` · `FLOAT` · `COMBO` |
| [Lora Loader Stack (rgthree)](docs-cn/ports-02.md#node-15) | `Lora Loader Stack (rgthree)` | 10 / 0 | `MODEL` · `CLIP` |
| [Power Lora Loader (rgthree)](docs-cn/ports-02.md#node-16) | `Power Lora Loader (rgthree)` | 0 / 2 | `MODEL` · `CLIP` |
| [Power Primitive (rgthree)](docs-cn/ports-02.md#node-17) | `Power Primitive (rgthree)` | 0 / 0 | `*` |
| [Power Prompt (rgthree)](docs-cn/ports-02.md#node-18) | `Power Prompt (rgthree)` | 1 / 5 | `CONDITIONING` · `MODEL` · `CLIP` … |
| [Power Prompt - Simple (rgthree)](docs-cn/ports-02.md#node-19) | `Power Prompt - Simple (rgthree)` | 1 / 3 | `CONDITIONING` · `STRING` |
| [Power Puter (rgthree)](docs-cn/ports-02.md#node-20) | `Power Puter (rgthree)` | 0 / 0 | `*` |
| [SDXL Empty Latent Image (rgthree)](docs-cn/ports-03.md#node-21) | `SDXL Empty Latent Image (rgthree)` | 3 / 0 | `LATENT` · `INT` |
| [SDXL Power Prompt - Positive (rgthree)](docs-cn/ports-03.md#node-22) | `SDXL Power Prompt - Positive (rgthree)` | 2 / 11 | `CONDITIONING` · `MODEL` · `CLIP` … |
| [SDXL Power Prompt - Simple / Negative (rgthree)](docs-cn/ports-03.md#node-23) | `SDXL Power Prompt - Simple / Negative (rgthree)` | 2 / 9 | `CONDITIONING` · `STRING` |
| [Seed (rgthree)](docs-cn/ports-03.md#node-24) | `Seed (rgthree)` | 1 / 0 | `INT` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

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
