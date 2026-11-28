# 余烬守夜人 / Ember Watch
原创暗色像素风 2D 幸存者游戏。当前导入 TypeScript + Canvas V1.0 基线，尚未迁移 Phaser/Vite。技能库与游戏源码分离。

## Build
Node 22、Python 3。npm install，python -m pip install Pillow，python assets/generate.py，npm run build，npm test，python pack.py。
打开 EmberWatch.html 或通过静态 HTTP 服务器运行 dist/。
WASD/方向键移动，空格冲刺，Esc 暂停，手机拖动战场。
GitHub CI 与实机结果须分别验证。
