# 靠近之前 · Before We Get Closer

一款基于 [Ren'Py](https://www.renpy.org/) 的中文情感类视觉小说：七天的傍晚，一座小城，两位想靠近的 TA，以及一段在忙碌与亲密之间寻找平衡的关系。

> 本仓库包含游戏完整源码。当前版本 **v0.3.0**（Ren'Py 8.6.2）。

## ✨ 游戏特性

- **七天节律叙事**：以「天 × 时段」推进剧情，每天的行动机会有限，取舍即故事。
- **双角色故事线**：独立书店主理人 **林乔** 与社区咖啡店老板 **唐棠**，各有自己的期望、软肋与秘密。
- **资源与关系模拟**：管理精力、压力、工作产出与市集筹备；亲密度与摩擦度双轨影响关系走向。
- **承诺系统**：说出口的话会成为承诺，兑现或失约都会写进结局。
- **世界探索**：节点式地图自由探索，发现事件、收集线索与物品，支持随机种子复现整局。
- **自定义故事编辑器**：在游戏内编写、预览并保存你自己的支线故事。
- **多结局与收集图鉴**：解锁结局与场景图鉴，跨周目持久保存。
- **内置自动化测试**：基于 Ren'Py test 框架的用例与截图回归。

## 🎮 运行游戏

**方式一：直接游玩发布版**

前往 [Releases](https://github.com/lukongping/BeforeWeGetCloser/releases) 下载对应平台的压缩包，解压后运行即可。

**方式二：从源码运行（推荐开发者）**

1. 安装 [Ren'Py 8.6+](https://www.renpy.org/latest.html)（含 SDK 与 Launcher）；
2. 打开 Ren'Py Launcher，选择「设置项目目录」指向本仓库根目录（含 `game/` 的目录）；
3. 点击「启动项目」即可开始游戏。

## 🧪 测试与调试

- `game/testcases.rpy` 定义了基于 [renpy.test](https://renpy.org/doc/html/testsuite.html) 的自动化用例（含超时保护的回归测试）；
- `game/dev_tools.rpy` 提供游戏内调试入口；
- 测试截图输出至 `tests/screenshots/`。

## 🛠️ 资产工具（tools/）

仓库中的图形与音频资产均可由脚本程序化重新生成，便于版本管理与协作：

| 脚本 | 用途 | 依赖 |
|------|------|------|
| `draw_assets.py` | 程序化绘制图像资产 | numpy |
| `generate_audio.py` | 合成环境音 / 音乐素材（WAV） | Python 标准库 |
| `make_placeholders.py` | 批量生成占位图 | Pillow |

## 📁 项目结构

```
├── game/
│   ├── script.rpy            # 主线状态与流程（七天、精力/压力、亲密度/摩擦、承诺、结局）
│   ├── story_data.rpy        # 角色数据（人物弧光：want / flaw / secret / arc）
│   ├── world_system.rpy      # 世界探索：节点地图、行动点、事件、线索、物品、种子
│   ├── custom_stories.rpy    # 自定义故事编辑器
│   ├── audio_system.rpy      # 环境音与音乐管理
│   ├── balance_system.rpy    # 数值平衡参数
│   ├── dev_tools.rpy         # 游戏内调试工具
│   ├── testcases.rpy         # renpy.test 自动化用例
│   └── audio/ gui/ images/ fonts/
├── tools/                    # 资产生成脚本
├── tests/screenshots/        # 测试截图
└── release/                  # 本地打包输出（不入库，发布走 GitHub Releases）
```

## 🤝 参与贡献

欢迎 Issue 与 PR：修复错别字、补充故事分支、改进数值平衡、完善测试都是很好的开始。

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源发布。
