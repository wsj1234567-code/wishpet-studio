import argparse
import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication, QMessageBox

from wishpet.core.window import Pet
from wishpet.core.role import load_role
from wishpet.platform import select_adapter


def main():
    parser = argparse.ArgumentParser(description="启动 WishPet 桌宠引擎")
    sample = Path(__file__).resolve().parent / "sample-role" / "role.json"
    parser.add_argument("--config", type=Path, default=sample, help="角色配置 JSON 路径")
    args = parser.parse_args()
    try:
        adapter = select_adapter()
    except RuntimeError as error:
        parser.exit(1, f"{error}\n")
    app = QApplication(sys.argv[:1])
    app.setQuitOnLastWindowClosed(False)
    try:
        role = load_role(args.config)
    except (OSError, ValueError, TypeError, KeyError, AttributeError, RuntimeError) as error:
        QMessageBox.critical(None, "桌宠启动失败", f"{args.config}\n{error}")
        return 1
    pet = Pet(role, adapter)
    pet.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
