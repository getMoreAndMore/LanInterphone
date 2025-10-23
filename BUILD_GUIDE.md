# LAN对讲机 - 构建指南

## 概述

本指南说明如何将 LAN对讲机打包成可分发的 Windows 安装程序。

## 构建前准备

### 1. 确保已安装所有依赖

```bash
# 检查依赖
python check_dependencies.py

# 安装依赖（如果缺失）
pip install -r requirements.txt

# 安装 PyInstaller（打包工具）
pip install pyinstaller
```

### 2. 必需的文件

构建脚本会自动检查以下文件：

- `main.py` - 主程序
- `walkietalkie_dir.spec` - 打包配置
- `uninstall.spec` - 卸载程序配置
- `uninstall_app.py` - 卸载程序脚本
- `installer_wizard.py` - 安装向导
- `icon.ico` - 图标文件（可选）

## 快速构建

### 方法1：使用脚本（推荐）

```bash
# Windows
build.bat

# 或直接运行Python脚本
python build.py
```

### 方法2：手动构建

```bash
# 1. 清理之前的构建
rd /s /q dist build

# 2. 构建主程序
pyinstaller walkietalkie_dir.spec --clean --noconfirm

# 3. 构建卸载程序
pyinstaller uninstall.spec --clean --noconfirm

# 4. 需要手动打包安装程序（复杂，不推荐）
```

## 构建过程详解

### 步骤0：检查构建环境

脚本会自动检查：

1. **Python版本** - 需要 Python 3.8+
2. **必需的包**：
   - PyQt6（图形界面）
   - sounddevice（音频处理）
   - numpy（数值计算）
   - keyboard（快捷键）
   - pystray（系统托盘）
   - Pillow（图像处理）
   - pywin32（Windows集成）
   - pyinstaller（打包工具）
3. **关键文件** - 确保所有必需文件存在

### 步骤1：清理之前的构建

删除以下目录和文件：
- `dist/` - 输出目录
- `build/` - 临时构建文件
- `installer_package/` - 临时安装包
- `LAN对讲机_Setup.spec` - 临时spec文件

### 步骤2：构建主程序（目录版）

使用 `walkietalkie_dir.spec` 配置文件：

- **输出**：`dist/LAN对讲机/` 目录
- **包含**：
  - LAN对讲机.exe（主程序）
  - 所有 Python 依赖（PyQt6、sounddevice等）
  - 程序模块（config、network、audio、ui）
  - 图标文件
- **特点**：
  - 目录结构，方便调试
  - 包含完整的运行时环境
  - 无需安装Python即可运行

### 步骤3：构建卸载程序

使用 `uninstall.spec` 配置文件：

- **输出**：`dist/Uninstall.exe`
- **功能**：
  - 删除程序文件
  - 清理注册表
  - 删除快捷方式
  - 删除配置文件

### 步骤4：构建安装程序

最复杂的步骤，会：

1. 创建临时目录 `installer_package/`
2. 复制主程序所有文件到 `app_files/`
3. 复制卸载程序
4. 复制安装向导脚本
5. 使用 PyInstaller 打包成单文件 exe
6. 清理临时文件

- **输出**：`dist/LAN对讲机_Setup.exe`
- **大小**：约 80-120 MB（包含所有依赖）
- **特点**：
  - 单文件，易于分发
  - 专业的安装向导界面
  - 自动处理依赖

### 步骤5：验证构建结果

检查生成的文件：

- ✅ `dist/LAN对讲机/LAN对讲机.exe`
- ✅ `dist/LAN对讲机_Setup.exe`
- ✅ `dist/Uninstall.exe`

## 构建输出

成功构建后，`dist/` 目录包含：

```
dist/
├── LAN对讲机/           # 主程序目录（约100MB）
│   ├── LAN对讲机.exe    # 主程序
│   ├── _internal/       # 依赖文件
│   │   ├── PyQt6/       # Qt库
│   │   ├── numpy/       # 数值计算
│   │   ├── audio/       # 音频模块
│   │   ├── config/      # 配置模块
│   │   ├── network/     # 网络模块
│   │   ├── ui/          # 界面模块
│   │   └── ...          # 其他依赖
│   ├── icon.ico
│   └── Uninstall.exe    # 卸载程序
│
├── LAN对讲机_Setup.exe  # 安装程序（约100MB）
└── Uninstall.exe        # 独立卸载程序
```

## 包含的依赖

安装程序会包含所有运行时依赖：

### 核心依赖
- **Python 3.12 运行时** - 完整的Python环境
- **PyQt6** - 图形界面框架（约40MB）
- **sounddevice** - 音频录制和播放
- **numpy** - 音频数据处理（约20MB）
- **keyboard** - 全局快捷键监听
- **pystray** - 系统托盘支持
- **Pillow** - 图像处理
- **pywin32** - Windows系统集成

