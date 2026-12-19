#!/usr/bin/env python3
"""Build the single-file HTML e-book from book.md."""
from pathlib import Path
import markdown, re, html

ROOT = Path(__file__).resolve().parent
# book.md is the editable source, not an intermediate file.
md_text = (ROOT / 'book.md').read_text(encoding='utf-8')

# Existing reader bookmarks must keep working after a heading is edited.
anchors = {
    "前言": "_1",
    "第一章": "_2",
    "1.1": "11-75-ai",
    "1.2": "12-173073",
    "1.3": "13",
    "1.4": "14",
    "第二章": "_3",
    "2.1": "21",
    "2.2": "22",
    "2.3": "23",
    "2.4": "24",
    "2.5": "25",
    "第三章": "_4",
    "3.1": "31-google",
    "3.2": "32-chromium",
    "3.3": "33",
    "3.4": "34-go-ai",
    "3.5": "35",
    "3.6": "36-dora-2025-trust-but-verify",
    "3.7": "37",
    "第四章": "_5",
    "4.1": "41",
    "4.2": "42-ai-pr",
    "4.3": "43",
    "4.4": "44",
    "4.5": "45",
    "4.6": "46",
    "4.7": "47",
    "4.8": "48-anthropic-claude-code",
    "第五章": "google-cloud-pr",
    "5.0": "50",
    "5.1": "51-ai",
    "5.2": "52-agent-diff",
    "5.3": "53-testingmd",
    "5.4": "54-repo-walkthrough",
    "5.5": "55-qa",
    "5.6": "56",
    "5.7": "57-pass",
    "5.8": "58",
    "第六章": "_6",
    "6.1": "61-spring-boot-vue",
    "6.2": "62",
    "6.3": "63-debug",
    "6.4": "64-ai-pr",
    "6.5": "65-docker-compose-k8s-yaml-nginx",
    "6.6": "66-rust-gpui-agentscope",
    "6.7": "67",
    "第七章": "_7",
    "7.1": "71",
    "7.2": "72",
    "7.3": "73-ship-learn",
    "7.4": "74",
    "第八章": "_8",
    "8.1": "81",
    "8.2": "82",
    "8.3": "83-ai",
    "8.4": "84",
    "8.5": "85",
    "附录 A": "a",
    "附录 B": "b",
    "附录 C": "c"
}
def anchor(match):
    heading = match.group(2)
    key = heading[:4] if heading.startswith('附录') else heading.split(' ')[0]
    return match.group(0) + (' {#' + anchors[key] + '}' if key in anchors else '')

render_text = re.sub(r'^(#{2,3}) (.+)$', anchor, md_text, flags=re.M)

md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists", "attr_list"],
                       extension_configs={"toc": {"permalink": False, "toc_depth": "2-3"}})
body = md.convert(render_text)
toc_html = md.toc

# Extract the first heading for the cover.
m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
title = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else "电子书"
body = body.replace(m.group(0), "", 1) if m else body

