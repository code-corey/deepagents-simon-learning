"""向 sandbox/inbox 写入示例文件。"""

from __future__ import annotations

from pathlib import Path

SAMPLES = {
    "invoice_001.txt": "报销单：差旅发票金额 1280 元，税率 3%。",
    "meeting_sprint.txt": "会议纪要：讨论下个迭代议题，决议延期发布。",
    "arch_note.txt": "技术方案：采用网关 + 事件驱动架构，对外提供 API，蓝绿部署。",
    "random_note.txt": "周末超市购物清单：牛奶、鸡蛋、面包。",
}


def seed(sandbox: Path) -> None:
    """生成示例收件箱文件。

    Args:
        sandbox: 沙箱根目录。
    """
    inbox = sandbox / "inbox"
    outbox = sandbox / "outbox"
    inbox.mkdir(parents=True, exist_ok=True)
    outbox.mkdir(parents=True, exist_ok=True)
    for name, content in SAMPLES.items():
        (inbox / name).write_text(content, encoding="utf-8")
    print(f"已写入 {len(SAMPLES)} 个示例文件到 {inbox}")


def main() -> int:
    """命令行入口。

    Returns:
        退出码。
    """
    module_dir = Path(__file__).resolve().parents[1]
    seed(module_dir / "sandbox")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
