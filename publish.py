"""Render both reader editions from GitHub Markdown with native MathML."""
from pathlib import Path
import subprocess,re
from playwright.sync_api import sync_playwright
base='https://github.com/ouyen/entropy-geometry/blob/main/'
css="""<meta charset=utf-8><style>@page{size:A4;margin:19mm 19mm 21mm}body{font:15px/1.58 'Liberation Sans','Noto Sans CJK SC';color:#193144;margin:0}article{break-before:page}article:first-of-type{break-before:auto}h1,h2,h3{break-after:avoid}h1{font:700 28px/1.23 'Liberation Serif','Noto Serif CJK SC';border-top:4px solid #216c76;padding-top:17px}h2{color:#0f6e68;font-size:19px;line-height:1.35;margin:19px 0 7px}p,li{orphans:3;widows:3;margin:9px 0}a{color:#175e87;text-decoration:none}table{width:100%;border-collapse:collapse;font-size:13px;break-inside:avoid}th{background:#1b4758;color:white}td,th{border-bottom:1px solid #d7e8ed;padding:5px 7px}tr:nth-child(even){background:#edf6f6}math[display=block]{background:#edf6f6;padding:9px 0;break-inside:avoid;font-size:1.12em}math{font-size:1.05em}strong{color:#154564}</style>"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium')
    for suffix,name in [('', 'English'),('.zh-CN','Chinese')]:
        page=b.new_page()
        source=css+'<title>Entropy geometry | '+name+'</title>'
        for chapter in ['PAPER','FRONTIERS','PHYSICS','REVIEW']:
            md=Path(chapter+('' if chapter=='REVIEW' else suffix)+'.md').read_text()
            md=re.sub(r'\]\((?!https?://)',']('+base,md)
            doc=subprocess.check_output(['pandoc','-f','markdown','-t','html5','--mathml'],input=md.encode()).decode()
            source+='<article>'+doc+'</article>'
        source+='<style>'+('article:nth-of-type(3){font-size:14px;line-height:1.47}' if suffix else 'article:nth-of-type(2){font-size:13.8px;line-height:1.46}')+'</style>'
        page.set_content(source)
        page.evaluate('document.fonts.ready')
        page.pdf(path=name+'.pdf',prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<div></div>',footer_template='<div style="font:10px sans-serif;color:#326772;width:100%;padding:0 19mm">ENTROPY GEOMETRY　 /　 WORKING PAPER　 0.1　　　　<span class="pageNumber"></span> / <span class="totalPages"></span></div>')
