# pairwise-jianzi-kick

## 领域

游戏、图形与多媒体

## 主题

毽子的脚背扫掠与羽毛阻力

## 说明

脚毽接触按连续扫掠、触脚按事件序号去重、毽体状态按局复位。

初始状态下 `game/jianzi.py` 中所有函数抛出 `NotImplementedError`，测试全部失败。
修复实现后运行：

```bash
python -m pytest -q
```

期望全部通过。
