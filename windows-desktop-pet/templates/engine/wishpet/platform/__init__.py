import sys


def select_adapter(system=None):
    system = sys.platform if system is None else system
    if system == "win32":
        from . import windows
        return windows
    if system == "darwin":
        from . import macos
        return macos
    raise RuntimeError(f"暂不支持此平台：{system}。请选择 Windows 或 macOS。")
