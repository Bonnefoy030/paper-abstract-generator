# 科研论文摘要生成器 📄

一键生成论文摘要和关键词，自动保存到本地。

## 功能特点

- ✨ **智能摘要生成**：300-400 字学术规范摘要
- 🔑 **自动提取关键词**：5-8 个专业术语
- 📁 **自动保存结果**：Markdown + 纯文本双格式
- 🐳 **Docker 一键启动**：零配置即可使用

---

## 快速开始

### 1. 克隆项目
```bash
git clone https://github.com/yourname/paper-abstract-generator.git
cd paper-abstract-generator
```

### 2. 启动接收服务
```bash
docker-compose up -d
```

### 3. 导入 Dify 工作流
- 打开你的 Dify（http://localhost 或其他地址）
- 进入 **工作室** → **导入 DSL**
- 选择 `workflow/摘要生成.yml`

### 4. 开始使用
- 在 Dify 运行工作流
- 上传论文文件，输入目标字数
- 查看 `outputs/` 文件夹中的生成结果

---

## 项目结构

```
.
├── docker-compose.yml          # 启动接收服务
├── README.md                   # 本文件
├── receiver/                   # 结果接收服务
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
├── tutorial/                   # 完整搭建教程
│   └── README.md               # 从零开始搭建工作流
├── workflow/                   # Dify 工作流配置
│   └── 摘要生成.yml
└── outputs/                    # 生成的报告（自动创建）
```

---

## 常用命令

```bash
# 启动服务
docker-compose up -d

# 查看服务状态
curl http://localhost:5002/health

# 停止服务
docker-compose down

# 查看日志
docker-compose logs -f
```

---

## 两种方式使用

### 方式一：直接使用（推荐）
按上面的**快速开始**步骤，导入工作流即可。

### 方式二：从零搭建
参考 `tutorial/README.md` 的详细教程，一步步自己搭建工作流，学习每个节点的配置。

---

## 输出示例

```markdown
# 论文摘要报告

---

## 📝 摘要

【生成的学术摘要内容...】

---

## 🔑 关键词

深度学习; 自然语言处理; 摘要生成; Transformer

---

## 📊 论文信息

{"paper_type": "研究型", "research_field": "计算机科学", ...}
```

---

## 前提条件

- 已安装 [Docker Desktop](https://www.docker.com/products/docker-desktop)
- 已运行 Dify（独立安装）
- 约 100MB 磁盘空间

---

## 问题排查

**Q: 服务启动后无法访问？**  
A: 检查端口 5002 是否被占用：`lsof -i :5002`

**Q: Dify 提示 HTTP 请求失败？**  
A: 确保接收服务已启动：`curl http://localhost:5002/health`

**Q: 文件没有保存到 outputs？**  
A: 检查 Docker 挂载权限，或查看日志 `docker-compose logs`

---

## 贡献

欢迎提 Issue 和 PR！

---

**Happy Researching! 🎉**
