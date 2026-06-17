# 用 GitHub Actions 打包 Windows EXE

这个目录已经配置好 GitHub Actions，可以在 GitHub 的 Windows 机器上自动生成 `PdfToImages.exe`。

## 一次性准备

1. 在 GitHub 新建一个空仓库，例如 `pdf-to-images-windows`。
2. 把当前 `pdf-to-images-windows` 整个目录上传到这个仓库。
3. 确认仓库里能看到：

```text
.github/workflows/build-windows-exe.yml
exe-version/pdf_to_images_gui.py
exe-version/requirements.txt
```

## 手动打包

1. 打开 GitHub 仓库页面。
2. 点顶部 `Actions`。
3. 左侧选择 `Build Windows EXE`。
4. 点 `Run workflow`。
5. 等待任务完成。
6. 打开最新一次运行记录，在页面底部 `Artifacts` 下载：
   - `PdfToImages.exe`
   - 或 `PdfToImages-windows-zip`

最终用户只需要 `PdfToImages.exe`。

## 自动打包

推送到 `main` 或 `master` 分支时，如果改动了下面文件，会自动打包：

```text
exe-version/**
.github/workflows/build-windows-exe.yml
```

## 说明

- GitHub 会使用 `windows-latest` 运行器打包，所以生成的是 Windows EXE。
- workflow 使用 Python 3.12、PyMuPDF、PyInstaller。
- 打包产物保留 30 天。
- 用户不需要安装 Python、Poppler 或 `pdftoppm.exe`。
