"""Select an edit-bounded motion prefix and its actual final image."""


class MotionHandoff:
    RETURN_TYPES = ("IMAGE", "IMAGE", "INT", "INT")
    RETURN_NAMES = ("anchor", "motion_reference", "first_index", "anchor_index")
    FUNCTION = "extract"
    CATEGORY = "shot tools/continuity"

    @classmethod
    def INPUT_TYPES(cls):
        return {"required": {"frames": ("IMAGE",),
                             "in_frame": ("INT", {"default": 0, "min": 0}),
                             "out_exclusive": ("INT", {"default": -1, "min": -1}),
                             "context_frames": ("INT", {"default": 9, "min": 2, "max": 97})}}

    def extract(self, frames, in_frame, out_exclusive, context_frames):
        if frames.ndim != 4 or frames.shape[-1] != 3:
            raise ValueError("Expected an RGB IMAGE sequence in presentation order")
        end = len(frames) if out_exclusive == -1 else out_exclusive
        if not (0 <= in_frame < end <= len(frames) and 2 <= context_frames <= 97):
            raise ValueError("Invalid source range or context length")
        start = max(in_frame, end - context_frames)
        if end - start < 2:
            raise ValueError("Need two real frames; do not loop or hold")
        return frames[end-1:end], frames[start:end], start, end-1


NODE_CLASS_MAPPINGS = {"DramaMotionHandoff": MotionHandoff}
NODE_DISPLAY_NAME_MAPPINGS = {"DramaMotionHandoff": "Motion Handoff (Cut Range)"}
