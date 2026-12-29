# LD Lamp Axis 0.9.0

[安装包](releases/0.9.0/LD-Lamp-Axis-0.9.0.mcaddon) · [使用说明](releases/0.9.0/使用说明.md) · [离线 Studio](releases/0.9.0/LDLamp-Studio.html) · [八楼优化节目](releases/0.9.0/混合照明节目.zip)

普通照明优先。新手可从 64×32 静态欢迎词开始。320 盏灯同时开关时，推荐使用优化节目，拆帧会延长播放周期。

[简易与专业操作表](releases/0.9.0/LAMP-01/LAMP-01.md) · [混合压测](releases/0.9.0/混合压测.md) · [回归验证](releases/0.9.0/回归验证.md) · [校验清单](releases/0.9.0/sha256.txt)

发行目录内 BP、RP 为安装包解出的原始文件。下载完整仓库后可双击 LAMP-01/check.cmd 只读复核。压测数据来自历史隔离 BDS 记录。

---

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
