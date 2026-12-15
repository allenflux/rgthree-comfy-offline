# rgthree-comfy · 节点索引

[返回项目首页](../README.md) · [English](../docs-en/nodes.md)

按 ComfyUI 菜单分组。点击节点名查看接线图、参数和输出。导入 API 工作流时请使用 `class_type` 列中的标识。

接线图用实线表示必填输入和输出，虚线表示可选输入。每组最多画出四个端口，完整顺序见图下方的表格。

<a name="group-1"></a>

### rgthree

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Any Switch (rgthree)](ports-01.md#node-1) | `Any Switch (rgthree)` | 0 / 0 | `*` |
| [Context (rgthree)](ports-01.md#node-2) | `Context (rgthree)` | 0 / 9 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Big (rgthree)](ports-01.md#node-3) | `Context Big (rgthree)` | 0 / 23 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Merge (rgthree)](ports-01.md#node-4) | `Context Merge (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Merge Big (rgthree)](ports-01.md#node-5) | `Context Merge Big (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Switch (rgthree)](ports-01.md#node-6) | `Context Switch (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Switch Big (rgthree)](ports-01.md#node-7) | `Context Switch Big (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Display Any (rgthree)](ports-01.md#node-8) | `Display Any (rgthree)` | 1 / 0 | 执行终点 |
| [Display Int (rgthree)](ports-01.md#node-9) | `Display Int (rgthree)` | 1 / 0 | 执行终点 |
| [Image Comparer (rgthree)](ports-01.md#node-10) | `Image Comparer (rgthree)` | 0 / 2 | `IMAGE` |
| [Image Inset Crop (rgthree)](ports-02.md#node-11) | `Image Inset Crop (rgthree)` | 6 / 0 | `IMAGE` |
| [Image or Latent Size (rgthree)](ports-02.md#node-12) | `Image or Latent Size (rgthree)` | 0 / 0 | `INT` |
| [Image Resize (rgthree)](ports-02.md#node-13) | `Image Resize (rgthree)` | 6 / 0 | `IMAGE` · `INT` |
| [KSampler Config (rgthree)](ports-02.md#node-14) | `KSampler Config (rgthree)` | 5 / 0 | `INT` · `FLOAT` · `COMBO` |
| [Lora Loader Stack (rgthree)](ports-02.md#node-15) | `Lora Loader Stack (rgthree)` | 10 / 0 | `MODEL` · `CLIP` |
| [Power Lora Loader (rgthree)](ports-02.md#node-16) | `Power Lora Loader (rgthree)` | 0 / 2 | `MODEL` · `CLIP` |
| [Power Primitive (rgthree)](ports-02.md#node-17) | `Power Primitive (rgthree)` | 0 / 0 | `*` |
| [Power Prompt (rgthree)](ports-02.md#node-18) | `Power Prompt (rgthree)` | 1 / 5 | `CONDITIONING` · `MODEL` · `CLIP` … |
| [Power Prompt - Simple (rgthree)](ports-02.md#node-19) | `Power Prompt - Simple (rgthree)` | 1 / 3 | `CONDITIONING` · `STRING` |
| [Power Puter (rgthree)](ports-02.md#node-20) | `Power Puter (rgthree)` | 0 / 0 | `*` |
| [SDXL Empty Latent Image (rgthree)](ports-03.md#node-21) | `SDXL Empty Latent Image (rgthree)` | 3 / 0 | `LATENT` · `INT` |
| [SDXL Power Prompt - Positive (rgthree)](ports-03.md#node-22) | `SDXL Power Prompt - Positive (rgthree)` | 2 / 11 | `CONDITIONING` · `MODEL` · `CLIP` … |
| [SDXL Power Prompt - Simple / Negative (rgthree)](ports-03.md#node-23) | `SDXL Power Prompt - Simple / Negative (rgthree)` | 2 / 9 | `CONDITIONING` · `STRING` |
| [Seed (rgthree)](ports-03.md#node-24) | `Seed (rgthree)` | 1 / 0 | `INT` |
