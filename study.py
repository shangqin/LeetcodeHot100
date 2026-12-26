"""Learning controls for the browser. The print book never includes this UI."""
from html import escape
import json
from pathlib import Path

from course import order, title

CSS = Path("study.css").read_text()
JS = Path("study.js").read_text()
STATES = '<option value="new">未开始</option><option value="practicing">练习中</option><option value="mastered">已掌握</option>'
STAR = '''<svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true">
<path d="M12 2.8 15 9l6.8 1-4.9 4.8 1.2 6.7-6.1-3.2-6.1 3.2 1.2-6.7L2.2 10 9 9Z"
 stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>'''

def controls(number, detail=False):
    label = escape(f"{number}. {title(number)}")
    extra = ' lesson-tools' if detail else ''
    return f'''<div class="study-tools{extra}" data-question="{number}">
    <button type="button" class="star" aria-label="收藏 {label}" aria-pressed="false">{STAR}</button>
    <select class="mastery" aria-label="{label} 的掌握程度">{STATES}</select></div>'''

FILTERS = f'''<select id="progress-filter" aria-label="进度"><option value="">全部进度</option>{STATES}</select>
<button id="only-stars" type="button" aria-pressed="false">{STAR}只看收藏</button>'''

SUMMARY = '''<section class="overview" aria-label="学习进度">
<div class="overview-heading"><strong>我的进度</strong><button id="backup-open">备份与恢复</button></div>
<div class="overview-data">
<div class="ring"><span><b id="percent">0%</b>掌握进度</span></div>
<div class="totals">
<div><i class="new"></i>未开始<b id="count-new">100</b></div>
<div><i class="practicing"></i>练习中<b id="count-practicing">0</b></div>
<div><i class="mastered"></i>已掌握<b id="count-mastered">0</b></div>
</div></div></section>'''

DIALOG = '''<dialog id="backup" aria-labelledby="backup-title">
<form method="dialog"><button aria-label="关闭" class="close">×</button></form>
<h2 id="backup-title">备份与恢复</h2>
<p>进度、收藏和阅读位置只保存在当前浏览器。清理网站数据或换设备前，请先导出 JSON 文件。</p>
<div class="backup-actions">
<button class="primary" id="backup-export">导出备份</button>
<button id="backup-import">导入备份</button>
<input type="file" accept=".json,application/json" hidden id="backup-file">
</div>
<p id="backup-message" role="status"></p>
<div id="backup-prompt" hidden>
<p id="preview"></p>
<p>恢复将替换本站的全部学习记录。请先确认已保留需要的备份。</p>
<div class="backup-actions"><button id="cancel-import">取消</button>
<button class="primary" id="confirm-import">确认替换</button></div></div>
</dialog>'''

def enhance(html, subtitle_map=None):
    config = json.dumps({"ids": order, "labels": subtitle_map}, ensure_ascii=False)
    config = config.replace("<", r"\u003c")
    script = f'<script id="study-config" type="application/json">{config}</script><script>{JS}</script>'
    warning = '<div class="save-warning" role="status" hidden></div>'
    return (html.replace('</head>', f'<style>{CSS}</style></head>', 1)
            .replace('</header>', '</header>'+warning, 1)
            .replace('</body>', script+'</body>', 1))

def detail(html, number):
    return enhance(html.replace('<div class="meta">', controls(number, True)+'<div class="meta">', 1))
