from pathlib import Path
from shutil import which
from playwright.sync_api import sync_playwright
from xml.etree import ElementTree
import tempfile
import os

with sync_playwright() as pw, tempfile.TemporaryDirectory() as d:
    b=pw.chromium.launch(executable_path=which('google-chrome'),args=[])
    p=b.new_page(viewport={'width':1100,'height':880})
    p.goto(Path('index.html').resolve().as_uri())
    def result():
        return p.inner_text('#out')
    assert '5.493' in result()
    p.fill('#stress','100')
    assert '12.968' in result(),result()
    if os.getenv('CAPTURE'):
        p.screenshot(path='screenshot.png')
    for q in ['0','-1','1.5','']:
        p.fill('#qty',q)
        assert p.is_disabled('#save') and p.is_disabled('#pdf') and p.is_disabled('#excel')
    p.fill('#qty','3')
    before=result()
    p.select_option('#units','Imperial')
    assert before==result()
    p.click('#save')
    p.reload()
    p.click('#historyList button')
    assert before==result()
    p.select_option('#units','Metric')
    assert [p.input_value(k) for k in ('#od','#wt','#len','#stress')]==['60.3','3.91','6','100']
    p.click('summary')
    p.click('#sch button:text-is("6.02")')
    assert p.input_value('#od')=='114.3'
    p.select_option('#mat','Copper')
    assert p.input_value('#rho')=='8.96'
    with p.expect_download() as event:
        p.click('#excel')
    ElementTree.parse(event.value.path())
    assert b'%PDF' in p.pdf()
    p.set_viewport_size({'width':375,'height':710})
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    b.close()
    print('PASS browser calculations, inputs, restore, units, schedules, export and layout')
