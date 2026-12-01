# B601-DM 套筒放置场景

在 Isaac Sim 6.0.1 的 **File → Open** 中选择 [漏斗工位](scenes/funnel.usda) 或 [三柱工位](scenes/three_post.usda)。保留完整目录即可解析模型与纹理。

| 目录 | 内容 |
| --- | --- |
| [assets](assets/) | B601-DM 的仿真 URDF、STL、运行用 USD，套筒和两种工装的独立 USD，工装原始 STEP，桌面和房间纹理。 |
| [layout](layout/) | 两套工位共用的桌面、底座、机械臂初始姿态、相机、灯光和接触物理，以及套筒和工装的摆位。 |
| [scenes](scenes/) | 两个可以直接打开的完整场景入口。 |

桌面为 Z=0，+X 向前，+Y 向左。套筒外径 43 mm、内径 40 mm、高 29.5 mm。固定摆位下，套筒中心距桌面 14.75 mm，机械臂安装面距桌面 163.4 mm。漏斗上沿高 184 mm，三柱工位柱顶高 200 mm。

要调整套筒或工装，编辑 [placements.json](layout/placements.json)，位置用米，绕 Z 轴的角度用度。调整桌面、机械臂或相机可编辑共享的 [workcell.usda](layout/workcell.usda)。从仓库根目录运行以下命令，使用 Python 3 标准库即可重新生成两个入口。

```bash
python3 rebuild_scene.py
```

机械臂基于 Seeed Studio reBot-DevArm 提交 `2432f436572f77922cdae6af39788df00f993263`。仿真版双指独立驱动，每指采用三段碰撞网格并补充惯量。机械臂沿用上游 CERN-OHL-W-2.0 许可，其他工装和实拍纹理未指定公开再分发条款。[机械臂上游](https://github.com/Seeed-Projects/reBot-DevArm/tree/2432f436572f77922cdae6af39788df00f993263/Rebot_Arm_description/DM) · [许可证](assets/robots/b601/LICENSE)
