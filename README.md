# 操虫大师·重装虫群 | Beast Master: Heavy Swarm

《深岩银河》操虫大师扩展 · **v0.6.10 LobberDOT 测试版**

[**下载 BeastMaster_v0.6.10_LobberDOT_P.pak**](https://github.com/gthlsy/DRG-BeastMaster-Heavy-Swarm/raw/main/releases/BeastMaster_v0.6.10_LobberDOT_P.pak) · [安装步骤](#安装) · [更新记录](#更新记录)

在原版可驯化目标之外，新增 **10 种异虫**。想让史蒂夫帮你吸引虫群，可以选禁卫、暴君或大自爆。想要远程支援，可以选吐丝、吐酸、速射或脓毒异虫。

**从 v0.6.4 升级？** 这次可以多驯化 5 种异虫，包括吐丝异虫、吐酸异虫、黄金大自爆、速射异虫和脓毒异虫。技能冷却结束后，即使上一只史蒂夫还活着，也能直接换宠。

## 安装

适用于 Steam / Windows，使用 MINT 安装。

1. **只下载一个 PAK。** 点击上方下载链接，或打开 [releases/BeastMaster_v0.6.10_LobberDOT_P.pak](releases/BeastMaster_v0.6.10_LobberDOT_P.pak)，选择 **Download raw file**。无需解压，也不用下载整个仓库。
2. **存放文件。** 在 Steam 库右键《深岩银河》，选择「管理 → 浏览本地文件」。以打开的游戏根目录为起点，新建 `LocalMods\Heavy-Swarm` 文件夹。建议将下载的文件放到这里：

   ```text
   .\LocalMods\Heavy-Swarm\BeastMaster_v0.6.10_LobberDOT_P.pak
   ```

3. **指定游戏原包。** 关闭游戏，打开 MINT，在 **DRG Pak** 中选择 `.\FSD\Content\Paks\FSD-WindowsNoEditor.pak`。请勿用模组覆盖这个文件。
4. **启用模组。** 先从 MINT 当前配置中移除旧版，再把第 2 步的 PAK 拖入 MINT，勾选并点击 **Install Mods**。安装后保留本地文件，无需再复制到 `.\FSD\Content\Paks\`。同一时间只启用一个版本。

## 驯化与换宠

在装备终端装上主动特长「操虫大师」。进入任务，等技能可用后靠近并对准异虫，出现提示时长按交互键（键盘默认 **E**）。

驯化成功后，史蒂夫会跟随你并攻击敌人。**每名玩家同时保留一只宠物。** 冷却结束后，对新目标重复以上操作，驯化成功时旧宠物会被移除。

| 可驯化目标 | 英文名称 | 战斗方式 |
| --- | --- | --- |
| 普通禁卫 | Glyphid Praetorian | 近战撕咬、喷毒 |
| 寒霜禁卫 | Glyphid Frost Praetorian | 寒霜吐息，减速并积累冰冻 |
| 辐射禁卫 | Glyphid Radioactive Praetorian | 对周围敌人造成辐射伤害 |
| 暴君 | Glyphid Oppressor | 近战、震地和连续震荡 |
| 普通大自爆 | Glyphid Bulk Detonator | 近距离范围爆炸，攻击后等待 3 秒 |
| 黄金大自爆 | Glyphid Crassus Detonator | 近距离范围爆炸 |
| 吐丝异虫 | Glyphid Web Spitter | 远程发射蛛网 |
| 吐酸异虫 | Glyphid Acid Spitter | 远程喷射酸液 |
| 速射异虫 | Glyphid Menace | 连续发射投射物 |
| 脓毒异虫（番茄） | Glyphid Septic Spreader | 抛射毒液，留下持续伤害敌虫的毒池 |

重型异虫通过信息素吸引附近敌人，远程异虫没有额外的仇恨加成。暴君的攻击可能击飞队友，大自爆死亡时建议保持距离。幽灵大自爆暂不支持驯化。

## 更新记录

| 版本 | 主要变化 |
| --- | --- |
| **v0.6.10 LobberDOT** | 修复宠物毒池无法持续伤害战士异虫的问题。实测毒池能伤害敌虫，未伤害队友。该结果仅针对地面毒池。 |
| v0.6.9 | 修复脓毒异虫驯化后材质发白的问题，单独处理宠物毒池的玩家碰撞。 |
| v0.6.8 | 新增脓毒异虫，支持两种抛射弹道。 |
| v0.6.7 | 新增黄金大自爆和速射异虫，移除远程宠物额外的仇恨加成。 |
| v0.6.6 Swap | 修复旧宠物存活时换宠引发的崩溃，调整吐丝和吐酸的远程攻击判定。 |
| v0.6.5 | 新增吐丝异虫和吐酸异虫，加入冷却结束后换宠的功能。 |
| v0.6.4 | 新增普通大自爆，已有普通、寒霜、辐射三种禁卫和暴君。 |

## 联机说明

**v0.6.10 尚未完成联机验证。** 建议全队安装相同版本。以下为 v0.6.4 的实测结果，适用于当时支持的目标。

- 主机安装模组后，无论客机是否安装，主机都能驯化新增异虫。
- 未安装模组的客机可以加入房间，也能看到主机驯化的异虫战斗，但无法与它们交互。
- 已安装模组的客机可以与主机驯化的异虫交互。

## 文件与维护

- `releases/` 保存各版本的安装包，校验值见 [SHA256SUMS](SHA256SUMS)。
- `assets/`、`recover.py` 和根目录的 `.bundle` 对应 v0.6.4 历史版本。恢复脚本仅支持旧版，安装 v0.6.10 无需运行它。

[安装参考 · MINT](https://drg-modding.github.io/docs/tools/mint.html) · [原版操虫大师](https://deeprockgalactic.wiki.gg/wiki/Beast_Master)
