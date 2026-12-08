#!/usr/bin/env python3
"""Validate the hardware-preview contract recorded in the TBox prompt snapshot."""

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
PROMPT_FILE = ROOT / "visionlink_prompts.md"
GUIDE_FILE = ROOT / "rokid_hardware_preview_guide.md"
CAPTURE_REPORT_FILE = ROOT / "video_diagnosis_20260713_capture_stall.md"


def main() -> int:
    text = PROMPT_FILE.read_text(encoding="utf-8")
    guide = GUIDE_FILE.read_text(encoding="utf-8")
    capture_report = CAPTURE_REPORT_FILE.read_text(encoding="utf-8")
    intent_start = text.index("## 意图识别节点")
    intent_end = text.index("## VL模型节点", intent_start)
    intent_section = text[intent_start:intent_end]
    start = text.index("## VL模型节点")
    end = text.index("## 分模式视觉提示词", start)
    section = text[start:end]
    fence_start = section.index("```text") + len("```text")
    fence_end = section.index("```", fence_start)
    prompt = section[fence_start:fence_end]

    checks = {
        "自然视觉口令进入拍照": "一律分类为 `拍照`" in intent_section
        or "必须输出“拍照”" in intent_section,
        "禁止网页模拟旧路由": "禁止恢复旧的“网页模拟优先”规则" in intent_section,
        "不存在视觉转其他旧规则": "一律输出“其他”" not in intent_section
        and "classify as the default fallback/other" not in intent_section,
        "保留原始语音指令": "{{开始/当前对话信息}}" in prompt,
        "不存在失效变量": "{{无效引用值}}" not in prompt,
        "只使用最新图片": "最新眼镜图片" in prompt and "不要沿用上一轮" in prompt,
        "避免模式": "避障" in prompt,
        "读文字模式": "读文字" in prompt,
        "场景描述模式": "场景描述" in prompt,
        "指向引导模式": "指向引导" in prompt,
        "无图防编造": "不要编造" in prompt,
        "适合语音播报": "只输出可直接朗读的中文" in prompt,
        "真机先核对智能体名称": "名称完全匹配的 `助盲向导`" in guide,
        "禁止用相似智能体代测": "不要选择 `助盲眼镜`" in guide,
        "真机先验证实时日志": "一分钟内出现同一时间的新 `外部API` 请求" in guide,
        "拍照成功需要非空图片": "`图片数据地址` 非空才进入 VL" in guide,
        "拍照失败有明确口播": "没有获取到眼镜画面" in text,
        "拍照提示不是旧等待文案": "正在拍照，请保持头部稳定" in guide,
        "记录SDK无回调边界": "SDK 永久" in guide or "SDK 没有完成回调" in guide,
        "记录16点11分故障现象": "16:11" in capture_report and "没有返回环境描述" in capture_report,
    }

    failed = [name for name, passed in checks.items() if not passed]
    for name, passed in checks.items():
        print(f"[{'PASS' if passed else 'FAIL'}] {name}")

    if failed:
        print("\n硬件预览契约不完整: " + "、".join(failed))
        return 1

    print("\n硬件预览契约检查通过。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
