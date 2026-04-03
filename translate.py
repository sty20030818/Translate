#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from __future__ import annotations

import argparse
import os
from pathlib import Path
import sys

from translation import translate_text


def _load_dotenv(dotenv_path: Path) -> None:
    """
    简单的 .env 加载器（标准库实现，无第三方依赖）。

    规则：
    - 跳过空行/注释行（以 # 开头）
    - 支持：KEY=VALUE 和 export KEY=VALUE
    - 去除 VALUE 外侧单引号/双引号
    - 若环境变量已存在，不覆盖
    """

    if not dotenv_path.exists() or not dotenv_path.is_file():
        return

    try:
        for raw_line in dotenv_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("export "):
                line = line[len("export ") :].strip()
            if "=" not in line:
                continue

            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip()
            if not key:
                continue

            if (value.startswith('"') and value.endswith('"')) or (
                value.startswith("'") and value.endswith("'")
            ):
                value = value[1:-1]

            if key and not os.getenv(key):
                os.environ[key] = value
    except Exception:
        # .env 解析失败不应影响主链路错误提示（缺 key 时会由 translate_text 报错）
        return


def main() -> None:
    # 自动加载根目录 .env（让拿到代码的人无需手动 export）
    repo_root = Path(__file__).resolve().parent
    _load_dotenv(repo_root / ".env")

    parser = argparse.ArgumentParser(description="最小可用文本翻译工具（SiliconFlow / OpenAI 兼容）")
    parser.add_argument("--text", required=True, help="原始文本（必填）")
    parser.add_argument("--target", required=True, help="目标语言（必填，如 English / Spanish / 中文）")
    args = parser.parse_args()

    try:
        result = translate_text(text=args.text, target_language=args.target, max_retries=3)
        # 主链路只关心纯文本
        print(result)
    except Exception as e:
        print(str(e), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()

