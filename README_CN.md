# Windows PDF 转图片小工具

GitHub Actions 会生成两个版本：

- `PdfToImages.exe`：适用于 Windows 10/11。
- `PdfToImages-Win7.exe`：适用于 Windows 7 SP1 64 位及更新系统。

## 推荐：EXE版，最终用户不用安装任何东西

如果你想做成最傻瓜式的工具，用 `exe-version` 目录：

```text
exe-version
├─ pdf_to_images_gui.py
├─ build-exe.bat
├─ requirements.txt
└─ README_CN.md
```

在 Windows 打包电脑上双击：

```text
exe-version\build-exe.bat
```

生成：

```text
exe-version\dist\PdfToImages.exe
```

最终只把这个 `PdfToImages.exe` 发给用户即可。用户不用安装 Python、Poppler 或 `pdftoppm.exe`。

---

# 旧版：Poppler脚本版

## 最简单用法

1. 把要转换的 PDF 放到这个文件夹里。
2. 双击 `convert-pdf-to-images.bat`。
3. 转换后的图片在 `output\pdf-images\PDF文件名\` 下面。

也可以把一个或多个 PDF 直接拖到 `convert-pdf-to-images.bat` 上。

## 输出规则

- 每页输出一张 PNG 图片。
- 默认清晰度是 200 DPI。
- 文件名是 `page-001.png`、`page-002.png`、`page-003.png`。
- 每个 PDF 会单独生成一个同名输出目录。

## 第一次使用前

这个工具依赖 Poppler 里的 `pdftoppm.exe`。

如果双击后提示 `pdftoppm.exe was not found`，按下面方式处理：

1. 下载 Windows 版 Poppler。
2. 解压后，把包含 `pdftoppm.exe` 的目录放到以下任一位置：
   - `poppler\bin\`
   - `poppler\Library\bin\`
   - `tools\poppler\bin\`
   - `tools\poppler\Library\bin\`
3. 再双击 `convert-pdf-to-images.bat`。

如果你已经把 Poppler 加到了系统 `PATH`，不需要复制 Poppler，直接运行即可。

## 目录示例

```text
pdf-to-images-windows
├─ convert-pdf-to-images.bat
├─ convert-pdf-to-images.ps1
├─ your-file.pdf
└─ output
   └─ pdf-images
      └─ your-file
         ├─ page-001.png
         ├─ page-002.png
         └─ page-003.png
```

## 高级用法

可以在 PowerShell 里指定 DPI：

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\convert-pdf-to-images.ps1 -Dpi 300 .\your-file.pdf
```

300 DPI 更清晰，但生成的图片更大。