CSS = r"""
:root{
  --bg:#f5f7fb; --paper:#ffffff; --ink:#1f2329; --sub:#5b6470; --line:#e4e8ef;
  --accent:#2f6fed; --accent-soft:#eaf1ff; --code-bg:#f6f8fa; --quote:#6b7684;
  --mono:"JetBrains Mono","SFMono-Regular",Consolas,"Liberation Mono",Menlo,monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif;
  font-size:16px;line-height:1.85;-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
#sidebar{position:fixed;inset:0 auto 0 0;width:290px;background:var(--paper);border-right:1px solid var(--line);
  padding:22px 18px 40px;overflow-y:auto;z-index:20}
#sidebar .brand{font-weight:700;font-size:15px;letter-spacing:.02em;color:var(--ink);margin:0 0 2px}
#sidebar .brand small{display:block;font-weight:400;color:var(--sub);font-size:12px;margin-top:4px}
#sidebar .toc{margin-top:16px}
#sidebar .toc ul{list-style:none;margin:0;padding-left:0}
#sidebar .toc ul ul{padding-left:14px;margin-top:2px}
#sidebar .toc li{margin:0}
#sidebar .toc a{display:block;padding:4px 8px;border-radius:6px;color:var(--sub);font-size:13.5px;line-height:1.55}
#sidebar .toc a:hover{background:var(--accent-soft);color:var(--accent);text-decoration:none}
#sidebar .toc a.active{background:var(--accent-soft);color:var(--accent);font-weight:600}
#sidebar .toc > ul > li > a{font-weight:600;color:var(--ink)}
#progress{position:fixed;top:0;left:290px;right:0;height:3px;background:transparent;z-index:30}
#progress > i{display:block;height:3px;width:0;background:var(--accent)}
#menu-btn{display:none;position:fixed;top:12px;left:12px;z-index:40;background:var(--paper);border:1px solid var(--line);
  border-radius:8px;padding:8px 10px;font-size:16px;cursor:pointer}
main{margin-left:290px;padding:42px 28px 90px}
article{max-width:860px;margin:0 auto;background:var(--paper);border:1px solid var(--line);border-radius:14px;
  padding:46px 54px 60px;box-shadow:0 1px 2px rgba(15,23,42,.03),0 8px 30px rgba(15,23,42,.05)}
.cover{max-width:860px;margin:0 auto 28px;background:linear-gradient(135deg,#eef4ff 0%,#ffffff 60%);border:1px solid var(--line);
  border-radius:14px;padding:38px 54px}
.cover h1{margin:0;font-size:32px;line-height:1.35;letter-spacing:-.01em}
.cover p{margin:10px 0 0;color:var(--sub);font-size:16px;text-wrap:balance}
.cover .meta{margin-top:18px;color:#465367;font-size:14px}
#sidebar a,article h2,article h3{text-wrap:pretty}
article h1{font-size:28px}
article h2{font-size:24px;margin:46px 0 14px;padding-top:8px;border-top:1px solid var(--line);letter-spacing:-.01em}
article h2:first-of-type{border-top:0;margin-top:0}
article h3{font-size:19px;margin:32px 0 10px}
article h4{font-size:16px;margin:24px 0 8px}
article p{margin:12px 0;overflow-wrap:anywhere}
article ul,article ol{padding-left:22px;margin:10px 0}
article li{margin:5px 0;overflow-wrap:anywhere}
article blockquote{margin:16px 0;padding:8px 16px;border-left:3px solid var(--accent);background:#f7faff;color:#3b4656;border-radius:0 8px 8px 0}
article blockquote p{margin:6px 0}
article table{border-collapse:collapse;width:100%;margin:16px 0;font-size:14px;line-height:1.65;display:block;overflow-x:auto}
article th,article td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
article th{background:#f3f6fb;font-weight:600}
article tr:nth-child(even) td{background:#fafbfe}
article code{font-family:var(--mono);font-size:13px;background:var(--code-bg);padding:2px 5px;border-radius:4px}
article pre{position:relative;background:#f6f8fa;border:1px solid var(--line);border-radius:10px;padding:14px 16px;overflow-x:auto;margin:14px 0}
article pre code{background:none;padding:0;font-size:14px;line-height:1.75;white-space:pre-wrap;overflow-wrap:anywhere;display:block}
article pre{padding-top:40px}
article h2,article h3{scroll-margin-top:54px}
article th,article td{overflow-wrap:anywhere;min-width:8em}
article td:last-child{min-width:12em}
article pre .copy{position:absolute;top:8px;right:8px;font-size:12px;border:1px solid var(--line);background:#fff;color:var(--sub);
  border-radius:6px;padding:3px 8px;cursor:pointer;opacity:1;transition:.15s}
article pre:hover .copy{opacity:1}
article pre .copy:hover{color:var(--accent);border-color:var(--accent)}
article hr{border:0;border-top:1px solid var(--line);margin:32px 0}
article strong{font-weight:650}
footer{max-width:860px;margin:22px auto 0;color:var(--sub);font-size:12.5px;text-align:center}
@media (max-width:980px){
  #sidebar{transform:translateX(-100%);padding-top:60px;transition:transform .2s ease;max-width:94vw}
  #sidebar.open{transform:none}
  #menu-btn{display:block}
  main{margin-left:0;padding:64px 14px 60px}
  article{padding:26px 20px 40px}
  article h2{font-size:22px}
  article table{font-size:15px}
  article pre{padding-inline:12px}
  .cover{padding:26px 20px}
  .cover h1{font-size:25px}
  #progress{left:0}
}
@media print{
  #sidebar,#menu-btn,#progress,.copy{display:none}
  article table{display:table;font-size:10pt}
  article th,article td,article td:last-child{min-width:0}
  article pre{padding-top:14px}
  main{margin:0;padding:0}
  article{box-shadow:none;border:0;padding:0}
  body{background:#fff}
}
"""

