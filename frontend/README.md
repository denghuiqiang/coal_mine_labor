Frontend 简单说明
=================

这是一个非常小的前端示例，用于在浏览器中展示并处理后端的 `AlertRecord`。

本示例未使用构建工具 — 文件为静态资源，直接通过静态文件服务器提供即可。

运行方法：

静态方式（无需 Node）：

```powershell
cd frontend
python -m http.server 3000
# 在浏览器打开 http://localhost:3000
```

使用 Vite（更适合开发与打包）：

```powershell
cd frontend
npm install
npm run dev      # 开发服务器
npm run build    # 生成静态包到 dist/
npm run preview  # 预览构建结果
```

页面通过相对路径调用 `/api/alerts/records/`，请确保后端运行于同一主机或为跨域配置 CORS/代理（项目已包含 `django-cors-headers` 开发配置）。
