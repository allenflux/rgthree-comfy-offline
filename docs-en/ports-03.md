# rgthree-comfy · Node reference

[Node index](nodes.md) · [Previous](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [SDXL Empty Latent Image (rgthree)](#node-21) | `SDXL Empty Latent Image (rgthree)` | 3 / 0 | `LATENT` · `INT` |
| [SDXL Power Prompt - Positive (rgthree)](#node-22) | `SDXL Power Prompt - Positive (rgthree)` | 2 / 11 | `CONDITIONING` · `MODEL` · `CLIP` … |
| [SDXL Power Prompt - Simple / Negative (rgthree)](#node-23) | `SDXL Power Prompt - Simple / Negative (rgthree)` | 2 / 9 | `CONDITIONING` · `STRING` |
| [Seed (rgthree)](#node-24) | `Seed (rgthree)` | 1 / 0 | `INT` |

<a name="node-21"></a>

### SDXL Empty Latent Image (rgthree)

Workflow ID `SDXL Empty Latent Image (rgthree)` · Menu `rgthree`

![SDXL Empty Latent Image (rgthree) · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dimensions` | `COMBO` | Dropdown |
| Required | `clip_scale` | `FLOAT` | 1.0 to 10.0 |
| Required | `batch_size` | `INT` | 1 to 64 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |
| Output 2 | `CLIP_WIDTH` | `INT` | Integer |
| Output 3 | `CLIP_HEIGHT` | `INT` | Integer |

<a name="node-22"></a>

### SDXL Power Prompt - Positive (rgthree)

Workflow ID `SDXL Power Prompt - Positive (rgthree)` · Menu `rgthree`

![SDXL Power Prompt - Positive (rgthree) · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt_g` | `STRING` | Text |
| Required | `prompt_l` | `STRING` | Text |
| Optional | `opt_model` | `MODEL` | Diffusion model |
| Optional | `opt_clip` | `CLIP` | Text encoder |
| Optional | `opt_clip_width` | `INT` | Connected input |
| Optional | `opt_clip_height` | `INT` | Connected input |
| Optional | `insert_lora` | `COMBO` | Dropdown |
| Optional | `insert_embedding` | `COMBO` | Dropdown |
| Optional | `insert_saved` | `COMBO` | Dropdown |
| Optional | `target_width` | `INT` | -1 to 16384 |
| Optional | `target_height` | `INT` | -1 to 16384 |
| Optional | `crop_width` | `INT` | -1 to 16384 |
| Optional | `crop_height` | `INT` | -1 to 16384 |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |
| Output 2 | `MODEL` | `MODEL` | Diffusion model |
| Output 3 | `CLIP` | `CLIP` | Text encoder |
| Output 4 | `TEXT_G` | `STRING` | Text |
| Output 5 | `TEXT_L` | `STRING` | Text |

<a name="node-23"></a>

### SDXL Power Prompt - Simple / Negative (rgthree)

Workflow ID `SDXL Power Prompt - Simple / Negative (rgthree)` · Menu `rgthree`

![SDXL Power Prompt - Simple / Negative (rgthree) · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `prompt_g` | `STRING` | Text |
| Required | `prompt_l` | `STRING` | Text |
| Optional | `opt_clip` | `CLIP` | Text encoder |
| Optional | `opt_clip_width` | `INT` | Connected input |
| Optional | `opt_clip_height` | `INT` | Connected input |
| Optional | `insert_embedding` | `COMBO` | Dropdown |
| Optional | `insert_saved` | `COMBO` | Dropdown |
| Optional | `target_width` | `INT` | -1 to 16384 |
| Optional | `target_height` | `INT` | -1 to 16384 |
| Optional | `crop_width` | `INT` | -1 to 16384 |
| Optional | `crop_height` | `INT` | -1 to 16384 |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |
| Output 2 | `TEXT_G` | `STRING` | Text |
| Output 3 | `TEXT_L` | `STRING` | Text |

<a name="node-24"></a>

### Seed (rgthree)

Workflow ID `Seed (rgthree)` · Menu `rgthree`

![Seed (rgthree) · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `seed` | `INT` | Integer |
| Output 1 | `SEED` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-02.md)
