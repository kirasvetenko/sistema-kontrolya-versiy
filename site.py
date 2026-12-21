"""Generate a static, revision-specific preview without executing PR code."""
from pathlib import Path
from html import escape
import sys
import subprocess as sp

rev, target = sys.argv[1:]
def source(path):
    return escape(sp.check_output(["git", "show", rev + ":" + path]).decode())

folder = Path("public", target)
folder.mkdir(parents=True, exist_ok=True)
code = source("textstat.py")
title = source("title.txt").strip()
(folder / "index.html").write_text(f"""<!doctype html>
<html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{title}</title><style>
body{{margin:6vh auto;padding:0 6vw;max-width:840px;background:#faf6ec;color:#162d37;font:18px/1.5 system-ui}}
h1{{font: bold clamp(32px,6vw,68px)/1.1 Georgia}}small,a{{color:#006757}}
textarea,pre{{width:100%;padding:20px;box-sizing:border-box;font:16px/1.6 monospace;border:1px solid #718a81;overflow:auto}}
output{{display:block;background:#123d3d;color:white;padding:16px;margin-bottom:32px}}
</style><small>СВИТЕНКО КИРА · {escape(target)} · {rev[:8]}</small>
<h1>{title}</h1><p>Введите текст для подсчёта строк и слов. Данные остаются в браузере.</p>
<textarea rows="5" aria-label="Текст">Кира Свитенко
Git</textarea><output aria-live="polite"></output>
<a href="textstat.py" download>Скачать утилиту Python</a>
<pre>python textstat.py example.txt</pre><details><summary>Исходный код версии</summary><pre>{code}</pre></details>
<script>
const box=document.querySelector('textarea');
(box.oninput=()=>{{let s=box.value;document.querySelector('output').textContent=
'Строк: '+(s?s.replace(/\\n$/,'').split('\\n').length:0)+'  ·  Слов: '+(s.match(/\\S+/g)||[]).length;}})();
</script></html>""", encoding="utf-8")
(folder / "textstat.py").write_bytes(sp.check_output(["git","show",rev+":textstat.py"]))
