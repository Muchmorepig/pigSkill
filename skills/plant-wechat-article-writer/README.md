# plant-wechat-article-writer

植物科研周报与微信公众号文章写作Skill，包含两个模式：

**检索型周报**：优先自上一期以来的论文；至少5项、4个不同期刊/平台、3个板块；同刊原则上最多1篇，最多2篇必须解释；必要时回溯2–4周，核验原文日期与证据并跨期去重。聊天提供完整科研精读版（末尾保留优先3篇），同时生成单独的微信公众号HTML（无优先精读栏目）。

**普通素材改写**：把已有论文清单、研究笔记或工具材料整理为Markdown公众号文章，用户明确要求时也可生成HTML，不强制周报数量约束。

每篇在中文标题下方放置加粗“原文：英文题名”直接链接。预印本须明确“未经同行评议”，HTML用红色加粗。使用自然准确的中文，减少机械否定转折句式。

## 安装

在Codex中运行：

    $skill-installer install https://github.com/Muchmorepig/pigSkill/tree/main/skills/plant-wechat-article-writer

也可复制整个Skill目录至 $HOME/.agents/skills/plant-wechat-article-writer/，并保留references目录，安装后如未出现可重启Codex。

## 示例

周报：
    使用 $plant-wechat-article-writer，检索本期高质量植物研究，先核验来源并去重，交付科研精读版和微信公众号HTML。

素材改写：
    使用 $plant-wechat-article-writer，把我的论文清单改写成公众号文章，保存为标题.md。

参考文件：weekly-report-policy.md（检索核验）、wechat-html-style.md（HTML）、article-structures.md（文章结构）、editorial-style.md（文字规范）、research-entry-patterns.md（研究类型）、quality-checklist.md（终检）。
