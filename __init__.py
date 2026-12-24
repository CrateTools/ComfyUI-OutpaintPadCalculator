import math


class OutpaintPadCalculator:
    """
    Outpaint Pad Calculator
    Developer: CrateTools
    License: MIT (fully commercial use and open source)

    Takes a single IMAGE input, reads its width and height internally
    (equivalent to ComfyUI's native "Get Image Size" node), and outputs
    centered padding values (left, top, right, bottom) needed to extend
    the image to the selected target aspect ratio without scaling.
    """

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "aspect_ratio": ([
                    "16:9",
                    "4:3",
                    "1:1",
                    "3:2",
                    "2:3",
                    "9:16",
                    "21:9",
                    "2.35:1",
                    "2.39:1",
                    "2.40:1",
                    "5:4",
                    "16:10",
                    "3:4",
                    "4:5",
                    "5:3",
                    "18:9",
                    "19.5:9",
                    "2:1",
                    "32:9",
                    "1.85:1"
                ],),
            }
        }

    RETURN_TYPES = ("INT", "INT", "INT", "INT")
    RETURN_NAMES = ("left", "top", "right", "bottom")
    FUNCTION = "calculate"
    CATEGORY = "image/padding"

    def calculate(self, image, aspect_ratio):
        # Get image size internally (same as native "Get Image Size" node)
        # ComfyUI IMAGE tensor shape: [batch, height, width, channels]
        height = image.shape[1]
        width = image.shape[2]

        # Convert aspect ratio string to float
        if ":" in aspect_ratio:
            w_str, h_str = aspect_ratio.split(":")
            target_ratio = float(w_str) / float(h_str)
        else:
            target_ratio = float(aspect_ratio)

        # Calculate target dimensions without scaling the original
        target_w = max(width, math.ceil(height * target_ratio))
        target_h = max(height, math.ceil(width / target_ratio))

        # Calculate padding (centered)
        pad_w = target_w - width
        pad_h = target_h - height

        left   = pad_w // 2
        right  = pad_w - left
        top    = pad_h // 2
        bottom = pad_h - top

        return (left, top, right, bottom)


NODE_CLASS_MAPPINGS = {
    "OutpaintPadCalculator": OutpaintPadCalculator
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "OutpaintPadCalculator": "Outpaint Pad Calculator (CrateTools)"
}