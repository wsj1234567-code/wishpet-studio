import json
from dataclasses import dataclass
from pathlib import Path

from PySide6.QtGui import QPixmap


@dataclass(frozen=True)
class Action:
    frames: tuple[QPixmap, ...]
    durations: tuple[int, ...]
    loop: bool


@dataclass(frozen=True)
class Role:
    name: str
    height: int
    tray: bool
    topmost: bool
    actions: dict[str, Action]
    events: dict[str, str]
    click_through_control: bool = False


def load_role(path: Path) -> Role:
    root = path.resolve().parent
    data = json.loads(path.read_text(encoding="utf-8"))
    name = data["name"]
    window = data["window"]
    height, tray, topmost = window["height"], window["tray"], window["topmost"]
    click_through = window.get("click_through_control", False)
    if type(click_through) is not bool:
        raise ValueError("鼠标穿透控制配置必须是布尔值")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("角色名不能为空")
    if type(height) is not int or not 48 <= height <= 512:
        raise ValueError("窗口高度必须是 48 至 512 的整数")
    if type(tray) is not bool or type(topmost) is not bool:
        raise ValueError("托盘和置顶配置必须是布尔值")

    actions = {}
    canvas_size = None
    for key, item in data["animations"].items():
        files, durations, loop = item["frames"], item["duration_ms"], item["loop"]
        if not isinstance(files, list) or not files or type(loop) is not bool:
            raise ValueError(f"{key} 的帧列表或循环设置无效")
        if type(durations) is int:
            durations = [durations] * len(files)
        if not isinstance(durations, list) or len(durations) != len(files):
            raise ValueError(f"{key} 的时长数量与帧数不一致")
        if any(type(ms) is not int or not 1 <= ms <= 60000 for ms in durations):
            raise ValueError(f"{key} 的帧时长必须是 1 至 60000 毫秒")

        frames = []
        for file in files:
            relative = Path(file)
            frame_path = (root / relative).resolve()
            if relative.is_absolute() or not frame_path.is_relative_to(root):
                raise ValueError(f"{key} 素材路径必须位于角色目录内：{file}")
            if relative.suffix.lower() != ".png":
                raise ValueError(f"{key} 只接受 PNG 序列：{file}")
            frame = QPixmap(str(frame_path))
            if frame.isNull():
                raise ValueError(f"{key} 无法解码素材：{file}")
            if canvas_size is None:
                canvas_size = frame.size()
            if frame.size() != canvas_size:
                raise ValueError(f"{key} 的素材画布尺寸不一致：{file}")
            frames.append(frame.scaledToHeight(height))
        actions[key] = Action(tuple(frames), tuple(durations), loop)

    if "idle" not in actions or not actions["idle"].loop:
        raise ValueError("角色需要循环待机动作 idle")
    events = data.get("events", {})
    if not isinstance(events, dict) or any(
        event != "click" or not isinstance(action, str) or action not in actions
        for event, action in events.items()
    ):
        raise ValueError("事件配置只接受指向已有动作的 click")
    return Role(name, height, tray, topmost, actions, events, click_through)
