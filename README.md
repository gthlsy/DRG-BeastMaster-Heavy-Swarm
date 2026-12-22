# 操虫大师·重装虫群 | Beast Master: Heavy Swarm

《深岩银河》操虫大师扩展 · v0.6.4 测试版

让禁卫、暴君和普通大自爆成为你的史蒂夫。驯化后，它们会跟随你，用各自的攻击技能对付虫群，并通过信息素吸引附近敌人。保留原版操虫大师的驯化方式。

## 安装（Steam / Windows · MINT）

### 1. 只下载这一个文件

打开仓库根目录下的 [releases/BeastMaster_Praetorian_v0.6.4_Bulk_P.pak](releases/BeastMaster_Praetorian_v0.6.4_Bulk_P.pak)，点击 **Download raw file**（下载原始文件）。无需解压，也不用下载整个仓库、assets 或 .bundle 文件。

### 2. 放到哪里

在 Steam 库中右键《深岩银河》→ **管理 → 浏览本地文件**。打开的文件夹就是游戏根目录，下文的 `.\` 均从这里算起。

在游戏根目录新建 `LocalMods`，再在里面新建 `Heavy-Swarm`。将刚下载的文件放进去。完整的相对路径如下：

~~~text
.\LocalMods\Heavy-Swarm\BeastMaster_Praetorian_v0.6.4_Bulk_P.pak
~~~

这是建议的存放位置，方便以后更新。MINT 允许自选本地目录。**只复制文件不会启用模组**，还需要完成下一步。

### 3. 用 MINT 安装

1. 关闭游戏，打开 MINT。在 **DRG Pak** 中选择游戏自带的 `.\FSD\Content\Paks\FSD-WindowsNoEditor.pak`。不要用下载的文件覆盖它。
2. 如果已安装旧版，先从 MINT 的当前配置中移除旧版。将 `.\LocalMods\Heavy-Swarm\` 里的模组文件拖入 MINT，勾选后点击 **Install Mods**。
3. 安装完成后启动游戏。保留本地模组文件，不要再往 `.\FSD\Content\Paks\` 里手动复制一份。

### 联机说明（v0.6.4 实测）

- **主机**：只要主机安装了模组，无论客机是否安装，主机都能驯化本模组新增的异虫。
- **未安装模组的客机**：可以加入房间，也能看到主机驯化的异虫战斗，但无法与这些异虫交互。
- **已安装模组的客机**：可以与主机驯化的异虫交互。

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
