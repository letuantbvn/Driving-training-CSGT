# -*- coding: utf-8 -*-
"""Install glossary from approved working reference document, without modifying report text."""
from pathlib import Path
import os,sys,json,re,shutil,datetime
sys.path.insert(0,str(Path(os.environ['TEMP'])/'csgt_docx_deps'))
from docx import Document
P=Path(__file__).resolve().parent
K=P.parent.parent/'Khung chương trình'
doc=Document(K/'Final'/'06-Tra-cuu-ky-hieu-va-nguon.docx')
tables=[[ [c.text for c in row.cells] for row in t.rows[1:]] for t in doc.tables]
assert len(tables)==8
entries=[]
def add(code,group,title,detail='',where='',aliases=None,source=''):
 entries.append(dict(code=code,group=group,title=title,detail=detail,where=where,aliases=aliases or [],source=source))
for code,title,detail in tables[0]:
 add(code,'de',title,detail,'Final/03-De-trac-nghiem-hoc-vien.doc; Final/04-Ngan-hang-dap-an-can-bo.doc')
q=json.loads((K/'ngan-hang-cau-hoi.json').read_text(encoding='utf-8-sig'))
assert len(q)==46
for item in q:
 code=item['id'];family=code[0];desc={'A':'Đề A – đầu vào buổi 1','B':'Đề B – cuối buổi 1','C':'Đề C – cuối buổi 2','R':'Đề R – kiểm tra bổ sung'}[family]
 add(code,'de',f'Câu {int(code[1:]):02d} • {desc}',('Câu an toàn trọng yếu. ' if code in ('C06','C07','C08') else '')+'Tra câu hỏi trong tài liệu 03; căn cứ trong tài liệu 04.', 'Final/03-De-trac-nghiem-hoc-vien.doc; Final/04-Ngan-hang-dap-an-can-bo.doc',source=item['src'])
for code,title in tables[1]:
 add(code,'nguon',title,where='Tính từ thư mục dự án CSGT (trên máy nội bộ).')
for code,title in tables[2]:
 add(code,'luat' if code.startswith('L') else 'nguon',title,'Tra đường dẫn văn bản/bài báo trong K trang 13 và Giáo án 01 mục 5. Kiểm lại trước sử dụng.', 'Khung chương trình/Final/01-Giao-an-can-bo.doc')
for code,title in tables[3]:
 add(code,'cd',title,'Mục I của T1.' if code.startswith('I.') else 'Mục II của T1. Không phải mã chương cẩm nang.', 'Tai lieu gui Tuan.docx')
for code,stt,title,tm in tables[4]:
 aliases=['STT'+n for n in re.findall(r'\d+',stt)]+['STT '+n for n in re.findall(r'\d+',stt)]
 add(code,'video',title,f'T4: STT {stt}. Buổi / phút: {tm}. Clip ứng viên, chưa phải tệp MP4 riêng đã duyệt. Nếu chưa duyệt, dùng thẻ giả định.', 'Final/02-Kich-ban-video-toa-dam.doc, mục 1–2',aliases)
for code,title in tables[5]:
 add(code,'video',title,'Video mô phỏng không tiếng, dừng ở 00:06. Không phải phim tai nạn thật.', 'Khung chương trình/Final/Video-minh-hoa/'+title.split(' — ')[0])
for code,title in [('ATGT','An toàn giao thông'),('TNGT','Tai nạn giao thông'),('CSGT','Cảnh sát giao thông'),('GPLX','Giấy phép lái xe'),('STT','Số thứ tự hồ sơ trong Excel T4; không phải số dòng Excel'),('tr.','Trang tài liệu'),('TT','Thông tư'),('NĐ','Nghị định'),('VBHN','Văn bản hợp nhất'),('MC','Người điều phối'),('QR','Mã phản hồi nhanh'),('ABS','Hệ thống chống bó cứng phanh'),('EBS','Hệ thống phanh điện tử'),('ESC','Hệ thống cân bằng điện tử'),('AEB','Phanh khẩn cấp tự động')]:
 add(code,'viettat',title)
for code,title in tables[6]:
 add(code,'vidu',title,'Ví dụ đọc cụm nguồn trong ngân hàng đáp án.')
# Additional exact reference from question C13.
add('STT158','nguon','Hồ sơ số thứ tự 158 trong Excel T4','Tra theo cột STT; không tự suy ra nguyên nhân ngoài hồ sơ. Căn cứ C13: T4 STT158; K tr.9.','PHIM TAI NẠN P3/Thông tin, clip vụ TNGT và tài liệu hướng dẫn lái xe.xlsx')
assert len({e['code'] for e in entries})==len(entries)
# No answer keys, answer explanations, raw case URLs or private records included.
assert all(set(e)=={'code','group','title','detail','where','aliases','source'} for e in entries)
(P/'glossary-data.js').write_text('/* Generated from reference 06 and question source fields only. */\nwindow.CSGTGlossary = '+json.dumps(entries,ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
def install():
 target=P/'index.html';s=target.read_text(encoding='utf-8-sig')
 assert 'ui-v2.css' in s
 if 'glossary-ui.js' in s:
  print('Already installed; data refreshed');return
 backup=Path(os.environ['TEMP'])/('CSGT-index-before-glossary-'+datetime.datetime.now().strftime('%Y%m%d-%H%M%S')+'.html')
 shutil.copy2(target,backup)
 report=re.search(r'<main class="report" id="report">.*?</main>',s,re.S).group()
 def sub(a,b):
  nonlocal s
  assert s.count(a)==1,a
  s=s.replace(a,b)
 sub('<link rel="stylesheet" href="ui-v2.css">','<link rel="stylesheet" href="ui-v2.css"><link rel="stylesheet" href="glossary-ui.css">')
 sub('<button id="modeBtn"','<button class="ui-btn glossary-open glossary-top" type="button" aria-haspopup="dialog" title="Tra cứu ký hiệu (Ctrl+Shift+K)"><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h6a2 2 0 0 1 2 2v14a3 3 0 0 0-3-3H4zM20 5h-6a2 2 0 0 0-2 2v14a3 3 0 0 1 3-3h5z"/><path d="M7 9h2m6 0h2m-10 4h2m6 0h2"/></svg><span>Tra mã</span></button><button id="modeBtn"')
 sub('<div class="nav-note">','<button type="button" class="nav-item glossary-open glossary-nav" aria-haspopup="dialog"><span class="nav-num">ABC</span><span>Tra cứu ký hiệu</span></button><div class="nav-note">')
 sub('<script src="ui-v2.js"></script>','<script src="ui-v2.js"></script><script src="glossary-data.js"></script><script src="glossary-ui.js"></script>')
 assert re.search(r'<main class="report" id="report">.*?</main>',s,re.S).group()==report
 tmp=target.with_suffix('.glossary.tmp');tmp.write_text(s,encoding='utf-8');tmp.replace(target)
 print('Backup:',backup)
install()
print('PASS:',len(entries),'entries; 46 question source mappings; report unchanged',flush=True)
