# GitHub Actions 自动打包使用说明

## 📋 前置条件

1. 一个 GitHub 账号
2. 项目代码已推送到 GitHub

---

## 🚀 使用步骤

### 第一步：创建 GitHub 仓库

1. 访问 https://github.com/new
2. 创建一个新仓库（Private 或 Public 都可以）
3. 不需要初始化 README、.gitignore 或 LICENSE

### 第二步：推送代码到 GitHub

在项目目录下打开终端，执行：

```powershell
# 初始化 Git
git init

# 添加文件
git add .

# 提交
git commit -m "Initial commit"

# 关联远程仓库（替换为你的仓库地址）
git remote add origin https://github.com/你的用户名/仓库名.git

# 推送到 GitHub
git branch -M main
git push -u origin main
```

### 第三步：触发自动打包

推送成功后，GitHub Actions 会自动开始打包！

1. 访问你的 GitHub 仓库
2. 点击顶部的 **Actions** 标签
3. 你会看到正在运行的 workflow
4. 等待约 2-5 分钟，打包完成

### 第四步：下载打包好的文件

打包完成后：

1. 点击已完成的 workflow run
2. 滚动到页面底部的 **Artifacts** 区域
3. 你会看到两个文件：
   - `RDTimesheet-Server-windows-latest.zip` - Windows 版本
   - `RDTimesheet-Server-macos-latest.zip` - Mac 版本
4. 点击下载即可

---

## 🔧 手动触发打包

如果你想手动触发打包（不需要推送代码）：

1. 访问 GitHub 仓库的 **Actions** 标签
2. 点击左侧的 **Build Executables**
3. 点击右侧的 **Run workflow** 按钮
4. 点击绿色的 **Run workflow** 确认

---

## 📦 文件说明

下载后的压缩包包含：

- **Windows 版本**：`RDTimesheet-Server-Windows.exe` (约 15MB)
- **Mac 版本**：`RDTimesheet-Server-Mac` (约 15MB)

---

## 💻 Mac 用户使用说明

Mac 用户下载后需要做以下操作：

1. 解压下载的文件
2. 打开终端，进入文件所在目录
3. 给文件添加执行权限：
   ```bash
   chmod +x RDTimesheet-Server-Mac
   ```
4. 双击运行或在终端运行：
   ```bash
   ./RDTimesheet-Server-Mac
   ```

**注意**：如果 Mac 提示「无法打开，因为无法验证开发者」，请：
1. 打开「系统设置」→「隐私与安全性」
2. 滚动到底部，点击「仍要打开」

---

## ⚙️ 自定义配置

如果你想修改打包配置，编辑 `.github/workflows/build.yml` 文件即可。

---

## ❓ 常见问题

### Q: 打包失败怎么办？
A: 查看 Actions 日志，根据错误信息排查问题。

### Q: 可以只打包一个平台吗？
A: 可以！编辑 `build.yml`，在 `matrix.os` 中只保留你需要的平台。

### Q: 打包好的文件保留多久？
A: 默认保留 30 天，可在 `build.yml` 中修改 `retention-days`。
