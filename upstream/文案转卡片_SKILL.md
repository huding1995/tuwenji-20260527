# 小红书图文生成技能

## ⚠️ 执行前检查（必须完成，不得跳过）

当用户发送文案后，**必须立即执行以下步骤，不得直接开始生成HTML**：

### 🔴 强制询问+确认流程
在收到用户文案后，必须先问：
```
请问这些文案出自哪本书？作者是谁？需要显示什么标签？
```

**必须等待用户回答后，再向用户确认理解是否正确（见步骤1.5），必须得到用户明确确认后才能继续下一步。**

**禁止行为**：
- ❌ 禁止自行猜测书籍信息
- ❌ 禁止使用默认书籍信息
- ❌ 禁止跳过询问步骤
- ❌ 禁止在未确认书籍信息的情况下生成HTML

**检查清单**（执行前必须确认）：
- [ ] 已询问用户书籍信息（书名、作者、标签）
- [ ] 已收到用户的明确回答
- [ ] 已记录书籍信息到文案数据中
- [ ] **已向用户确认我的理解是否正确**
- [ ] **已收到用户明确回复"对的/继续"**
- [ ] 确认后才继续生成HTML

---

## 触发条件
当用户需要生成可下载的图文（1242×1660尺寸）时使用，特别是：
- 用户提供多段文案需要批量生成图文
- 需要带书籍信息卡片
- 要求左对齐、卡片在下方的设计风格

## 设计规范

### 基础参数
- **尺寸**：1242×1660px（固定）
- **输出格式**：PNG
- **对齐方式**：文字左对齐，卡片左对齐在内容下方

### 字体规范
- 主文案：64px，字重600，行高1.5
- 小字说明：28px，字重300，行高1.8
- 品牌文字：36px，字重600，字母间距12px
- 作者标注：32px，字母间距4px

### 间距规范
- 顶部内边距：100px
- 底部内边距：100px
- 左右内边距：80px
- 品牌文字下间距：40px
- 主文案行间距：24px
- 小字说明上间距：40px，下间距：30px
- 书籍卡片上间距：40px

### 颜色方案（根据主题选择）
- **蓝色系**：主色#3b82f6，渐变#1e3a5f→#0f172a，边框#3b82f6
- **橙色系**：主色#f97316，高亮#fb923c，渐变#1e3a5f→#0f172a，边框#f97316
- **绿色系**：主色#22c55e，渐变#14532d→#052e16，边框#22c55e
- **紫色系**：主色#a855f7，渐变#2e1065→#0f172a，边框#a855f7
- **青色系**：主色#06b6d4，渐变#164e63→#0f172a，边框#06b6d4

### 书籍卡片规范
- **位置**：在内容下方，左对齐
- **宽度**：480px
- **背景**：rgba(255, 255, 255, 0.06) + backdrop-filter blur(15px)
- **边框**：2px solid rgba(主色, 0.25)
- **圆角**：12px
- **内边距**：25px 30px
- **书名**：32px，字重700，白色，底部间距8px
- **作者**：20px，字重500，底部间距12px
- **标签**：16px，背景rgba(主色, 0.15)，主色文字，圆角4px
- **装饰横线**：width: 50px，height: 2px，rgba(主色, 0.4)

### 装饰元素
- 圆形边框：180×180px，3px边框，rgba(主色, 0.25)，位于右下区域
- 旋转方块：120×120px，rgba(主色, 0.08)，transform: rotate(45deg)
- 点阵：4个圆点，每个10px，rgba(主色, 0.35)，垂直间距18px
- 装饰块：70×70px，rgba(主色, 0.15)

## 工作流程

### 🔴 步骤1：询问书籍信息（强制执行，不得跳过）

**执行优先级：最高**

当用户提供文案后，必须立即询问：
```
请问这些文案出自哪本书？作者是谁？需要显示什么标签？
```

**等待用户回答**，记录以下信息：
- 书名
- 作者
- 书籍标签（如"巴菲特"、"诺贝尔奖"、"茅盾文学奖"等）

---

### 🔴 步骤1.5：确认书籍理解（新增，必须执行）

**在收到用户回答后、生成HTML之前，必须先向用户确认理解是否正确：**

1. 根据用户提供的书名和作者，结合文案内容，对书籍进行简要描述
2. 发送给用户确认，格式如下：

