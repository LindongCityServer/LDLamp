# LDLamp 1.1.5

统一节目单支持灯效、文字、图案、收藏节目和日常照明。透明点阵屏每格使用两个模型面，保留 8×8 点阵和 25% 发光覆盖率。远景和透明排序仍需客户端验证。

使用基岩版 1.26.60 和 Beta APIs。升级前备份世界、旧包与自定义内容。安装附件中的 mcaddon，或同时更新行为包和资源包。资源包内含 PBR 材质，保留原有 PBR 设置。校验值见 SHA256SUMS.txt。

当前发布源码位于 Standalone/BP 和 Standalone/RP。旧版构建工具与预览仅供历史参考。

[下载 1.1.5](https://github.com/LindongCityServer/LDLamp/releases/tag/v1.1.5)

---

## 历史版本说明

# LD Lamp Lite

[下载 0.4.12](https://github.com/LindongCityServer/LDLamp/releases/tag/v0.4.12) · [使用说明](使用说明.md) · [MIT](LICENSE)

![三色实体切角离线渲染](previews/section.png)

## LD Lamp Lite Axis 0.4.12

适用于 Minecraft 基岩版 1.26.60。下载 **LD-Lamp-Lite-Axis-0.4.12.mcaddon**，导入并启用行为包和资源包。主包内置 PBR，单独的 mcpack 仅供材质分发。更新时请停用旧的 PBR 覆盖包。

- 280 mm 方杆采用 35 mm 实体切角，三种漆色共用八个侧面。独立横杆宽 115 mm。
- A 型直接安装在立杆侧面。延长时先侧放 P，再在末端安装 B 型。C 型为回钩臂。
- 原版刷子逐块换色。潜行时用刷子点击 A 或 B 可互换安装方式，保留方向与颜色。旧版 B 型直装灯请刷为 A 型。
- 灯面保持暖白，PBR 自发光通道为 255，原版光照等级为 15。
- 保留 4 个方块 ID 和 32 种注册状态。修复 B 型灯头越界，并加入四向模型边界检查。

实体切角使每节竖杆从 2 个长方体增加至 4 个。未重新进行大规模性能测试。

仓库中的 viewer.html、配方表和旧图册保留作历史设计参考，当前安装方式以上文为准。


