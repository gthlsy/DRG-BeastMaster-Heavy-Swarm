# 操虫大师·重装虫群 | Beast Master: Heavy Swarm

《深岩银河》操虫大师扩展 · v0.6.4 测试版

让禁卫、暴君和普通大自爆成为你的史蒂夫。驯化后，它们会跟随你，用各自的攻击技能对付虫群，并通过信息素吸引附近敌人。保留原版操虫大师的驯化方式。

## 安装位置与方法（Steam / Windows · MINT）

1. 下载 [v0.6.4 大自爆测试版](releases/BeastMaster_Praetorian_v0.6.4_Bulk_P.pak)。打开文件页后点击 **Download raw file**。只需这一个 PAK。
2. 把下载的文件放在固定的本地文件夹，例如 `E:\DRG-Mods\Heavy-Swarm\`。目录可自选，安装后保留这个文件。
3. 打开 MINT，确认 **DRG Pak** 指向游戏原文件 `<深岩银河安装目录>\FSD\Content\Paks\FSD-WindowsNoEditor.pak`。找不到安装目录时，在 Steam 库右键游戏，选择「管理 → 浏览本地文件」。不要覆盖原文件。
4. 移除旧版 BeastMaster，将下载的 .pak 拖进 MINT，勾选并点击 **Install Mods**，再启动游戏。不要同时加载多个版本或手动重复放入 Paks。

## 如何驯化

在装备终端装上主动特长「操虫大师」。进入任务，等技能可用后，靠近目标并对准它，出现提示后长按交互键（键盘默认 E）。已改键的玩家按游戏提示操作。

| 可驯化目标 | 战斗效果 |
| --- | --- |
| 普通禁卫 | 近战撕咬、喷毒 |
| 寒霜禁卫 | 寒霜吐息，使敌人减速、积累冰冻 |
| 辐射禁卫 | 对周围敌人造成范围辐射伤害 |
| 暴君 | 近战、震地和连续震荡 |
| 普通大自爆 | 在近距离发动范围爆炸，攻击后等待 3 秒 |

前三种禁卫和暴君已在 v0.6.3 实测。普通大自爆为本版新增，未包含黄金和幽灵变种。建议先单人测试，死亡时保持距离。友伤、死亡爆炸伤害、击退与集束弹的抑制效果仍待确认，死亡挖坑保留。

[安装参考 · MINT](https://drg-modding.github.io/docs/tools/mint.html) · [原版操虫大师](https://deeprockgalactic.wiki.gg/wiki/Beast_Master)

## 维护


assets 为从本版恢复的 UE4.27 已烘焙资源，保留成对的 uasset 和 uexp。没有原始编辑器工程或旧版生成脚本。运行 python recover.py 可从原始成品恢复缺失资源，遇到已修改文件会停止。使用 UAssetAPI 1.1.0 编辑，修改后用 repak 打包到新文件。

    repak pack --version V11 --compression Zlib assets BeastMaster_next_P.pak

BP_BeastMaster 和 BP_PetComponent 负责驯化分支。STE_BM_TankGuard 负责 +11 吸引力，BP_BM_TankPositions 配置 6 个站位。BT_BM_Bulk 在通过距离和视线判定后发送 Explode 消息并等待 3 秒。

## 下一轮测试

检查大自爆跟随、重复攻击、敌方伤害和玩家友伤。驯化分支尝试归零集束弹数量、击退和死亡伤害，保留地形破坏。验证死亡行为，再回归测试其他四类单位。
