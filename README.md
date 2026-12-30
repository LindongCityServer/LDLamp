# LDLamp 1.2.0 · MonoDeco 开关直连

住宅灯具无需控制柜。用原版刷子点 MonoDeco 开关，再点灯具，最后刷原开关完成绑定。空手点开关控制照明。潜行刷两个对角可批量添加，给第二个开关绑定相同灯具即可双控。

- 单开关最多 128 盏，框选最多 4096 格。重启保留绑定和关灯前光色。
- 已有控制柜绑定继续有效。直连需要另行安装 MonoDeco Plus。
- 保留原有节目单与 PBR 材质。基岩版 1.26.60，沿用 Beta APIs。升级前备份世界、旧包和自定义节目。
- 安装 mcaddon 或同时更新 BP、RP。独立 PBR 覆盖包供原来启用该覆盖包的世界使用。

[直连操作说明](https://github.com/LindongCityServer/LDLamp/blob/v1.2.0/开关直连.md) · [节目单](https://github.com/LindongCityServer/LDLamp/blob/v1.2.0/节目单.md)

[下载 1.2.0](https://github.com/LindongCityServer/LDLamp/releases/tag/v1.2.0)

运行 python release.py 从 Standalone 源码构建。

---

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


