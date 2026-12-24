<img width="1435" height="809" alt="outpaint pad calculator" src="https://github.com/user-attachments/assets/a5c39126-6be4-4031-a4a6-2e2d4ef65507" />
# Outpaint Pad Calculator

A ComfyUI custom node that calculates centered padding values for outpainting
an image to a target aspect ratio — without scaling the original image.

**Developer:** CrateTools
**License:** MIT — fully open source and free for commercial use.

---

## What it does

Give it an image and a target aspect ratio. It reads the image size internally
(no manual width/height inputs) and outputs four padding values:

- `left`
- `top`
- `right`
- `bottom`

Feed those into your pad/crop node downstream to extend the canvas beyond the
original frame, keeping the source image centered and unscaled.

The calculation never downscales: the target canvas is only ever grown on the
axis that needs it, so your original pixels stay intact.

---

## Installation

1. Navigate to your ComfyUI custom nodes folder:

2. Clone this repository: git clone https://github.com/CrateTools/OutpaintPadCalculator.git

(Or download into `ComfyUI\custom_nodes\OutpaintPadCalculator`.)

3. Make sure the folder contains `__init__.py`. ComfyUI only loads directories
that have one.

4. Restart ComfyUI.

If you have **ComfyUI-Manager** installed, just click **Restart** in the
Manager panel. Otherwise close and relaunch ComfyUI.

---

## Usage

1. Add the node: **Outpaint Pad Calculator (CrateTools)**
(category: `image/padding`).
2. Connect your image to the `image` input.
3. Pick a target `aspect_ratio`.
4. Connect `left`, `top`, `right`, `bottom` to your padding node.

### Inputs

| Name | Type | Description |
|------|------|-------------|
| `image` | IMAGE | Source image. Size is read automatically. |
| `aspect_ratio` | List | Target aspect ratio (16:9, 4:3, 1:1, 9:16, 21:9, etc.) |

### Outputs

| Name | Type | Description |
|------|------|-------------|
| `left` | INT | Left padding in pixels |
| `top` | INT | Top padding in pixels |
| `right` | INT | Right padding in pixels |
| `bottom` | INT | Bottom padding in pixels |

---

## Supported aspect ratios

`16:9`, `4:3`, `1:1`, `3:2`, `2:3`, `9:16`, `21:9`, `2.35:1`, `2.39:1`,
`2.40:1`, `5:4`, `16:10`, `3:4`, `4:5`, `5:3`, `18:9`, `19.5:9`, `2:1`,
`32:9`, `1.85:1`

---

## License

MIT License. See [LICENSE](LICENSE).

You are free to use, modify, redistribute, and sell this software, including
for commercial purposes. The only requirement is that the copyright and
permission notice are included. See the LICENSE file for full terms.

---

## Author

**CrateTools**
