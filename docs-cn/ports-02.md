# rgthree-comfy · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Inset Crop (rgthree)](#node-11) | `Image Inset Crop (rgthree)` | 6 / 0 | `IMAGE` |
| [Image or Latent Size (rgthree)](#node-12) | `Image or Latent Size (rgthree)` | 0 / 0 | `INT` |
| [Image Resize (rgthree)](#node-13) | `Image Resize (rgthree)` | 6 / 0 | `IMAGE` · `INT` |
| [KSampler Config (rgthree)](#node-14) | `KSampler Config (rgthree)` | 5 / 0 | `INT` · `FLOAT` · `COMBO` |
| [Lora Loader Stack (rgthree)](#node-15) | `Lora Loader Stack (rgthree)` | 10 / 0 | `MODEL` · `CLIP` |
| [Power Lora Loader (rgthree)](#node-16) | `Power Lora Loader (rgthree)` | 0 / 2 | `MODEL` · `CLIP` |
| [Power Primitive (rgthree)](#node-17) | `Power Primitive (rgthree)` | 0 / 0 | `*` |
| [Power Prompt (rgthree)](#node-18) | `Power Prompt (rgthree)` | 1 / 5 | `CONDITIONING` · `MODEL` · `CLIP` … |
| [Power Prompt - Simple (rgthree)](#node-19) | `Power Prompt - Simple (rgthree)` | 1 / 3 | `CONDITIONING` · `STRING` |
| [Power Puter (rgthree)](#node-20) | `Power Puter (rgthree)` | 0 / 0 | `*` |

<a name="node-11"></a>

### Image Inset Crop (rgthree)

工作流标识 `Image Inset Crop (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Image Inset Crop (rgthree)"]
    A["image · IMAGE<br/>measurement · COMBO<br/>left · INT<br/>right · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `measurement` | `COMBO` | 下拉选项 |
| 必填 | `left` | `INT` | 0 ～ 16384 |
| 必填 | `right` | `INT` | 0 ～ 16384 |
| 必填 | `top` | `INT` | 0 ～ 16384 |
| 必填 | `bottom` | `INT` | 0 ～ 16384 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-12"></a>

### Image or Latent Size (rgthree)

工作流标识 `Image or Latent Size (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Image or Latent Size (rgthree)"]
    N -->|输出| Z["WIDTH · INT<br/>HEIGHT · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `WIDTH` | `INT` | 整数 |
| 输出 2 | `HEIGHT` | `INT` | 整数 |

<a name="node-13"></a>

### Image Resize (rgthree)

工作流标识 `Image Resize (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Image Resize (rgthree)"]
    A["image · IMAGE<br/>measurement · COMBO<br/>width · INT<br/>height · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>WIDTH · INT<br/>HEIGHT · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `measurement` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `fit` | `COMBO` | 下拉选项 |
| 必填 | `method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `WIDTH` | `INT` | 整数 |
| 输出 3 | `HEIGHT` | `INT` | 整数 |

<a name="node-14"></a>

### KSampler Config (rgthree)

工作流标识 `KSampler Config (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["KSampler Config (rgthree)"]
    A["steps_total · INT<br/>refiner_step · INT<br/>cfg · FLOAT<br/>sampler_name · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["STEPS · INT<br/>REFINER_STEP · INT<br/>CFG · FLOAT<br/>SAMPLER · COMBO<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `steps_total` | `INT` | 1 ～ 16384 |
| 必填 | `refiner_step` | `INT` | 1 ～ 16384 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `sampler_name` | `COMBO` | 下拉选项 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 输出 1 | `STEPS` | `INT` | 整数 |
| 输出 2 | `REFINER_STEP` | `INT` | 整数 |
| 输出 3 | `CFG` | `FLOAT` | 浮点数 |
| 输出 4 | `SAMPLER` | `COMBO` | 下拉选项 |
| 输出 5 | `SCHEDULER` | `COMBO` | 下拉选项 |

<a name="node-15"></a>

### Lora Loader Stack (rgthree)

工作流标识 `Lora Loader Stack (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Lora Loader Stack (rgthree)"]
    A["model · MODEL<br/>clip · CLIP<br/>lora_01 · COMBO<br/>strength_01 · FLOAT<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `lora_01` | `COMBO` | 下拉选项 |
| 必填 | `strength_01` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_02` | `COMBO` | 下拉选项 |
| 必填 | `strength_02` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_03` | `COMBO` | 下拉选项 |
| 必填 | `strength_03` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_04` | `COMBO` | 下拉选项 |
| 必填 | `strength_04` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-16"></a>

### Power Lora Loader (rgthree)

工作流标识 `Power Lora Loader (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Power Lora Loader (rgthree)"]
    B["model · MODEL<br/>clip · CLIP"] -->|可选| N
    N -->|输出| Z["MODEL<br/>CLIP"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |

<a name="node-17"></a>

### Power Primitive (rgthree)

工作流标识 `Power Primitive (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Power Primitive (rgthree)"]
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-18"></a>

### Power Prompt (rgthree)

工作流标识 `Power Prompt (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Power Prompt (rgthree)"]
    A["prompt · STRING"] -->|必填| N
    B["opt_model · MODEL<br/>opt_clip · CLIP<br/>insert_lora · COMBO<br/>insert_embedding · COMBO<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["CONDITIONING<br/>MODEL<br/>CLIP<br/>TEXT · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 可选 | `opt_model` | `MODEL` | 扩散模型 |
| 可选 | `opt_clip` | `CLIP` | 文本编码器 |
| 可选 | `insert_lora` | `COMBO` | 下拉选项 |
| 可选 | `insert_embedding` | `COMBO` | 下拉选项 |
| 可选 | `insert_saved` | `COMBO` | 下拉选项 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |
| 输出 2 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 3 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 4 | `TEXT` | `STRING` | 文本 |

<a name="node-19"></a>

### Power Prompt - Simple (rgthree)

工作流标识 `Power Prompt - Simple (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Power Prompt - Simple (rgthree)"]
    A["prompt · STRING"] -->|必填| N
    B["opt_clip · CLIP<br/>insert_embedding · COMBO<br/>insert_saved · COMBO"] -->|可选| N
    N -->|输出| Z["CONDITIONING<br/>TEXT · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `prompt` | `STRING` | 文本 |
| 可选 | `opt_clip` | `CLIP` | 文本编码器 |
| 可选 | `insert_embedding` | `COMBO` | 下拉选项 |
| 可选 | `insert_saved` | `COMBO` | 下拉选项 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |
| 输出 2 | `TEXT` | `STRING` | 文本 |

<a name="node-20"></a>

### Power Puter (rgthree)

工作流标识 `Power Puter (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Power Puter (rgthree)"]
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `*` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
