# 🔧 LAN对讲机 - 故障排除指南

## 📋 目录

1. [安装问题](#安装问题)
2. [运行问题](#运行问题)
3. [连接问题](#连接问题)
4. [音频问题](#音频问题)
5. [快捷键问题](#快捷键问题)
6. [打包问题](#打包问题)

---

## 安装问题

### ❌ pip install 失败

**错误信息**: `ERROR: Could not find a version that satisfies the requirement`

**解决方案**:
```bash
# 1. 更新pip
python -m pip install --upgrade pip

# 2. 使用国内镜像源
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple

# 3. 逐个安装依赖
pip install PyQt6
pip install sounddevice
pip install numpy
pip install keyboard
pip install pystray
pip install Pillow
```

### ❌ sounddevice 安装失败

**错误信息**: `error: Microsoft Visual C++ 14.0 is required`

**解决方案**:
1. 下载安装 [Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)
2. 或下载预编译的wheel文件：
   - 访问 https://www.lfd.uci.edu/~gohlke/pythonlibs/#sounddevice
   - 下载对应Python版本的whl文件
   - 运行: `pip install 下载的文件.whl`

---

## 运行问题

### ❌ 程序启动后立即崩溃

**可能原因**:
1. 端口被占用
2. 音频设备问题
3. 权限不足

**解决方案**:
```bash
# 1. 检查端口占用
netstat -ano | findstr "9527"

# 2. 以管理员身份运行
# 右键程序 -> 以管理员身份运行

# 3. 查看错误日志
# 在命令行运行: python main.py
# 查看具体错误信息
```

### ❌ 找不到音频设备

**错误信息**: `No audio input/output devices found`

**解决方案**:
1. 检查麦克风和扬声器是否正常连接
2. 在Windows设置中检查音频设备
3. 更新音频驱动程序
4. 运行以下代码测试：
```python
import sounddevice as sd
print(sd.query_devices())
```

### ❌ 快捷键监听失败

**错误信息**: `Failed to register hotkey`

**解决方案**:
1. 以管理员身份运行程序
2. 更换快捷键组合（避免冲突）
3. 检查是否有其他程序占用了快捷键

---

## 连接问题

### ❌ 无法加入房间

**检查清单**:
- [ ] 房间名称正确
- [ ] 房主IP地址正确
- [ ] 在同一局域网内
- [ ] 防火墙允许程序通过
- [ ] 端口号一致
- [ ] 房主程序正在运行

**测试连接**:
```bash
# 1. ping房主IP
ping 192.168.1.100

# 2. 测试端口
telnet 192.168.1.100 9527
# 或使用 Test-NetConnection (PowerShell)
Test-NetConnection -ComputerName 192.168.1.100 -Port 9527
```

### ❌ 防火墙阻止

**Windows防火墙配置**:
1. 打开"Windows Defender 防火墙"
2. 点击"允许应用通过防火墙"
3. 点击"更改设置"
4. 找到"LAN对讲机"或"Python"
5. 勾选"专用"和"公用"
6. 点击确定

**或者临时关闭防火墙测试**:
```
控制面板 -> Windows Defender 防火墙 -> 启用或关闭 -> 关闭
```

### ❌ 不在同一局域网

**检查方法**:
```bash
# 查看本机IP
ipconfig

# 检查网关
# 如果IP前三段相同（如192.168.1.x）通常表示在同一网段
```

**解决方案**:
- 连接到同一WiFi
- 或使用有线网络连接到同一路由器
- 或使用网络桥接

---

## 音频问题

### ❌ 听不到对方声音

**检查清单**:
- [ ] 音量未静音
- [ ] 扬声器/耳机正常工作
- [ ] 对方确实在讲话
- [ ] 网络连接正常
- [ ] 程序未最小化或挂起

**测试音频输出**:
```python
# 运行测试脚本
import sounddevice as sd
import numpy as np

# 播放测试音
duration = 1  # 秒
frequency = 440  # Hz
sample_rate = 16000

t = np.linspace(0, duration, int(sample_rate * duration))
audio = np.sin(2 * np.pi * frequency * t)
sd.play(audio, sample_rate)
sd.wait()
```

### ❌ 对方听不到我的声音

**检查清单**:
- [ ] 麦克风未静音
- [ ] 麦克风权限已授予
- [ ] 麦克风正常工作
- [ ] 程序未设置为静音
- [ ] 快捷键正确按下

**麦克风权限设置**:
1. Windows设置 -> 隐私 -> 麦克风
2. 允许应用访问麦克风：开
3. 选择可访问麦克风的应用：开

**测试麦克风**:
```python
# 运行测试脚本
import sounddevice as sd

print("开始录音5秒...")
recording = sd.rec(int(5 * 16000), samplerate=16000, channels=1)
sd.wait()
print("播放录音...")
sd.play(recording, 16000)
sd.wait()
print("完成")
```

### ❌ 声音断断续续

**可能原因**:
- 网络不稳定
- CPU占用过高
- 音频缓冲区太小

**解决方案**:
1. 关闭其他占用网络的程序
2. 关闭其他占用CPU的程序
3. 使用有线网络替代WiFi
4. 减少房间内人数

---

## 快捷键问题

### ❌ 按快捷键没反应

**检查清单**:
- [ ] 已加入房间
- [ ] 未设置为静音
- [ ] 快捷键组合正确
- [ ] 快捷键未被其他程序占用
- [ ] 程序以管理员身份运行

**常见冲突的快捷键**:
- `Ctrl+Alt+Del` - Windows系统保留
- `Win+L` - Windows锁屏
- `Alt+Tab` - Windows切换窗口
- `Ctrl+Shift+Esc` - 任务管理器

**推荐的快捷键**:
- `Ctrl+Alt+T`
- `Ctrl+Shift+Space`
- `Alt+\``
- `F12`（单键）

### ❌ 快捷键格式错误

**正确格式**:
```
ctrl+alt+t          ✅ 正确
ctrl + alt + t      ❌ 不要有空格
Ctrl+Alt+T          ✅ 大小写不敏感
control+alt+t       ❌ 使用ctrl而非control
```

---

## 打包问题

### ❌ PyInstaller 打包失败

**错误: ModuleNotFoundError**

**解决方案**:
```bash
# 1. 安装pyinstaller
pip install pyinstaller

# 2. 清理缓存
pyinstaller --clean walkietalkie.spec

# 3. 使用spec文件打包
pyinstaller walkietalkie.spec
```

### ❌ 打包后运行报错

**错误: Failed to execute script**

**解决方案**:
```bash
# 1. 使用console模式查看错误
# 修改walkietalkie.spec: console=True

# 2. 添加缺失的依赖
# 在spec文件的hiddenimports中添加

# 3. 检查数据文件
# 确保datas包含所有必要文件
```

### ❌ exe文件过大

**优化方案**:
1. 使用UPX压缩:
```bash
# 下载UPX: https://upx.github.io/
# 将upx.exe放到PATH中
# 在spec文件中设置: upx=True
```

2. 排除不必要的包:
```python
# 在spec文件中添加
excludes=['matplotlib', 'pandas', 'scipy']
```

---

## 🔍 调试技巧

### 启用详细日志

修改 `main.py`，添加日志记录：
```python
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename='walkietalkie.log'
)
```

### 检查配置文件

配置文件位置：
```
C:\Users\你的用户名\.walkietalkie\config.json
```

删除配置文件可恢复默认设置。

### 网络抓包

使用Wireshark抓包分析：
1. 安装Wireshark
2. 捕获网络接口
3. 过滤器: `udp.port == 9527`
4. 查看数据包

---

## 📞 获取帮助

如果以上方法都无法解决问题：

1. **查看完整文档**: README.md
2. **检查配置**: 删除配置文件重新设置
3. **重装依赖**: 
   ```bash
   pip uninstall -r requirements.txt -y
   pip install -r requirements.txt
   ```
4. **提交Issue**: 附上错误日志和系统信息

---

**系统信息收集**:
```bash
# Python版本
python --version

# 已安装的包
pip list

# 系统信息
systeminfo | findstr /B /C:"OS Name" /C:"OS Version"
```

祝你顺利解决问题！🎉

