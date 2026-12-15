# rgthree-comfy · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Any Switch (rgthree)](#node-1) | `Any Switch (rgthree)` | 0 / 0 | `*` |
| [Context (rgthree)](#node-2) | `Context (rgthree)` | 0 / 9 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Big (rgthree)](#node-3) | `Context Big (rgthree)` | 0 / 23 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Merge (rgthree)](#node-4) | `Context Merge (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Merge Big (rgthree)](#node-5) | `Context Merge Big (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Switch (rgthree)](#node-6) | `Context Switch (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Context Switch Big (rgthree)](#node-7) | `Context Switch Big (rgthree)` | 0 / 0 | `RGTHREE_CONTEXT` · `MODEL` · `CLIP` … |
| [Display Any (rgthree)](#node-8) | `Display Any (rgthree)` | 1 / 0 | Output node |
| [Display Int (rgthree)](#node-9) | `Display Int (rgthree)` | 1 / 0 | Output node |
| [Image Comparer (rgthree)](#node-10) | `Image Comparer (rgthree)` | 0 / 2 | `IMAGE` |

<a name="node-1"></a>

### Any Switch (rgthree)

Workflow ID `Any Switch (rgthree)` · Menu `rgthree`

![Any Switch (rgthree) · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `*` | `*` | Wildcard |

<a name="node-2"></a>

### Context (rgthree)

Workflow ID `Context (rgthree)` · Menu `rgthree`

![Context (rgthree) · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `base_ctx` | `RGTHREE_CONTEXT` | — |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `vae` | `VAE` | VAE |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `seed` | `INT` | Connected input |
| Output 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| Output 2 | `MODEL` | `MODEL` | Diffusion model |
| Output 3 | `CLIP` | `CLIP` | Text encoder |
| Output 4 | `VAE` | `VAE` | VAE |
| Output 5 | `POSITIVE` | `CONDITIONING` | Conditioning |
| Output 6 | `NEGATIVE` | `CONDITIONING` | Conditioning |
| Output 7 | `LATENT` | `LATENT` | Latent samples |
| Output 8 | `IMAGE` | `IMAGE` | Image batch |
| Output 9 | `SEED` | `INT` | Integer |

<a name="node-3"></a>

### Context Big (rgthree)

Workflow ID `Context Big (rgthree)` · Menu `rgthree`

![Context Big (rgthree) · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `base_ctx` | `RGTHREE_CONTEXT` | — |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `clip` | `CLIP` | Text encoder |
| Optional | `vae` | `VAE` | VAE |
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Optional | `latent` | `LATENT` | Latent samples |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `seed` | `INT` | Connected input |
| Optional | `steps` | `INT` | Connected input |
| Optional | `step_refiner` | `INT` | Connected input |
| Optional | `cfg` | `FLOAT` | Connected input |
| Optional | `ckpt_name` | `COMBO` | Connected input |
| Optional | `sampler` | `COMBO` | Connected input |
| Optional | `scheduler` | `COMBO` | Connected input |
| Optional | `clip_width` | `INT` | Connected input |
| Optional | `clip_height` | `INT` | Connected input |
| Optional | `text_pos_g` | `STRING` | Connected input |
| Optional | `text_pos_l` | `STRING` | Connected input |
| Optional | `text_neg_g` | `STRING` | Connected input |
| Optional | `text_neg_l` | `STRING` | Connected input |
| Optional | `mask` | `MASK` | Mask |
| Optional | `control_net` | `CONTROL_NET` | ControlNet |
| Output 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| Output 2 | `MODEL` | `MODEL` | Diffusion model |
| Output 3 | `CLIP` | `CLIP` | Text encoder |
| Output 4 | `VAE` | `VAE` | VAE |
| Output 5 | `POSITIVE` | `CONDITIONING` | Conditioning |
| Output 6 | `NEGATIVE` | `CONDITIONING` | Conditioning |
| Output 7 | `LATENT` | `LATENT` | Latent samples |
| Output 8 | `IMAGE` | `IMAGE` | Image batch |
| Output 9 | `SEED` | `INT` | Integer |
| Output 10 | `STEPS` | `INT` | Integer |
| Output 11 | `STEP_REFINER` | `INT` | Integer |
| Output 12 | `CFG` | `FLOAT` | Float |
| Output 13 | `CKPT_NAME` | `COMBO` | Dropdown |
| Output 14 | `SAMPLER` | `COMBO` | Dropdown |
| Output 15 | `SCHEDULER` | `COMBO` | Dropdown |
| Output 16 | `CLIP_WIDTH` | `INT` | Integer |
| Output 17 | `CLIP_HEIGHT` | `INT` | Integer |
| Output 18 | `TEXT_POS_G` | `STRING` | Text |
| Output 19 | `TEXT_POS_L` | `STRING` | Text |
| Output 20 | `TEXT_NEG_G` | `STRING` | Text |
| Output 21 | `TEXT_NEG_L` | `STRING` | Text |
| Output 22 | `MASK` | `MASK` | Mask |
| Output 23 | `CONTROL_NET` | `CONTROL_NET` | ControlNet |

<a name="node-4"></a>

### Context Merge (rgthree)

Workflow ID `Context Merge (rgthree)` · Menu `rgthree`

![Context Merge (rgthree) · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| Output 2 | `MODEL` | `MODEL` | Diffusion model |
| Output 3 | `CLIP` | `CLIP` | Text encoder |
| Output 4 | `VAE` | `VAE` | VAE |
| Output 5 | `POSITIVE` | `CONDITIONING` | Conditioning |
| Output 6 | `NEGATIVE` | `CONDITIONING` | Conditioning |
| Output 7 | `LATENT` | `LATENT` | Latent samples |
| Output 8 | `IMAGE` | `IMAGE` | Image batch |
| Output 9 | `SEED` | `INT` | Integer |

<a name="node-5"></a>

### Context Merge Big (rgthree)

Workflow ID `Context Merge Big (rgthree)` · Menu `rgthree`

![Context Merge Big (rgthree) · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| Output 2 | `MODEL` | `MODEL` | Diffusion model |
| Output 3 | `CLIP` | `CLIP` | Text encoder |
| Output 4 | `VAE` | `VAE` | VAE |
| Output 5 | `POSITIVE` | `CONDITIONING` | Conditioning |
| Output 6 | `NEGATIVE` | `CONDITIONING` | Conditioning |
| Output 7 | `LATENT` | `LATENT` | Latent samples |
| Output 8 | `IMAGE` | `IMAGE` | Image batch |
| Output 9 | `SEED` | `INT` | Integer |
| Output 10 | `STEPS` | `INT` | Integer |
| Output 11 | `STEP_REFINER` | `INT` | Integer |
| Output 12 | `CFG` | `FLOAT` | Float |
| Output 13 | `CKPT_NAME` | `COMBO` | Dropdown |
| Output 14 | `SAMPLER` | `COMBO` | Dropdown |
| Output 15 | `SCHEDULER` | `COMBO` | Dropdown |
| Output 16 | `CLIP_WIDTH` | `INT` | Integer |
| Output 17 | `CLIP_HEIGHT` | `INT` | Integer |
| Output 18 | `TEXT_POS_G` | `STRING` | Text |
| Output 19 | `TEXT_POS_L` | `STRING` | Text |
| Output 20 | `TEXT_NEG_G` | `STRING` | Text |
| Output 21 | `TEXT_NEG_L` | `STRING` | Text |
| Output 22 | `MASK` | `MASK` | Mask |
| Output 23 | `CONTROL_NET` | `CONTROL_NET` | ControlNet |

<a name="node-6"></a>

### Context Switch (rgthree)

Workflow ID `Context Switch (rgthree)` · Menu `rgthree`

![Context Switch (rgthree) · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| Output 2 | `MODEL` | `MODEL` | Diffusion model |
| Output 3 | `CLIP` | `CLIP` | Text encoder |
| Output 4 | `VAE` | `VAE` | VAE |
| Output 5 | `POSITIVE` | `CONDITIONING` | Conditioning |
| Output 6 | `NEGATIVE` | `CONDITIONING` | Conditioning |
| Output 7 | `LATENT` | `LATENT` | Latent samples |
| Output 8 | `IMAGE` | `IMAGE` | Image batch |
| Output 9 | `SEED` | `INT` | Integer |

<a name="node-7"></a>

### Context Switch Big (rgthree)

Workflow ID `Context Switch Big (rgthree)` · Menu `rgthree`

![Context Switch Big (rgthree) · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Output 1 | `CONTEXT` | `RGTHREE_CONTEXT` | — |
| Output 2 | `MODEL` | `MODEL` | Diffusion model |
| Output 3 | `CLIP` | `CLIP` | Text encoder |
| Output 4 | `VAE` | `VAE` | VAE |
| Output 5 | `POSITIVE` | `CONDITIONING` | Conditioning |
| Output 6 | `NEGATIVE` | `CONDITIONING` | Conditioning |
| Output 7 | `LATENT` | `LATENT` | Latent samples |
| Output 8 | `IMAGE` | `IMAGE` | Image batch |
| Output 9 | `SEED` | `INT` | Integer |
| Output 10 | `STEPS` | `INT` | Integer |
| Output 11 | `STEP_REFINER` | `INT` | Integer |
| Output 12 | `CFG` | `FLOAT` | Float |
| Output 13 | `CKPT_NAME` | `COMBO` | Dropdown |
| Output 14 | `SAMPLER` | `COMBO` | Dropdown |
| Output 15 | `SCHEDULER` | `COMBO` | Dropdown |
| Output 16 | `CLIP_WIDTH` | `INT` | Integer |
| Output 17 | `CLIP_HEIGHT` | `INT` | Integer |
| Output 18 | `TEXT_POS_G` | `STRING` | Text |
| Output 19 | `TEXT_POS_L` | `STRING` | Text |
| Output 20 | `TEXT_NEG_G` | `STRING` | Text |
| Output 21 | `TEXT_NEG_L` | `STRING` | Text |
| Output 22 | `MASK` | `MASK` | Mask |
| Output 23 | `CONTROL_NET` | `CONTROL_NET` | ControlNet |

<a name="node-8"></a>

### Display Any (rgthree)

Workflow ID `Display Any (rgthree)` · Menu `rgthree`

![Display Any (rgthree) · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `source` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-9"></a>

### Display Int (rgthree)

Workflow ID `Display Int (rgthree)` · Menu `rgthree`

![Display Int (rgthree) · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `INT` | Connected input |

This node can serve as a workflow output.

<a name="node-10"></a>

### Image Comparer (rgthree)

Workflow ID `Image Comparer (rgthree)` · Menu `rgthree`

![Image Comparer (rgthree) · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `image_a` | `IMAGE` | Image batch |
| Optional | `image_b` | `IMAGE` | Image batch |
| Output 1 | `images` | `IMAGE` | Image batch |

This node can serve as a workflow output.

[Node index](nodes.md) · [Next](ports-02.md)
