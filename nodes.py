"""
ComfyUI_C0SM0S_Nodes - 节点定义
"""

# ====== 工具节点：Hello World（示例） ======
class C0SM0S_HelloWorld:
    """
    这是一个简单的示例节点，用来验证节点包加载正常
    """
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {"default": "Hello from C0SM0S!", "multiline": False}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("output",)
    FUNCTION = "hello"
    CATEGORY = "C0SM0S/工具"

    def hello(self, text):
        return (f"[C0SM0S] {text}",)


# ====== 节点映射 ======
NODE_CLASS_MAPPINGS = {
    "C0SM0S_HelloWorld": C0SM0S_HelloWorld,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "C0SM0S_HelloWorld": "🪐 C0SM0S Hello World",
}
