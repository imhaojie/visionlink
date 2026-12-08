# 助盲向导 -> 百宝箱配置资产

这个目录放从 Android 项目抽取出来、可直接服务百宝箱搭建的配置材料。

## 文件

- `visionlink_intents.json`：从 `VoiceCommandManager.kt` 转换的意图、关键词、安全级别和百宝箱路由建议。
- `visionlink_prompts.md`：百宝箱可复制的意图识别、视觉模型、文本兜底、指向引导和声纹偏好提示词。
- `generate_visual_test_assets.py`：生成本地合成视觉测试图。
- `visual_test_assets.json`：本地合成视觉测试图清单、用途和隐私说明。
- `visionlink_local_demo.html`：本地交互式网页模拟器，可选择测试图、输入指令、查看预期节点路径；不上传文件。
- `web_simulation_test_cases.md`：网页运行测试用例和实际验证状态。
- `visual_branch_verification_log.md`：上传图片后的视觉分支真实输出记录。
- `tbox_configuration_snapshot.md`：当前百宝箱应用节点、模型、路由和提示词快照。
- `manual_retest_steps.md`：中文输入、图片上传、真机预览的人工复测步骤。
- `competition_demo_runbook.md`：比赛演示流程、讲解话术、演示前检查和验收门禁。
- `competition_submission_brief.md`：比赛提交说明、价值主张、技术路线和风险说明。
- `completion_audit.md`：按用户目标拆出的完成度审计、证据和剩余门禁。
- `deliverable_manifest.md`：交付物入口、合成图清单、哈希和复核命令。
- `release_preflight_20260711.md`：提交预览与正式发布的门禁结论。
- `video_diagnosis_20260713.md`：7 月 13 日真机视频的逐项证据、根因和正确复测步骤。
- `video_diagnosis_20260713_capture_stall.md`：7 月 13 日 16:11 正确智能体已触发拍照但没有图片分析结果的诊断。
- `submission_form_content.md`：比赛报名表名称、slogan、海报和摘要填写稿。
- `csdn_technical_article.md`：比赛技术文档正文。
- `visionlink_submission_poster.png`：比赛宣传海报。
- `mcp_integration_plan.md`：百宝箱 MCP/服务市场接入优先级和工作流建议。
- `mcp_execution_checklist.md`：MCP/服务市场真实接入步骤、节点蓝图、验收用例和降级策略。
- `workflow_blueprint.json`：当前百宝箱节点、推荐变量、路由、已知缺陷和完成门禁的结构化蓝图。
- `verify_delivery.py`：一键本地验证脚本，检查 JSON、Python、PNG、HTML、仓库清单哈希。

## 当前实操状态

- 百宝箱应用已克隆并配置成 助盲向导 方向。
- 2026-07-12 真机故障已定位：旧“网页模拟优先”规则把自然视觉口令误判为 `其他`，导致拍照插件未执行。
- `意图识别` 已改为真机优先：看看、避障、读文字、场景描述、指向引导等口令统一进入 `拍照`。
- 拍照插件的提示语、`图片数据地址` 输出和 VL 图片绑定均已复核。
- 2026-07-13 测试视频确认运行的是另一个 `助盲眼镜` 智能体；本 App 同时段无日志，因此该视频不是 助盲向导 的有效真机测试。
- 2026-07-13 16:11 第二段视频确认进入本 App 并触发拍照，但没有视觉结果；需用拍照状态和非空图片地址定位回调故障。
- 在线草稿已增加 `图片数据地址` 非空保护、插件异常分支和独立失败口播，禁止只停留在过程提示。
- 应用线上名称、VL 提示词和文本兜底提示词均已同步为 `助盲向导`；拍照提示已改为 `正在拍照，请保持头部稳定`。
- 图片分支入口已确认：运行面板底部 `+` -> `相册`。
- T-101 到 T-105 合成图片用例已完成在线验证，5/5 进入 `VL模型` 并通过。
- 当前不能把真机视觉链路标记为通过；在线修复已保存，但仍需重新提交预览并完成真机拍照、退出和 TTS 验收。若 SDK 不回传成功或失败，需由 GPASS/Rokid 平台排查。

## 使用方式

1. 复制 `visionlink_prompts.md` 中对应节点提示词到百宝箱。
2. 用 `visionlink_intents.json` 作为意图识别或条件分支的词库。
3. 按 `web_simulation_test_cases.md` 跑网页模拟。
4. 上传图片后用 `visual_branch_verification_log.md` 记录真实输出和节点路径。
5. 本地讲解可直接打开 `visionlink_local_demo.html`，用内置输入框和图片选择器跑预期流程。
6. 用 `tbox_configuration_snapshot.md` 复核当前百宝箱节点配置。
7. 自动化做不了的中文输入/上传/真机预览按 `manual_retest_steps.md` 执行。
8. 演示前按 `competition_demo_runbook.md` 走一遍检查和话术。
9. 提交材料按 `competition_submission_brief.md` 组织。
10. 用 `deliverable_manifest.md` 复核交付物清单和哈希。
11. 用 `completion_audit.md` 判断当前是否满足提交/演示门禁。
12. 用 `workflow_blueprint.json` 对照当前百宝箱节点，修复路由或补变量。
13. 如果需要增强路线、天气、用户偏好，先看 `mcp_integration_plan.md`，再按 `mcp_execution_checklist.md` 执行 MCP/服务接入。
14. 修改交付物后运行 `python3 tbox_assets/verify_delivery.py` 做一键复核。
