"""Render both reader editions from GitHub Markdown with native MathML."""
from pathlib import Path
import subprocess,re
from playwright.sync_api import sync_playwright
css="""<meta charset=utf-8><style>@page{size:A4;margin:19mm 19mm 21mm}body{font:15px/1.58 'Liberation Sans','Noto Sans CJK SC';color:#193144;margin:0}article{break-before:page}article:first-of-type{break-before:auto}h1,h2,h3{break-after:avoid}h1{font:700 28px/1.23 'Liberation Serif','Noto Serif CJK SC';border-top:4px solid #216c76;padding-top:17px}h2{color:#0f6e68;font-size:19px;line-height:1.35;margin:19px 0 7px}p,li{orphans:3;widows:3;margin:9px 0}a{color:#175e87;text-decoration:none}table{width:100%;border-collapse:collapse;font-size:13px;break-inside:avoid}th{background:#1b4758;color:white}td,th{border-bottom:1px solid #d7e8ed;padding:5px 7px}tr:nth-child(even){background:#edf6f6}math[display=block]{background:#edf6f6;padding:9px 0;break-inside:avoid;font-size:1.12em}math{font-size:1.05em}strong{color:#154564}</style>"""
import base64
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium')
    page=browser.new_page()
    source=css+'<style>figure{margin:0 auto;text-align:center}img{width:74%}figcaption{display:none}body{font-size:14.4px;line-height:1.52}</style>'
    for name in ['zh','zh2','zh3']:
        part=subprocess.check_output(['pandoc','-f','markdown','-t','html5','--mathml',name+'.md']).decode()
        for pic in ['nodes.svg','jets.svg']:
            part=part.replace(pic,'data:image/svg+xml;base64,'+base64.b64encode(Path(pic).read_bytes()).decode())
        source+='<article>'+part+'</article>'
    page.set_content(source)
    page.evaluate('document.fonts.ready')
    page.pdf(path='Chinese.pdf',prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<div></div>',footer_template='<div style="font:10px sans-serif;color:#325672;width:100%;padding:0 19mm">FIVE-POINT SCATTERING　 /　 2026.12.13　　 <span class="pageNumber"></span> / <span class="totalPages"></span></div>')
