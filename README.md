# Speedtest 网页工具

一个简单而强大的网页应用，用于执行 speedtest 脚本并实时显示测试结果。

## 功能特性

- 🌐 现代化的网页界面
- ⚡ 实时显示 speedtest 输出
- 🎛️ 完整的控制功能（运行、停止、清空）
- 🔄 自动状态检查
- 📱 响应式设计，支持移动设备
- 🛡️ 基本的安全措施

## 技术栈

- **后端**: Python Flask
- **前端**: HTML5 + CSS3 + Vanilla JavaScript
- **实时通信**: Server-Sent Events (SSE)
- **样式**: 现代渐变设计

## 系统要求

- Ubuntu 24.04 (或其他 Linux 发行版)
- Python 3.6+
- speedtest 脚本位于 `/usr/local/bin/speedtest`

## 快速开始

### 1. 安装 Speedtest CLI (如果尚未安装)

```bash
# 安装 Ookla Speedtest CLI
curl -s https://packagecloud.io/install/repositories/ookla/speedtest-cli/script.deb.sh | sudo bash
sudo apt-get install speedtest

# 或者使用其他 speedtest 工具，确保脚本位于 /usr/local/bin/speedtest
```

### 2. 启动应用

```bash
# 使用提供的启动脚本（推荐）
./start.sh

# 或者手动启动
pip3 install -r requirements.txt
python3 app.py
```

### 3. 访问应用

打开浏览器访问: http://localhost:5000

## 项目结构

```
.
├── app.py              # Flask 主应用
├── requirements.txt    # Python 依赖
├── start.sh           # 启动脚本
├── templates/
│   └── index.html     # 前端页面
├── static/
│   └── js/           # 静态资源目录
└── README.md         # 项目文档
```

## API 接口

### 启动测试
```
POST /run_speedtest
```

### 停止测试
```
POST /stop_speedtest
```

### 获取状态
```
GET /status
```

### 实时输出流
```
GET /stream
```

## 安全特性

- ✅ 脚本路径验证
- ✅ 执行权限检查
- ✅ 进程管理
- ✅ 输入验证
- ✅ 错误处理

## 使用说明

1. **运行测试**: 点击"运行测试"按钮开始 speedtest
2. **实时输出**: 测试结果会实时显示在下方的输出区域
3. **停止测试**: 如需中断测试，点击"停止测试"按钮
4. **清空输出**: 点击"清空输出"按钮清除显示内容
5. **状态显示**: 顶部会显示当前测试状态

## 故障排除

### speedtest 脚本不存在
```bash
# 检查脚本是否存在
ls -la /usr/local/bin/speedtest

# 如果不存在，安装 speedtest-cli
sudo apt-get update
sudo apt-get install speedtest-cli
```

### 权限问题
```bash
# 添加执行权限
sudo chmod +x /usr/local/bin/speedtest
```

### 端口被占用
```bash
# 检查端口占用
netstat -tlnp | grep :5000

# 修改 app.py 中的端口号
# 将 app.run(host='0.0.0.0', port=5000, debug=True) 
# 改为其他端口，如 port=8080
```

## 自定义配置

### 修改脚本路径
编辑 `app.py` 文件中的 `script_path` 变量：

```python
script_path = "/path/to/your/speedtest/script"
```

### 修改端口
编辑 `app.py` 文件最后一行：

```python
app.run(host='0.0.0.0', port=8080, debug=True)
```

## 开发说明

### 添加新功能
1. 在 `app.py` 中添加新的路由
2. 在 `templates/index.html` 中添加相应的前端逻辑
3. 更新 API 文档

### 样式定制
- 主要样式定义在 `templates/index.html` 的 `<style>` 标签中
- 使用 CSS 变量便于主题定制

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！

## 支持

如有问题，请创建 Issue 或联系开发者。