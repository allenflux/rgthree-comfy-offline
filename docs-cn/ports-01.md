# rgthree-comfy · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Any Switch (rgthree)](#node-1) | `Any Switch (rgthree)` | 0 / 0 | `*` |
| [Context (rgthree)](#node-2) | `Context (rgthree)` | 0 / 9 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Big (rgthree)](#node-3) | `Context Big (rgthree)` | 0 / 23 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Merge (rgthree)](#node-4) | `Context Merge (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Merge Big (rgthree)](#node-5) | `Context Merge Big (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Switch (rgthree)](#node-6) | `Context Switch (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Switch Big (rgthree)](#node-7) | `Context Switch Big (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Display Any (rgthree)](#node-8) | `Display Any (rgthree)` | 1 / 0 | 执行终点 |
| [Display Int (rgthree)](#node-9) | `Display Int (rgthree)` | 1 / 0 | 执行终点 |
| [Image Comparer (rgthree)](#node-10) | `Image Comparer (rgthree)` | 0 / 2 | `IMAGE` |

<a name="node-1"></a>

### Any Switch (rgthree)

工作流标识 `Any Switch (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Any Switch (rgthree)"]
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-2"></a>

### Context (rgthree)

工作流标识 `Context (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Context (rgthree)"]
    B["base_ctx · RGTHREE_CONTEXT<br/>model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>另有 5 项"] -->|可选| N
    N -->|输出| Z["CONTEXT · RGTHREE_CONTEXT<br/>MODEL<br/>CLIP<br/>VAE<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `base_ctx` | `RGTHREE_CONTEXT` | — |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `seed` | `INT` | 接线输入 |
| 输出 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| 输出 2 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 3 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 4 | `VAE` | `VAE` | 图像编解码器 |
| 输出 5 | `POSITIVE` | `CONDITIONING` | 条件数据 |
| 输出 6 | `NEGATIVE` | `CONDITIONING` | 条件数据 |
| 输出 7 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 8 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 9 | `SEED` | `INT` | 整数 |

<a name="node-3"></a>

### Context Big (rgthree)

工作流标识 `Context Big (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Context Big (rgthree)"]
    B["base_ctx · RGTHREE_CONTEXT<br/>model · MODEL<br/>clip · CLIP<br/>vae · VAE<br/>另有 19 项"] -->|可选| N
    N -->|输出| Z["CONTEXT · RGTHREE_CONTEXT<br/>MODEL<br/>CLIP<br/>VAE<br/>另有 19 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `base_ctx` | `RGTHREE_CONTEXT` | — |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `clip` | `CLIP` | 文本编码器 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `seed` | `INT` | 接线输入 |
| 可选 | `steps` | `INT` | 接线输入 |
| 可选 | `step_refiner` | `INT` | 接线输入 |
| 可选 | `cfg` | `FLOAT` | 接线输入 |
| 可选 | `ckpt_name` | `COMBO` | 接线输入 |
| 可选 | `sampler` | `COMBO` | 接线输入 |
| 可选 | `scheduler` | `COMBO` | 接线输入 |
| 可选 | `clip_width` | `INT` | 接线输入 |
| 可选 | `clip_height` | `INT` | 接线输入 |
| 可选 | `text_pos_g` | `STRING` | 接线输入 |
| 可选 | `text_pos_l` | `STRING` | 接线输入 |
| 可选 | `text_neg_g` | `STRING` | 接线输入 |
| 可选 | `text_neg_l` | `STRING` | 接线输入 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `control_net` | `CONTROL_NET` | 控制网络 |
| 输出 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| 输出 2 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 3 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 4 | `VAE` | `VAE` | 图像编解码器 |
| 输出 5 | `POSITIVE` | `CONDITIONING` | 条件数据 |
| 输出 6 | `NEGATIVE` | `CONDITIONING` | 条件数据 |
| 输出 7 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 8 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 9 | `SEED` | `INT` | 整数 |
| 输出 10 | `STEPS` | `INT` | 整数 |
| 输出 11 | `STEP_REFINER` | `INT` | 整数 |
| 输出 12 | `CFG` | `FLOAT` | 浮点数 |
| 输出 13 | `CKPT_NAME` | `COMBO` | 下拉选项 |
| 输出 14 | `SAMPLER` | `COMBO` | 下拉选项 |
| 输出 15 | `SCHEDULER` | `COMBO` | 下拉选项 |
| 输出 16 | `CLIP_WIDTH` | `INT` | 整数 |
| 输出 17 | `CLIP_HEIGHT` | `INT` | 整数 |
| 输出 18 | `TEXT_POS_G` | `STRING` | 文本 |
| 输出 19 | `TEXT_POS_L` | `STRING` | 文本 |
| 输出 20 | `TEXT_NEG_G` | `STRING` | 文本 |
| 输出 21 | `TEXT_NEG_L` | `STRING` | 文本 |
| 输出 22 | `MASK` | `MASK` | 遮罩 |
| 输出 23 | `CONTROL_NET` | `CONTROL_NET` | 控制网络 |

<a name="node-4"></a>

### Context Merge (rgthree)

工作流标识 `Context Merge (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Context Merge (rgthree)"]
    N -->|输出| Z["CONTEXT · RGTHREE_CONTEXT<br/>MODEL<br/>CLIP<br/>VAE<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| 输出 2 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 3 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 4 | `VAE` | `VAE` | 图像编解码器 |
| 输出 5 | `POSITIVE` | `CONDITIONING` | 条件数据 |
| 输出 6 | `NEGATIVE` | `CONDITIONING` | 条件数据 |
| 输出 7 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 8 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 9 | `SEED` | `INT` | 整数 |

<a name="node-5"></a>

### Context Merge Big (rgthree)

工作流标识 `Context Merge Big (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Context Merge Big (rgthree)"]
    N -->|输出| Z["CONTEXT · RGTHREE_CONTEXT<br/>MODEL<br/>CLIP<br/>VAE<br/>另有 19 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| 输出 2 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 3 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 4 | `VAE` | `VAE` | 图像编解码器 |
| 输出 5 | `POSITIVE` | `CONDITIONING` | 条件数据 |
| 输出 6 | `NEGATIVE` | `CONDITIONING` | 条件数据 |
| 输出 7 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 8 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 9 | `SEED` | `INT` | 整数 |
| 输出 10 | `STEPS` | `INT` | 整数 |
| 输出 11 | `STEP_REFINER` | `INT` | 整数 |
| 输出 12 | `CFG` | `FLOAT` | 浮点数 |
| 输出 13 | `CKPT_NAME` | `COMBO` | 下拉选项 |
| 输出 14 | `SAMPLER` | `COMBO` | 下拉选项 |
| 输出 15 | `SCHEDULER` | `COMBO` | 下拉选项 |
| 输出 16 | `CLIP_WIDTH` | `INT` | 整数 |
| 输出 17 | `CLIP_HEIGHT` | `INT` | 整数 |
| 输出 18 | `TEXT_POS_G` | `STRING` | 文本 |
| 输出 19 | `TEXT_POS_L` | `STRING` | 文本 |
| 输出 20 | `TEXT_NEG_G` | `STRING` | 文本 |
| 输出 21 | `TEXT_NEG_L` | `STRING` | 文本 |
| 输出 22 | `MASK` | `MASK` | 遮罩 |
| 输出 23 | `CONTROL_NET` | `CONTROL_NET` | 控制网络 |

<a name="node-6"></a>

### Context Switch (rgthree)

工作流标识 `Context Switch (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Context Switch (rgthree)"]
    N -->|输出| Z["CONTEXT · RGTHREE_CONTEXT<br/>MODEL<br/>CLIP<br/>VAE<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| 输出 2 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 3 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 4 | `VAE` | `VAE` | 图像编解码器 |
| 输出 5 | `POSITIVE` | `CONDITIONING` | 条件数据 |
| 输出 6 | `NEGATIVE` | `CONDITIONING` | 条件数据 |
| 输出 7 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 8 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 9 | `SEED` | `INT` | 整数 |

<a name="node-7"></a>

### Context Switch Big (rgthree)

工作流标识 `Context Switch Big (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Context Switch Big (rgthree)"]
    N -->|输出| Z["CONTEXT · RGTHREE_CONTEXT<br/>MODEL<br/>CLIP<br/>VAE<br/>另有 19 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 输出 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| 输出 2 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 3 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 4 | `VAE` | `VAE` | 图像编解码器 |
| 输出 5 | `POSITIVE` | `CONDITIONING` | 条件数据 |
| 输出 6 | `NEGATIVE` | `CONDITIONING` | 条件数据 |
| 输出 7 | `LATENT` | `LATENT` | 潜空间样本 |
| 输出 8 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 9 | `SEED` | `INT` | 整数 |
| 输出 10 | `STEPS` | `INT` | 整数 |
| 输出 11 | `STEP_REFINER` | `INT` | 整数 |
| 输出 12 | `CFG` | `FLOAT` | 浮点数 |
| 输出 13 | `CKPT_NAME` | `COMBO` | 下拉选项 |
| 输出 14 | `SAMPLER` | `COMBO` | 下拉选项 |
| 输出 15 | `SCHEDULER` | `COMBO` | 下拉选项 |
| 输出 16 | `CLIP_WIDTH` | `INT` | 整数 |
| 输出 17 | `CLIP_HEIGHT` | `INT` | 整数 |
| 输出 18 | `TEXT_POS_G` | `STRING` | 文本 |
| 输出 19 | `TEXT_POS_L` | `STRING` | 文本 |
| 输出 20 | `TEXT_NEG_G` | `STRING` | 文本 |
| 输出 21 | `TEXT_NEG_L` | `STRING` | 文本 |
| 输出 22 | `MASK` | `MASK` | 遮罩 |
| 输出 23 | `CONTROL_NET` | `CONTROL_NET` | 控制网络 |

<a name="node-8"></a>

### Display Any (rgthree)

工作流标识 `Display Any (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Display Any (rgthree)"]
    A["source · *"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `source` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-9"></a>

### Display Int (rgthree)

工作流标识 `Display Int (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Display Int (rgthree)"]
    A["input · INT"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `INT` | 接线输入 |

可作为工作流执行终点。

<a name="node-10"></a>

### Image Comparer (rgthree)

工作流标识 `Image Comparer (rgthree)`　·　菜单 `rgthree`

```mermaid
flowchart LR
    N["Image Comparer (rgthree)"]
    B["image_a · IMAGE<br/>image_b · IMAGE"] -->|可选| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image_a` | `IMAGE` | 图像批次 |
| 可选 | `image_b` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
