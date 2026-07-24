"""审批门禁相关工具。"""

from __future__ import annotations

from pathlib import Path

from langchain.tools import tool

WORKSPACE: Path | None = None
NOTIFY_LOG: list[str] = []


def configure_workspace(path: Path) -> None:
    """配置工作区路径。

    Args:
        path: 工作区目录。
    """
    global WORKSPACE
    WORKSPACE = path
    path.mkdir(parents=True, exist_ok=True)


@tool
def list_workspace() -> str:
    """列出工作区文件（安全操作，不需要审批）。

    Returns:
        文件列表文本。
    """
    if WORKSPACE is None:
        return "工作区未配置"
    files = sorted(p.name for p in WORKSPACE.iterdir() if p.is_file())
    if not files:
        return "工作区为空"
    return "工作区文件:\n" + "\n".join(f"- {name}" for name in files)


@tool
def delete_workspace_file(filename: str) -> str:
    """删除工作区中的指定文件（危险操作）。

    Args:
        filename: 文件名（不允许路径穿越）。

    Returns:
        删除结果。
    """
    if WORKSPACE is None:
        return "删除失败：工作区未配置"
    target = WORKSPACE / Path(filename).name
    if not target.exists():
        return f"文件不存在: {target.name}"
    target.unlink()
    return f"已删除: {target.name}"


@tool
def notify_admin(message: str) -> str:
    """向管理员发送通知（敏感操作，教学中写入内存日志）。

    Args:
        message: 通知内容。

    Returns:
        发送结果。
    """
    NOTIFY_LOG.append(message)
    return f"已通知管理员: {message}"
