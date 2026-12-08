# 助盲向导 · VisionLink GPASS

面向智能眼镜的视觉辅助项目，包含原生 Android 应用和百宝箱 GPASS 智能体配置。

| 目录 | 内容 |
| --- | --- |
| [visionlink-android](visionlink-android/) | Android 源码、Gradle Wrapper、测试和模型资源 |
| [tbox_assets](tbox_assets/) | 工作流蓝图、节点提示词、网页演示和真机调试说明 |
| [tmp](tmp/) | 本地网页演示的四张合成测试图 |

## Android

使用 JDK 17 和 Android SDK 35，在 Android Studio 打开 `visionlink-android`。按 `local.properties.template` 配置本机的 `local.properties`。

```sh
cd visionlink-android
./gradlew testDebugUnitTest
./gradlew assembleDebug
```

Android 代码来源为 [cpufreestyle/visionlink-android](https://github.com/cpufreestyle/visionlink-android) 的 `123fcd0` 源码快照，保留原作者的 [MIT 许可证](visionlink-android/LICENSE)。

## 百宝箱 GPASS

按 [工作流蓝图](tbox_assets/workflow_blueprint.json)、[节点提示词](tbox_assets/visionlink_prompts.md) 和 [Rokid 真机调试说明](tbox_assets/rokid_hardware_preview_guide.md) 配置智能体。硬件授权在百宝箱和 Rokid 完成。

克隆后，在浏览器打开 `tbox_assets/visionlink_local_demo.html` 即可用合成图片模拟交互。眼镜端拍照回传和播报需要真机联调。

```sh
python3 tbox_assets/verify_delivery.py
python3 tbox_assets/verify_hardware_preview.py
```