JS = r"""
(function(){
  // copy buttons
  document.querySelectorAll('article pre').forEach(function(pre){
    var b=document.createElement('button'); b.className='copy'; b.textContent='复制';
    b.addEventListener('click',function(){
      var t=pre.querySelector('code').textContent;
      function feedback(msg){b.textContent=msg;setTimeout(function(){b.textContent='复制'},1800)}
      function selectText(){var r=document.createRange();r.selectNodeContents(pre.querySelector('code'));var s=window.getSelection();s.removeAllRanges();s.addRange(r);feedback('已选中，请手动复制')}
      if(navigator.clipboard) navigator.clipboard.writeText(t).then(function(){feedback('已复制')},selectText);
      else selectText();
    });
    pre.appendChild(b);
  });
  // toc active + progress
  var links=Array.prototype.slice.call(document.querySelectorAll('#sidebar .toc a'));
  var heads=links.map(function(a){return document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)))}).filter(Boolean);
  var progress=document.querySelector('#progress > i');
  function onScroll(){
    var y=window.scrollY+120, cur=null;
    heads.forEach(function(h){ if(h.offsetTop<=y) cur=h; });
    links.forEach(function(a){a.classList.toggle('active', cur && decodeURIComponent(a.getAttribute('href').slice(1))===cur.id)});
    var max=document.documentElement.scrollHeight-window.innerHeight;
    progress.style.width=(max>0?Math.min(100,window.scrollY/max*100):0)+'%';
  }
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
  var btn=document.getElementById('menu-btn'), sb=document.getElementById('sidebar');
  btn.addEventListener('click',function(){sb.classList.toggle('open')});
  document.querySelectorAll('#sidebar a').forEach(function(a){a.addEventListener('click',function(){sb.classList.remove('open')})});
})();
"""

html_out = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="使用 AI 编程时，怎样读懂改动、核实测试、排查故障，并为自己提交的代码负责？">
<style>{CSS}</style>
</head>
<body>
<button id="menu-btn" aria-label="目录">☰</button>
<div id="progress"><i></i></div>
<aside id="sidebar">
  <div class="brand">AI 编程时代的代码理解力<small>目录</small></div>
  <nav class="toc">{toc_html}</nav>
</aside>
<main>
  <header class="cover">
    <h1>{html.escape(title)}</h1>
    <p>代码交给 AI 写，合并前你要能回答哪些问题？</p>
    <div class="meta">从 Chromium 和 Go 的贡献规则谈起，结合工程师的评审经验与编程实验，讨论日常开发里怎样读懂、验证和维护代码。</div>
  </header>
  <article>{body}</article>
  <footer>liulzz · GitHub Pages</footer>
</main>
<script>{JS}</script>
</body>
</html>
"""
(ROOT / "index.html").write_text(html_out, encoding="utf-8")
print("chars md:", len(md_text), "html:", len(html_out), "h1:", title)