### 程序模块
- `config/` - 配置管理
- `network/` - 网络通信
- `audio/` - 音频处理
- `ui/` - 用户界面

### 资源文件
- `icon.ico` - 程序图标

## 使用构建结果

### 开发测试

直接运行目录版：

```bash
dist\LAN对讲机\LAN对讲机.exe
```

优点：
- 快速测试
- 可以查看所有文件
- 便于调试

### 用户分发

分发安装程序：

```bash
dist\LAN对讲机_Setup.exe
```

优点：
- 单文件，易于传输
- 专业的安装体验
- 自动配置环境
- 支持卸载

## 故障排除

### 问题1：缺少依赖包

**错误信息**：`[FAIL] PyQt6 未安装`

**解决方案**：
```bash
pip install -r requirements.txt
pip install pyinstaller
```

### 问题2：找不到spec文件

**错误信息**：`[错误] 未找到 walkietalkie_dir.spec`

**解决方案**：
确保在项目根目录下运行 `build.py`

### 问题3：构建失败

**错误信息**：`[错误] 构建失败: ...`

**解决方案**：
1. 删除 `dist/` 和 `build/` 目录
2. 重新运行 `python build.py`
3. 查看详细错误信息

### 问题4：安装程序体积过大

**说明**：这是正常的

- 包含完整的 Python 运行时
- 包含 PyQt6（约40MB）
- 包含 numpy（约20MB）
- 总大小约 100MB 是正常的

**优化建议**：
- 已排除不需要的 PyQt6 模块
- 已排除测试和开发工具
- 进一步优化可能影响兼容性

### 问题5：PyInstaller 版本问题

**错误信息**：兼容性错误

**解决方案**：
```bash
# 升级 PyInstaller
pip install --upgrade pyinstaller

# 或使用特定版本
pip install pyinstaller==6.3.0
```

## 高级配置

### 修改打包配置

编辑 `walkietalkie_dir.spec`：

```python
# 添加隐藏导入
hiddenimports=[
    'your_module',
    ...
]

# 排除不需要的模块
excludes=[
    'unwanted_module',
    ...
]

# 添加数据文件
datas=[
    ('your_file', '.'),
    ...
]
```

### 自定义图标

替换 `icon.ico` 文件为自定义图标。

### 修改版本信息

编辑 `VERSION.txt` 文件。

## 构建清单

构建前检查：

- [ ] 已安装所有依赖（`pip install -r requirements.txt`）
- [ ] 已安装 PyInstaller（`pip install pyinstaller`）
- [ ] 代码已提交到 Git
- [ ] 版本号已更新
- [ ] 已测试所有功能

构建步骤：

- [ ] 运行 `python build.py`
- [ ] 检查构建日志无错误
- [ ] 测试 `dist/LAN对讲机/LAN对讲机.exe`
- [ ] 测试 `dist/LAN对讲机_Setup.exe`
- [ ] 验证安装程序功能
- [ ] 验证卸载程序功能

发布前检查：

- [ ] 在不同电脑上测试
- [ ] 测试全新安装
- [ ] 测试升级安装
- [ ] 测试卸载功能
- [ ] 检查开机自启动
- [ ] 检查音频设置界面
- [ ] 测试对讲功能

## 性能优化

当前优化：

1. **排除不需要的 PyQt6 模块** - 减小约 100MB
2. **排除测试工具** - 减小约 50MB
3. **使用目录模式** - 提高启动速度
4. **禁用 UPX 压缩** - 提高兼容性

可能的进一步优化：

1. **使用更小的 Python 嵌入式版本** - 复杂
2. **动态加载部分模块** - 可能影响功能
3. **使用 NSIS 等专业打包工具** - 学习成本高

## 参考资料

- [PyInstaller 文档](https://pyinstaller.org/)
- [PyQt6 文档](https://www.riverbankcomputing.com/static/Docs/PyQt6/)
- [sounddevice 文档](https://python-sounddevice.readthedocs.io/)

## 总结

使用 `build.py` 可以一键构建包含所有依赖的安装程序：

```bash
# 一键构建
python build.py

# 获得可分发的安装程序
dist/LAN对讲机_Setup.exe
```

构建的安装程序：
- ✅ 包含所有运行时依赖（PyQt6、sounddevice等）
- ✅ 无需用户安装 Python
- ✅ 专业的安装向导
- ✅ 完整的卸载功能
- ✅ 音频设置界面完整
- ✅ 支持所有程序功能

现在用户可以直接运行安装程序，无需任何额外配置！🎉

