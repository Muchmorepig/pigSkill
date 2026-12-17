# plant-wechat-article-writer

按单篇科学质量筛选植物研究，目标至少 5 项，尽量跨板块。核验原文，跨期去重，不设期刊配额或阅读排名。

- **个人精读版**在聊天和私人归档中解释背景、术语、对照、数据和推断依据。逐篇给出读图建议及相关的研究启发，有合适原图时注明建议截图的位置。
- **公众号 HTML** 将来源统计放在英文刊头下。每篇保留加粗的重点结论和一处「亮点」。原文信息后可插入该论文的截图。末尾只写本期小结。见[排版模板](assets/weekly-wechat.html)和[离线生成方法](references/render-weekly.md)。
- **独立封面**以[剪纸样图](assets/papercut-cover-reference.png)为固定视觉参考，按本期研究重选植物和器官。见[封面规范](references/papercut-cover.md)。

两版均保留加粗的原文链接与准确发表信息，公开版预印本用红色粗体。Humanizer 可用时分别审校两版，再回查原始证据。普通素材改写可单独输出 Markdown 或 HTML。

## 安装

    $skill-installer install https://github.com/Muchmorepig/pigSkill/tree/main/skills/plant-wechat-article-writer

也可复制整个目录至 `$HOME/.agents/skills/plant-wechat-article-writer/`，保留 references、assets、scripts 和 agents 子目录。

## 示例

    使用 $plant-wechat-article-writer 检索本期周报，交付个人精读版、公众号 HTML 和剪纸封面。按本期论文选植物，正文配图采用论文原图截图。
