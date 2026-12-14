# rgthree-comfy · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [SDXL Empty Latent Image (rgthree)](#node-21) | `SDXL Empty Latent Image (rgthree)` | 3 / 0 | `LATENT` · `INT` |
| [SDXL Power Prompt - Positive (rgthree)](#node-22) | `SDXL Power Prompt - Positive (rgthree)` | 2 / 11 | `CONDITIONING` · `MODEL` · `CLIP` … |
| [SDXL Power Prompt - Simple / Negative (rgthree)](#node-23) | `SDXL Power Prompt - Simple / Negative (rgthree)` | 2 / 9 | `CONDITIONING` · `STRING` |
| [Seed (rgthree)](#node-24) | `Seed (rgthree)` | 1 / 0 | `INT` |

<a name="node-21"></a>

### SDXL Empty Latent Image (rgthree)

工作流标识 `SDXL Empty Latent Image (rgthree)`　·　菜单 `rgthree`

![SDXL Empty Latent Image (rgthree) · 接线图](art/node-021.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dimensions` | `COMBO` | 下拉选项 |
| 必填 | `clip_scale` | `FLOAT` | 1.0 ～ 10.0 |
| 必填 | `batch_size` | `INT` | 1 ～ 64 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 2 | `CLIP_WIDTH` | `INT` | 整数 |
| 输出 3 | `CLIP_HEIGHT` | `INT` | 整数 |

<a name="node-22"></a>

### SDXL Power Prompt - Positive (rgthree)

工作流标识 `SDXL Power Prompt - Positive (rgthree)`　·　菜单 `rgthree`

![SDXL Power Prompt - Positive (rgthree) · 接线图](art/node-022.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt_g` | `STRING` | 文本 |
| 必填 | `prompt_l` | `STRING` | 文本 |
| 可选 | `opt_model` | `MODEL` | 扩散模型 |
| 可选 | `opt_clip` | `CLIP` | 文本编码器 |
| 可选 | `opt_clip_width` | `INT` | 接线输入 |
| 可选 | `opt_clip_height` | `INT` | 接线输入 |
| 可选 | `insert_lora` | `COMBO` | 下拉选项 |
| 可选 | `insert_embedding` | `COMBO` | 下拉选项 |
| 可选 | `insert_saved` | `COMBO` | 下拉选项 |
| 可选 | `target_width` | `INT` | -1 ～ 16384 |
| 可选 | `target_height` | `INT` | -1 ～ 16384 |
| 可选 | `crop_width` | `INT` | -1 ～ 16384 |
| 可选 | `crop_height` | `INT` | -1 ～ 16384 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |
| 输出 2 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 3 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 4 | `TEXT_G` | `STRING` | 文本 |
| 输出 5 | `TEXT_L` | `STRING` | 文本 |

<a name="node-23"></a>

### SDXL Power Prompt - Simple / Negative (rgthree)

工作流标识 `SDXL Power Prompt - Simple / Negative (rgthree)`　·　菜单 `rgthree`

![SDXL Power Prompt - Simple / Negative (rgthree) · 接线图](art/node-023.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt_g` | `STRING` | 文本 |
| 必填 | `prompt_l` | `STRING` | 文本 |
| 可选 | `opt_clip` | `CLIP` | 文本编码器 |
| 可选 | `opt_clip_width` | `INT` | 接线输入 |
| 可选 | `opt_clip_height` | `INT` | 接线输入 |
| 可选 | `insert_embedding` | `COMBO` | 下拉选项 |
| 可选 | `insert_saved` | `COMBO` | 下拉选项 |
| 可选 | `target_width` | `INT` | -1 ～ 16384 |
| 可选 | `target_height` | `INT` | -1 ～ 16384 |
| 可选 | `crop_width` | `INT` | -1 ～ 16384 |
| 可选 | `crop_height` | `INT` | -1 ～ 16384 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |
| 输出 2 | `TEXT_G` | `STRING` | 文本 |
| 输出 3 | `TEXT_L` | `STRING` | 文本 |

<a name="node-24"></a>

### Seed (rgthree)

工作流标识 `Seed (rgthree)`　·　菜单 `rgthree`

![Seed (rgthree) · 接线图](art/node-024.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `SEED` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)
