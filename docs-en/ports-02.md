# rgthree-comfy · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `Image Inset Crop (rgthree)` · Menu `rgthree`

![Image Inset Crop (rgthree) · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `measurement` | `COMBO` | Dropdown |
| Required | `left` | `INT` | 0 to 16384 |
| Required | `right` | `INT` | 0 to 16384 |
| Required | `top` | `INT` | 0 to 16384 |
| Required | `bottom` | `INT` | 0 to 16384 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-12"></a>

### Image or Latent Size (rgthree)

Workflow ID `Image or Latent Size (rgthree)` · Menu `rgthree`

![Image or Latent Size (rgthree) · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `WIDTH` | `INT` | Integer |
| Output 2 | `HEIGHT` | `INT` | Integer |

<a name="node-13"></a>

### Image Resize (rgthree)

Workflow ID `Image Resize (rgthree)` · Menu `rgthree`

![Image Resize (rgthree) · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `measurement` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `fit` | `COMBO` | Dropdown |
| Required | `method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `WIDTH` | `INT` | Integer |
| Output 3 | `HEIGHT` | `INT` | Integer |

<a name="node-14"></a>

### KSampler Config (rgthree)

Workflow ID `KSampler Config (rgthree)` · Menu `rgthree`

![KSampler Config (rgthree) · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `steps_total` | `INT` | 1 to 16384 |
| Required | `refiner_step` | `INT` | 1 to 16384 |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `sampler_name` | `COMBO` | Dropdown |
| Required | `scheduler` | `COMBO` | Dropdown |
| Output 1 | `STEPS` | `INT` | Integer |
| Output 2 | `REFINER_STEP` | `INT` | Integer |
| Output 3 | `CFG` | `FLOAT` | Float |
| Output 4 | `SAMPLER` | `COMBO` | Dropdown |
| Output 5 | `SCHEDULER` | `COMBO` | Dropdown |

<a name="node-15"></a>

### Lora Loader Stack (rgthree)

Workflow ID `Lora Loader Stack (rgthree)` · Menu `rgthree`

![Lora Loader Stack (rgthree) · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `lora_01` | `COMBO` | Dropdown |
| Required | `strength_01` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_02` | `COMBO` | Dropdown |
| Required | `strength_02` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_03` | `COMBO` | Dropdown |
| Required | `strength_03` | `FLOAT` | -10.0 to 10.0 |
| Required | `lora_04` | `COMBO` | Dropdown |
| Required | `strength_04` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |

<a name="node-16"></a>

### Power Lora Loader (rgthree)

Workflow ID `Power Lora Loader (rgthree)` · Menu `rgthree`

![Power Lora Loader (rgthree) · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `clip` | `CLIP` | Text encoder |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |

<a name="node-17"></a>

### Power Primitive (rgthree)

Workflow ID `Power Primitive (rgthree)` · Menu `rgthree`

![Power Primitive (rgthree) · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `*` | `*` | Wildcard |

<a name="node-18"></a>

### Power Prompt (rgthree)

Workflow ID `Power Prompt (rgthree)` · Menu `rgthree`

![Power Prompt (rgthree) · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Optional | `opt_model` | `MODEL` | Diffusion model |
| Optional | `opt_clip` | `CLIP` | Text encoder |
| Optional | `insert_lora` | `COMBO` | Dropdown |
| Optional | `insert_embedding` | `COMBO` | Dropdown |
| Optional | `insert_saved` | `COMBO` | Dropdown |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |
| Output 2 | `MODEL` | `MODEL` | Diffusion model |
| Output 3 | `CLIP` | `CLIP` | Text encoder |
| Output 4 | `TEXT` | `STRING` | Text |

<a name="node-19"></a>

### Power Prompt - Simple (rgthree)

Workflow ID `Power Prompt - Simple (rgthree)` · Menu `rgthree`

![Power Prompt - Simple (rgthree) · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt` | `STRING` | Text |
| Optional | `opt_clip` | `CLIP` | Text encoder |
| Optional | `insert_embedding` | `COMBO` | Dropdown |
| Optional | `insert_saved` | `COMBO` | Dropdown |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |
| Output 2 | `TEXT` | `STRING` | Text |

<a name="node-20"></a>

### Power Puter (rgthree)

Workflow ID `Power Puter (rgthree)` · Menu `rgthree`

![Power Puter (rgthree) · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `*` | `*` | Wildcard |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