```
收到！我理解的是：

📖 【书名】
   作者：[用户说的作者]
   类型/简介：[根据书名和文案推断的内容简介，1-2句话]

请帮我确认：我理解得对吗？
- ✅ 对的，继续
- ❌ 不对，正确信息是：[等待用户纠正]
```

3. **必须等待用户回复"对的/对的继续"等明确确认后，才能继续生成HTML**
4. 如果用户纠正了信息，用正确信息替换后再继续

**禁止行为**：
- ❌ 用户说书名后不确认就自行生成
- ❌ 跳过这一步直接写代码
- ❌ 用户纠正后不更新就继续

---

### 步骤2：确认其他信息（可选）
在得到书籍信息后，可以继续询问：
- 每段文案的主题/核心观点
- 想传递的信息
- 是否有指定的话题标签
- 每张图的配色偏好（或根据主题自动适配）

---

### 步骤3：生成HTML文件

### 2. 生成HTML文件
使用以下标准模板，根据用户需求替换内容：

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>图文生成</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'PingFang SC', 'Microsoft YaHei', sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            background: #333;
        }

        .poster-container {
            width: 1242px;
            height: 1660px;
            position: relative;
            overflow: hidden;
            background: linear-gradient(180deg, #1e3a5f 0%, #0f172a 100%);
            border: 8px solid #f97316;
        }

        .bg-gradient {
            position: absolute;
            width: 100%;
            height: 100%;
            background:
                radial-gradient(ellipse at 30% 20%, rgba(59, 130, 246, 0.15) 0%, transparent 50%),
                radial-gradient(ellipse at 70% 80%, rgba(249, 115, 22, 0.1) 0%, transparent 50%);
        }

        .content {
            position: relative;
            z-index: 2;
            width: 100%;
            height: 100%;
            display: flex;
            flex-direction: column;
            padding: 100px 80px 100px 80px;
        }

        .brand {
            font-size: 36px;
            font-weight: 600;
            color: rgba(255, 255, 255, 0.9);
            letter-spacing: 12px;
            margin-bottom: 40px;
            text-transform: uppercase;
        }

        .main-title {
            flex: 1;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: flex-start;
        }

        .title-line {
            font-size: 64px;
            font-weight: 600;
            color: #ffffff;
            line-height: 1.5;
            margin-bottom: 24px;
            text-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
            text-align: left;
        }

        .title-line.highlight {
            color: #fb923c;
        }

        .description {
            font-size: 28px;
            color: rgba(255, 255, 255, 0.6);
            margin-top: 40px;
            margin-bottom: 30px;
            line-height: 1.8;
            text-align: left;
            max-width: 900px;
            font-weight: 300;
            padding-left: 20px;
            border-left: 4px solid #fb923c;
        }

        .author {
            font-size: 32px;
            color: rgba(255, 255, 255, 0.7);
            margin-top: auto;
            letter-spacing: 4px;
        }

        .author::before {
            content: '— ';
            color: #fb923c;
        }

        .bottom-line {
            width: 100%;
            height: 4px;
            background: linear-gradient(90deg, transparent, #fb923c, transparent);
            margin-top: auto;
            opacity: 0.5;
        }

        /* 书籍卡片 */
        .book-card {
            position: relative;
            width: 480px;
            background: rgba(255, 255, 255, 0.06);
            border: 2px solid rgba(249, 115, 22, 0.25);
            border-radius: 12px;
            padding: 25px 30px;
            backdrop-filter: blur(15px);
            box-shadow: 0 6px 24px rgba(0, 0, 0, 0.25);
            margin-top: 40px;
            align-self: flex-start;
        }

        .book-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 30px;
            right: 30px;
            height: 2px;
            background: linear-gradient(90deg, transparent, #fb923c, transparent);
        }

        .book-title {
            font-size: 32px;
            font-weight: 700;
            color: #ffffff;
            margin-bottom: 8px;
            line-height: 1.3;
            text-shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
        }

        .book-author {
            font-size: 20px;
            color: rgba(255, 255, 255, 0.75);
            margin-bottom: 12px;
            font-weight: 500;
        }

        .book-author::before {
            content: '作者：';
            font-size: 18px;
            color: rgba(255, 255, 255, 0.5);
            font-weight: 400;
            margin-right: 6px;
        }

        .book-divider {
            width: 50px;
            height: 2px;
            background: rgba(249, 115, 22, 0.4);
            margin-bottom: 12px;
        }

        .book-tag {
            display: inline-block;
            padding: 5px 14px;
            background: rgba(249, 115, 22, 0.15);
            color: #fb923c;
            font-size: 16px;
            border-radius: 4px;
            font-weight: 500;
        }

        /* 装饰形状 */
        .shape-circle {
            position: absolute;
            width: 180px;
            height: 180px;
            border: 3px solid rgba(251, 146, 60, 0.25);
            border-radius: 50%;
            bottom: 250px;
            right: 100px;
        }

        .shape-square {
            position: absolute;
            width: 120px;
            height: 120px;
            background: rgba(249, 115, 22, 0.08);
            bottom: 180px;
            right: 200px;
            transform: rotate(45deg);
        }

        .shape-dots {
            position: absolute;
            top: 650px;
            right: 120px;
        }

        .dot {
            width: 10px;
            height: 10px;
            background: rgba(249, 115, 22, 0.35);
            border-radius: 50%;
            margin-bottom: 18px;
        }

        .top-block {
            position: absolute;
            width: 70px;
            height: 70px;
            background: rgba(251, 146, 60, 0.15);
            top: 350px;
            right: 260px;
        }
    </style>
</head>
<body>
    <div class="poster-container" id="poster">
        <div class="bg-gradient"></div>

        <div class="shape-circle"></div>
        <div class="shape-square"></div>
        <div class="top-block"></div>
        <div class="shape-dots">
            <div class="dot"></div>
            <div class="dot"></div>
            <div class="dot"></div>
            <div class="dot"></div>
        </div>

        <div class="content">
            <div class="brand">XIAOHUDUSHULANG</div>

            <div class="main-title">
                <!-- 主文案 -->
                <div class="title-line">对于利益相关的人</div>
                <div class="title-line highlight">要展示你的实力和智力</div>
                <div class="title-line">对于利益不相关的人</div>
                <div class="title-line highlight">展示你的礼貌就好</div>

                <!-- 小字说明 -->
                <div class="description">
                    人际交往的核心在于分寸。对合作伙伴和利益相关者，展现专业能力和智慧；对普通人，保持礼貌和尊重即可。
                </div>

                <!-- 书籍卡片（可选） -->
                <div class="book-card">
                    <div class="book-title">一句顶一万句</div>
                    <div class="book-author">刘震云</div>
                    <div class="book-divider"></div>
                    <div class="book-tag">茅盾文学奖</div>
                </div>
            </div>

            <div class="author">小胡读书狼</div>
            <div class="bottom-line"></div>
        </div>
    </div>

    <div style="position: fixed; top: 20px; right: 20px; z-index: 1000;">
        <button id="downloadBtn" style="
            padding: 15px 30px;
            font-size: 18px;
            background: #f97316;
            color: white;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.3);
            transition: all 0.3s;
        " onmouseover="this.style.transform='scale(1.05)'" onmouseout="this.style.transform='scale(1)'">
            📥 下载图片
        </button>
    </div>

    <script src="https://html2canvas.hertzen.com/dist/html2canvas.min.js"></script>
    <script>
        document.getElementById('downloadBtn').addEventListener('click', async () => {
            const poster = document.getElementById('poster');
            const btn = document.getElementById('downloadBtn');

            btn.textContent = '⏳ 生成中...';
            btn.disabled = true;

            try {
                const canvas = await html2canvas(poster, {
                    scale: 1,
                    width: 1242,
                    height: 1660,
                    useCORS: true,
                    backgroundColor: null
                });

                const link = document.createElement('a');
                link.download = '图文_主题名称.png';
                link.href = canvas.toDataURL('image/png');
                link.click();

                btn.textContent = '✅ 下载成功！';
                setTimeout(() => {
                    btn.textContent = '📥 下载图片';
                    btn.disabled = false;
                }, 2000);
            } catch (error) {
                console.error('下载失败:', error);
                btn.textContent = '❌ 下载失败';
                setTimeout(() => {
                    btn.textContent = '📥 下载图片';
                    btn.disabled = false;
                }, 2000);
            }
        });
    </script>
</body>
</html>
```

### 3. 配色适配
根据文案主题自动选择配色：
- 人生/成长类：绿色系
- 人际/利益类：橙色系
- 态度/观点类：紫色系
- 能力/形象类：青色系
- 经济/思考类：蓝色系

修改以下变量：
- `.poster-container` 的 `border` 颜色
- `.bg-gradient` 的径向渐变颜色
- `.title-line.highlight` 的颜色
- `.description` 的 `border-left` 颜色
- `.author::before` 的颜色
- `.bottom-line` 的渐变颜色
- `.book-card` 的 `border` 颜色、背景、标签等
- 所有装饰元素的颜色

### 4. 批量生成（推荐方式）
**多张图文应该生成在一个HTML文件中，支持批量下载**

创建一个包含所有图文的HTML页面：
- 使用垂直布局展示所有图文
- 每张图有独立的"下载"按钮
- 添加"批量下载所有"按钮，一次性下载所有图片
- 文件名格式：`posters_batch_书籍名.html`

单张图（仅测试或特殊需求）：
- 文件名格式：`poster_group_01.html`, `poster_group_02.html` 等

### 5. 预览和下载
使用 `preview_url` 工具打开HTML文件，用户可直接在浏览器中点击下载按钮或批量下载

## 命名规范
- 测试版本：`poster_001_v2.html`, `poster_001_v3.html` 等（避免缓存）
- 正式版本：`poster_group_01.html`, `poster_group_02.html` 等
- 带书籍的版本：`poster_with_book.html`

## 渲染与截图注意事项

### 🔴 禁止将下载按钮放进海报元素内
批量下载按钮、预览控件等 UI 元素**必须放在 `.poster-container` 之外**，使用 `position: fixed` 固定在页面上，否则截图时会污染最终图片。

### ✅ 正确的 HTML 结构
```html
<!-- 页面级 UI 控件（fixed，不属于任何海报） -->
<div class="batch-controls" style="position: fixed; ...">
    <button>批量下载全部</button>
</div>

<!-- 各个海报容器（最终图片的来源） -->
<div class="poster-container" id="poster1">...</div>
<div class="poster-container" id="poster2">...</div>
```

### ✅ 截图脚本必须隐藏 fixed 元素
所有截图脚本（render、extract）在截图之前必须注入 CSS 隐藏 fixed 元素：
```python
await page.add_style_tag(content="""
    .batch-controls, .download-section, .download-btn,
    [style*="position: fixed"], [id*="downloadBtn"] {
        display: none !important;
    }
""")
```
`extract_images_from_html.py` 和 `render_cards.py` 已内置此逻辑，勿删除。

---

## 注意事项

### 🔴 关键规则（违反即视为执行失败）
1. **必须询问书籍信息**：收到文案后必须先询问书籍信息（书名、作者、标签），不得跳过或自行猜测
2. **必须确认理解正确**：收到书名后，必须先向用户确认我理解的是哪本书，得到明确回复后才能继续
3. **必须等待用户确认**：询问和确认后必须等待用户明确回复"对的/继续"，不能自己假设或使用默认值

### 📋 执行规范
3. **批量下载**：多张图文应放在一个HTML文件中，支持批量下载，而不是生成多个文件
4. **避免缓存**：每次修改后生成新文件名，确保用户看到最新效果
5. **文字为主**：用户提供的文案是主体，小字说明为辅助，不要喧宾夺主
6. **卡片位置**：书籍卡片必须在内容下方左对齐，不要放在右上角
7. **间距控制**：确保上半部分不空，整体内容上移
8. **左对齐原则**：所有主要文字和卡片都左对齐
9. **颜色一致性**：同一套图的设计风格保持一致，配色可以变化

### 🚫 禁止行为清单
- ❌ 收到文案后直接生成HTML，不询问书籍信息
- ❌ 收到书名后不确认就自行生成
- ❌ 自行猜测书籍名称、作者或标签
- ❌ 使用默认书籍信息（如"暂无"、"未知"等）
- ❌ 在未得到用户明确确认的情况下继续执行
- ❌ 用户纠正信息后不更新就继续

## 技术依赖
- html2canvas.js：https://html2canvas.hertzen.com/dist/html2canvas.min.js
