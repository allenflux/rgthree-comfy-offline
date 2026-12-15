# rgthree-comfy

[简体中文](README.md) · English

## About

Route shared model and sampling settings through a workflow with Context nodes. Switch between branches and compare decoded images on the canvas.

**Features**

- Shared context for models, CLIP, VAE, conditioning and seeds
- Switching and merging across context branches
- Interactive comparison of two images

<a name="catalog"></a>

[Browse all 24 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Compare two sampling branches on the canvas</summary>

1. Collect model and sampling settings.
2. Create two parameter branches.
3. Sample and decode both branches.
4. Compare images on the canvas.

Nodes · [Context (rgthree)](docs-en/ports-01.md#node-2) · [Image Comparer (rgthree)](docs-en/ports-01.md#node-10)

![Compare two sampling branches on the canvas (Chinese diagram)](docs-cn/art/workflow.svg)

![Context (rgthree) wiring diagram](docs-cn/art/node-002.svg)

</details>

<details>
<summary>Crop equal margins</summary>

The crop removes `8` pixels from each edge of a `96 × 64` image.

Example node · [Image Inset Crop (rgthree)](docs-en/ports-02.md#node-11)

![Crop equal margins](docs-cn/art/node-011.svg)

</details>

## ComfyUI workflow

[Crop equal margins · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/125-inset-crop.json)

The preview should measure `80 × 48` pixels.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install rgthree-comfy-offline@1.0.2 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Image Comparer (rgthree)`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
