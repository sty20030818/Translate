# Translate

基于 [SiliconFlow](https://siliconflow.cn/) OpenAI 兼容接口的最小可用文本翻译工具，默认使用模型 `tencent/Hunyuan-MT-7B`。

## 功能

- 命令行：传入原文与目标语言，输出纯翻译文本（无额外解释）。
- 库：`translation.translate_text()` 可在其他脚本中复用；支持空结果与异常时的指数退避重试。

## 环境要求

- Python 3.10+（建议与本地已验证版本一致）
- 网络可访问 `https://api.siliconflow.cn/v1`

## 安装

```bash
pip install openai
```

（项目通过官方 `openai` 客户端调用兼容接口，无需单独安装 SiliconFlow SDK。）

## 配置

1. 复制环境变量模板：

   ```bash
   cp .env.example .env
   ```

2. 编辑 `.env`，填入你在 SiliconFlow 控制台申请的 API Key：

   ```env
   SILICONFLOW_API_KEY="你的密钥"
   ```

根目录 `translate.py` 会在启动时自动加载同目录下的 `.env`（不覆盖已存在的环境变量）。

## 命令行用法

```bash
python translate.py --text "你好" --target "English"
```

- `--text`：待翻译原文（必填）
- `--target`：目标语言描述（必填，例如 `English`、`Spanish`、`中文`）

成功时标准输出仅一行翻译结果；失败时错误信息输出到标准错误，退出码为 `1`。

## 在代码中调用

```python
from translation import translate_text

out = translate_text(text="你好", target_language="English", max_retries=3)
print(out)
```

未设置 `SILICONFLOW_API_KEY` 时会抛出说明性异常。单测可通过注入 `request_func` 模拟响应，无需真实网络。

## 测试

```bash
python -m unittest tests.test_translation_module -v
```

## 仓库结构（摘要）

| 路径 | 说明 |
|------|------|
| `translate.py` | CLI 入口 |
| `translation/` | 翻译逻辑、提示词与 SiliconFlow 提供方 |
| `tests/` | 单元测试 |
| `Documents/` | OCR、ASR 等扩展脚本与说明文档（与根目录 CLI 相对独立） |

## 许可与声明

使用第三方 API 时请遵守 [SiliconFlow](https://docs.siliconflow.cn/) 服务条款与计费说明；请勿将真实 API Key 提交到版本库。
