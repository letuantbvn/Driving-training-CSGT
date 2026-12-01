# -*- coding: utf-8 -*-
from pathlib import Path
from html import escape, unescape
import re, math
from PIL import Image, ImageDraw, ImageFont
W=Path(__file__).resolve().parent
D=W.parent/'Tai-lieu';D.mkdir(exist_ok=True)
A=W/'assets';A.mkdir(exist_ok=True)
src=(W/'bao-cao-nguon.txt').read_text(encoding='utf-8-sig').splitlines()
assert len(src)==1284,len(src)
def clean(t):return unescape(t).replace('**','').replace(chr(96),'').replace('\\.','.').strip()
def compact(a,b):return [clean(x) for x in src[a-1:b] if x.strip()]
def table(rows):return '\n'.join(['| '+' | '.join(rows[0])+' |','| '+' | '.join(['---']*len(rows[0]))+' |']+['| '+' | '.join(map(str,r))+' |' for r in rows[1:]])
def pair(a,b):
 q=compact(a,b);assert len(q)%2==0,(a,b,len(q));return [q[i:i+2] for i in range(0,len(q),2)]
R={}
def rep(a,b,t):R[a]=(b,t)
rep(19,52,'## Quy mô kho tài liệu hiện có\n\n'+table([['Chỉ tiêu','Số lượng'],['Tổng số tệp','12'],['PDF thống kê','4'],['Word định hướng','1'],['Excel tình huống','1'],['Video MP4','6'],['Hồ sơ Excel','162']])+'\n\n[[inventory]]')
rep(134,169,'### So sánh tỷ lệ nguyên nhân tai nạn hạng C\n\n[[c_chart]]')
fc=pair(192,235)
rep(188,235,'### Những nguyên nhân tai nạn nổi bật – hạng FC\n\nTổng số 877 vụ theo tài liệu TL03.\n\n'+table([['Nguyên nhân','Số vụ và tỷ lệ']]+fc)+'\n\n[[fc_chart]]')
rep(263,274,'81 bản ghi cho ô tô và 81 bản ghi cho xe máy, mỗi nhóm chiếm 50% kho hồ sơ.\n\n[[case_chart]]')
q=compact(433,474);assert len(q)==21,len(q)
rep(433,474,table([['Bẫy nhận thức','Mức độ bao phủ','Căn cứ nhận định']]+[q[i:i+3] for i in range(0,len(q),3)]))
rep(481,481,'[[bias]]\n\n'+src[480])
for a,b,label in [(495,500,'CDC'),(610,615,'FHWA-HRT-14-020'),(679,684,'California DMV'),(757,762,'xaydungchinhsach.chinhphu.vn'),(779,784,'xaydungchinhsach.chinhphu.vn'),(798,803,'thuvienphapluat.vn')]:
 rep(a,b,'*Nguồn được nhắc trong bản phân tích: '+label+'; chưa xác minh lại.*')
rep(501,518,'### Quãng đường xe di chuyển trong 3 giây mất khả năng quan sát\n\n'+table([['Tốc độ','Quãng đường']]+pair(503,518))+'\n\n[[sleep]]')
rep(539,539,'[[stop]]\n\n'+src[538])
rep(554,596,'### Minh họa các thành phần quãng đường dừng xe\n\n'+table([['Tham số giả định','Giá trị'],['Tốc độ','60 km/h'],['Thời gian nhận biết và phản ứng','1,5 giây'],['Độ trễ hình thành lực phanh','0,4 giây'],['Gia tốc giảm tốc hiệu dụng','4,0 m/s²'],['Nhận biết, phản ứng','25,0 m'],['Độ trễ hệ thống','6,7 m'],['Quãng đường giảm tốc','34,7 m'],['Tổng quãng đường dừng xe','66,4 m']])+'\n\nMô hình: v = tốc độ/3,6; d = v × thời gian phản ứng + v × độ trễ + v²/(2 × gia tốc giảm tốc).\n\n[[brake]]\n\nĐây là mô hình vật lý giả định, đường bằng và giảm tốc không đổi. Không phải dữ liệu thử nghiệm của một mẫu xe, tiêu chuẩn khoảng cách an toàn hay hướng dẫn cự ly vận hành thực tế.')
for line,key in [(640,'blind'),(648,'turn'),(687,'heat'),(1088,'layers')]:rep(line,line,'[['+key+']]\n\n'+src[line-1])
rep(703,705,'Gia tốc ngang a_y = v²/R, trong đó v là vận tốc và R là bán kính đường cong.')
rep(707,740,'### Mức tăng gia tốc ngang khi vào cùng một đường cong\n\n'+table([['Tốc độ','So với 40 km/h']]+pair(711,740))+'\n\n[[curve]]')
rep(836,845,'[[method]]')
rep(889,904,table([['Cách tiếp cận hiện có','Cách tiếp cận cần nghiên cứu'],['Xem hết tình huống','Dừng trước khi biết hậu quả'],['Biết hậu quả, xác định người vi phạm, nghe giải thích, tiếp nhận lời cảnh báo.','Tự phát hiện dấu hiệu nguy hiểm, dự báo diễn biến và lựa chọn phương án phòng ngừa.'],['Đo được kiến thức sau khi đã biết kết quả.','Đánh giá năng lực ra quyết định khi chưa biết kết quả.']])+'\n\n[[compare]]')
rep(1060,1075,'[[pipeline]]')
q=compact(1100,1171);rows=[]
for x in q:
 if re.match(r'^\d+\\?\.',x):rows.append([x,''])
 elif rows and x!='Gửi thông tin bổ sung':rows[-1][1]+= ('; ' if rows[-1][1] else '')+x
rows[-1][1]='Yêu cầu của lãnh đạo Cục, Phòng 5 hoặc đơn vị phối hợp.'
rep(1098,1171,'### Thông tin đầu vào cho giai đoạn tiếp theo\n\n'+table([['Nhóm câu hỏi','Phương án cần xác định']]+rows))
scores=pair(1178,1217)
rep(1176,1217,'### Đánh giá chuyên môn sơ bộ\n\n'+table([['Tiêu chí','Điểm / 5']]+scores)+'\n\n[[scores]]')
rep(1233,1281,'[[roadmap]]')
out=[];i=1
while i<=len(src):
 if i in R:
  end,t=R[i];out.extend(t.splitlines());i=end+1
 else:out.append(src[i-1]);i+=1
s=unescape('\n'.join(out)).replace('\\.','.').replace('**Thời điểm đối chiếu pháp luật:** 30/11/2026.','**Thời điểm đối chiếu pháp luật trong bản phân tích gốc:** 30/11/2026.\n\n**Phạm vi biên tập:** Chỉ sử dụng bản phân tích được cung cấp; không kiểm chứng lại nguồn ngoài, không bổ sung hồ sơ mới. Nội dung pháp lý được kế thừa từ bản phân tích và cần được đơn vị xác minh trước khi sử dụng chính thức.')
s=re.sub(r'\n{3,}','\n\n',s)
(W/'bao-cao.md').write_text(s,encoding='utf-8')
NAVY='#302D80';BLUE='#403E9E';TEAL='#39368F';AMBER='#C99E25';RED='#C72836';GREY='#92a0ae';PALE='#F8F4E5'
fontdir=Path('C:/Windows/Fonts')
def font(n,b=False):return ImageFont.truetype(str(fontdir/('arialbd.ttf' if b else 'arial.ttf')),n)
def txt(d,xy,t,n=23,b=False,col=NAVY,w=1100):
 f=font(n,b);lines=[];cur=''
 for x in t.split():
  q=(cur+' '+x).strip()
  if d.textlength(q,font=f)>w and cur:lines.append(cur);cur=x
  else:cur=q
 if cur:lines.append(cur)
 for i,line in enumerate(lines):d.text((xy[0],xy[1]+i*(n+5)),line,font=f,fill=col)
def canvas(title,h):
 im=Image.new('RGB',(1200,h),'white');d=ImageDraw.Draw(im);d.rectangle((0,0,1200,65),fill=NAVY);txt(d,(28,15),title,28,True,'white');return im,d
F={}
def save(k,im,cap):
 p=A/(k+'.png');im.save(p);F[k]=(p,cap)
def bars(k,title,labels,vals,m,unit='',second=None,cap=''):
 h=105+len(labels)*(69 if second else 57);im,d=canvas(title,h)
 for j,(lab,v) in enumerate(zip(labels,vals)):
  y=82+j*(69 if second else 57);txt(d,(25,y),lab,20,False,NAVY,395)
  x=440;d.rounded_rectangle((x,y+1,x+605,y+26),radius=5,fill=PALE);d.rounded_rectangle((x,y+1,x+max(2,605*v/m),y+26),radius=5,fill=BLUE)
  txt(d,(1060,y),f'{v:g}{unit}',19,True,w=135)
  if second is not None:
   d.rectangle((x,y+32,x+max(2,605*second[j]/m),y+49),fill=GREY);txt(d,(1060,y+30),f'{second[j]:g}{unit}',17,w=135)
 if second is not None:txt(d,(440,h-25),'Xanh: tính lại theo số vụ | Xám: tỷ lệ trong tài liệu',17)
 save(k,im,cap)
bars('inventory','Cơ cấu 12 tệp tài liệu',['PDF thống kê','Word định hướng','Excel tình huống','Video MP4'],[4,1,1,6],6,cap='Nguồn: bản phân tích, nhận định tổng quan.')
bars('c_chart','Hạng C | Kiểm tra tỷ lệ theo số vụ',['Không chú ý quan sát','Sai phần đường, làn đường','Chuyển hướng sai','Vượt xe sai','Không giữ khoảng cách'],[32.07,15.56,13.82,8,6.76],36,'%',second=[17.45,7.75,6.55,2.77,2.48],cap='TL02 và TL05 trang 3; mẫu số 4.761, chưa thay thế dữ liệu gốc.')
bars('fc_chart','Hạng FC | Cơ cấu nguyên nhân',[r[0] for r in fc],[float(re.search(r'([\d.]+)%',r[1]).group(1)) for r in fc],36,'%',cap='TL03; tổng 877 vụ, không phải xác suất rủi ro mỗi chuyến.')
bars('case_chart','162 bản ghi | Phân loại theo phương tiện',['Ô tô','Xe máy'],[81,81],81,cap='TL06. 162 bản ghi chưa phải 162 vụ độc lập.')
bars('sleep','Quãng đường trong 3 giây mất quan sát',['40 km/h','60 km/h','80 km/h','90 km/h'],[33.3,50,66.7,75],75,' m',cap='Giả định tốc độ không đổi; chưa tính phản ứng và phanh sau đó.')
bars('curve','Gia tốc ngang | Cùng bán kính cong',['40 km/h','50 km/h','60 km/h','70 km/h','80 km/h'],[1,1.56,2.25,3.06,4],4,'x',cap='Minh họa tương đối, không phải ngưỡng gây lật.')
bars('scores','Đánh giá định tính | Mức độ sẵn sàng',[r[0] for r in scores],[float(r[1].split('/')[0]) for r in scores],5,cap='Điểm đánh giá định tính, không phải kết quả kiểm định chính thức.')
SEQ={
'bias':('Bình thường hóa sai lệch',['Thực hiện hành vi không an toàn','Không xảy ra tai nạn','Hình thành niềm tin sai lệch: “Tôi vẫn chạy như thế bao năm”','Tiếp tục nâng mức chấp nhận rủi ro']),
'stop':('Các thành phần quãng đường dừng',['Nhận biết và phản ứng','Độ trễ hình thành lực phanh','Giảm tốc và dừng hẳn']),
'heat':('Chuỗi phát triển nguy cơ quá nhiệt phanh',['Đầu dốc: lựa chọn tốc độ và cấp số','Tích nhiệt khi sử dụng phanh không phù hợp','Suy giảm hiệu lực và mất dự phòng phanh']),
'method':('Phương pháp tuyên truyền hiện có',['Giới thiệu nhóm hành vi vi phạm','Trình chiếu tai nạn','Mô tả sự việc và nguyên nhân','Hậu quả và trách nhiệm pháp lý','Cảnh báo, răn đe']),
'compare':('Hướng tiếp cận cần nghiên cứu',['Dừng trước khi biết hậu quả','Tự phát hiện nguy cơ','Dự báo diễn biến','Lựa chọn phương án phòng ngừa']),
'pipeline':('Tái cấu trúc ngân hàng tình huống',['162 hồ sơ Excel + 6 video tổng hợp','Xác minh, loại trùng, liên kết hồ sơ với clip','Phân loại theo cơ chế rủi ro và đặc tính xe','Xác định dấu hiệu nguy hiểm và cơ hội phòng ngừa','Tình huống thảo luận • đánh giá • kỹ thuật • quản trị']),
'layers':('Các lớp phòng ngừa tai nạn',['Chính sách và quản trị doanh nghiệp','Điều độ và tổ chức vận tải','Phương tiện và hàng hóa','Quyết định của tài xế','Xử lý tình huống phát sinh']),
'roadmap':('Trình tự công việc',['Kiểm kê, rà soát, thẩm định — đã thực hiện ở mức báo cáo','Chuẩn hóa dữ liệu và phân tích cơ chế tai nạn — cần thực hiện','Xác định nhóm năng lực an toàn — chưa triển khai','Thiết kế khung chương trình — chưa triển khai','Xây dựng giáo án, học liệu và đánh giá — chưa triển khai','Thí điểm, đo lường, hoàn thiện — chưa triển khai'])}
for k,(title,items) in SEQ.items():
 im,d=canvas(title,100+len(items)*80)
 for j,t in enumerate(items):
  y=79+j*80;col=RED if k in ('bias','heat') and j==len(items)-1 else (BLUE if j%2==0 else TEAL)
  d.rounded_rectangle((90,y,1110,y+58),radius=12,fill=col);txt(d,(115,y+14),str(j+1)+'. '+t,23,True,'white',980)
  if j<len(items)-1:d.line((600,y+58,600,y+80),fill=GREY,width=4);d.polygon([(590,y+71),(610,y+71),(600,y+80)],fill=GREY)
 save(k,im,'Sơ đồ nguyên lý từ bản phân tích, không phải giáo án hay quy trình vận hành.')
im,d=canvas('Quãng đường dừng xe | Ví dụ giả định 60 km/h',300);x=40
for val,col in [(25,AMBER),(6.7,'#cb8050'),(34.7,RED)]:
 wid=1120*val/66.4;d.rectangle((x,102,x+wid,170),fill=col);txt(d,(x+8,122),f'{val:g} m',24,True,'white',int(wid));x+=wid
txt(d,(40,193),'Phản ứng 25,0 m • Độ trễ 6,7 m • Giảm tốc 34,7 m',25,True)
txt(d,(40,238),'Tổng: 66,4 m | 60 km/h; 1,5 s; trễ 0,4 s; a = 4 m/s²',26,True)
save('brake',im,'Mô hình giả định, không phải tiêu chuẩn khoảng cách an toàn.')
im,d=canvas('Điểm mù | Góc nhìn từ trên xuống',600)
d.rectangle((150,90,1050,570),fill='#e3e8ec');d.rectangle((490,95,710,185),fill='#efd3ce');d.rectangle((255,200,475,460),fill='#f6e7c4');d.rectangle((725,200,995,500),fill='#efd3ce');d.polygon([(475,480),(725,480),(850,560),(350,560)],fill='#efd3ce')
d.rounded_rectangle((490,200,710,305),radius=15,fill=BLUE);d.rounded_rectangle((500,310,700,480),radius=8,fill=GREY);d.rectangle((520,215,680,248),fill='#b9dce8')
for y in [315,435]:
 d.rectangle((477,y,500,y+40),fill=NAVY);d.rectangle((700,y,723,y+40),fill=NAVY)
txt(d,(505,120),'Trước cabin',25,True);txt(d,(270,315),'Bên trái',25,True);txt(d,(765,315),'Bên phải',25,True);txt(d,(510,522),'Sau đuôi xe',25,True)
save('blind',im,'Vùng hạn chế quan sát chỉ là minh họa, phụ thuộc mẫu xe.')
im,d=canvas('Off-tracking | Hai quỹ đạo khác nhau khi rẽ',500)
d.line([(250,480),(250,200),(1050,200)],fill='#e5e9ed',width=200,joint='curve')
d.arc((250,110,650,510),180,270,fill=BLUE,width=12);d.line((250,310,250,480),fill=BLUE,width=12);d.line((450,110,1040,110),fill=BLUE,width=12)
d.arc((330,190,610,470),180,270,fill=RED,width=12);d.line((330,330,330,480),fill=RED,width=12);d.line((470,190,1040,190),fill=RED,width=12)
txt(d,(630,275),'Xanh: bánh trước',26,True,BLUE);txt(d,(630,325),'Đỏ: bánh sau',26,True,RED);txt(d,(630,375),'Vùng phía trong cua cần quản lý',22,True,NAVY,500)
save('turn',im,'Sơ đồ nguyên lý, không theo tỷ lệ hình học của xe cụ thể.')

def interactive(k):
 if k=='brake':
  return '''<section class="sim" id="brakeLab"><h3>Mô phỏng tương tác quãng đường dừng</h3><div class="controls"><label>Tốc độ <output id="sv">60</output> km/h<input id="speed" type="range" min="20" max="100" step="5" value="60"></label><label>Phản ứng <output id="rv">1.5</output> giây<input id="react" type="range" min=".5" max="3.5" step=".5" value="1.5"></label><label>Độ trễ <output id="lv">0.4</output> giây<input id="lag" type="range" min="0" max=".8" step=".1" value=".4"></label><label>Giảm tốc <output id="av">4</output> m/s²<input id="decel" type="range" min="2" max="7" step=".5" value="4"></label></div><div class="metric" id="distance">66,4 m</div><div class="stack"><i id="b1"></i><i id="b2"></i><i id="b3"></i></div><p id="parts"></p><div class="road"><div class="truck" id="truck">▰▰</div><span>Điểm nhận diện</span><span>Điểm dừng</span></div><button onclick="runBrake()">Chạy mô phỏng</button> <button onclick="resetBrake()">Đặt lại</button><p class="note">Giả định đường bằng, giảm tốc không đổi; không dùng làm tiêu chuẩn vận hành.</p></section>'''
 if k=='sleep':
  return '''<section class="sim"><h3>3 giây mất quan sát</h3><label>Tốc độ <select id="mspeed"><option>40</option><option selected>60</option><option>80</option><option>90</option></select> km/h</label><div id="mresult" class="metric">50,0 m</div><div class="road"><div class="truck" id="mtruck">▰▰</div><span>Bắt đầu</span><span>3 giây</span></div><button onclick="runMicro()">Bắt đầu 3 giây</button><p class="note">Chỉ minh họa chuyển động với vận tốc không đổi.</p></section>'''
 if k=='curve':
  return '''<section class="sim"><h3>Gia tốc ngang tương đối</h3><label>Tốc độ <output id="cv">60</output> km/h<input id="cspeed" type="range" min="40" max="80" step="10" value="60"></label><div id="cratio" class="metric">2,25 lần</div><div class="meter"><i id="cbar"></i></div><svg viewBox="0 0 440 155" class="diagram"><path d="M20 135 Q100 10 420 35" stroke="#b2c2ce" stroke-width="52" fill="none"/><path id="cpath" d="M20 135 Q100 10 420 35" stroke="#fff" stroke-width="2" stroke-dasharray="8 7" fill="none"/><g id="ctruck"><rect x="-17" y="-10" width="34" height="20" rx="4" fill="#403E9E"/><rect x="9" y="-8" width="12" height="16" rx="3" fill="#302D80"/></g></svg><button onclick="runCurve()">Chạy minh họa</button><p class="note">Cùng bán kính cong; không phải ngưỡng gây lật xe.</p></section>'''
 if k=='blind':
  return '''<section class="sim"><h3>Khám phá vùng hạn chế quan sát</h3><div class="zones"><button data-zone="front">Trước cabin</button><button data-zone="left">Bên trái</button><button data-zone="right">Bên phải</button><button data-zone="rear">Sau đuôi</button></div><svg viewBox="0 0 440 350" class="diagram"><rect x="75" y="10" width="290" height="330" rx="8" fill="#e5eaef"/><rect id="front" class="zone" x="169" y="18" width="102" height="62" fill="#C72836"/><rect id="left" class="zone" x="93" y="90" width="66" height="150" fill="#C99E25"/><rect id="right" class="zone" x="281" y="90" width="75" height="180" fill="#C72836"/><path id="rear" class="zone" d="M168 257H272L316 332H124Z" fill="#C72836"/><rect x="168" y="90" width="104" height="67" rx="10" fill="#403E9E"/><rect x="182" y="104" width="76" height="20" fill="#c9e4ed"/><rect x="178" y="162" width="84" height="94" rx="5" fill="#92a0ae"/><g id="bike"><rect x="-5" y="-13" width="10" height="26" rx="5" fill="#182f41"/><circle cx="0" cy="-14" r="4" fill="#182f41"/><circle cx="0" cy="14" r="4" fill="#182f41"/></g></svg><p id="zoneText">Chọn vùng để xem minh họa. Phạm vi thực tế tùy mẫu xe.</p></section>'''
 if k=='turn':
  return '''<section class="sim"><h3>Quỹ đạo bánh trước và bánh sau</h3><svg viewBox="0 0 440 255" class="diagram"><path d="M100 250 V145 Q100 60 190 60 H440" stroke="#d9e2e9" stroke-width="100" fill="none"/><path id="fp" d="M80 250 V145 Q80 45 190 45 H430" stroke="#403E9E" stroke-width="4" fill="none" stroke-dasharray="8 4"/><path id="rp" d="M125 250 V165 Q125 97 200 97 H430" stroke="#C72836" stroke-width="4" fill="none" stroke-dasharray="8 4"/><circle id="fw" r="10" fill="#403E9E"/><circle id="rw" r="10" fill="#C72836"/></svg><button onclick="runTurn()">Chạy quỹ đạo</button><p class="note">Xanh: bánh trước; đỏ: bánh sau. Sơ đồ nguyên lý, không mô phỏng hình học một mẫu xe cụ thể.</p></section>'''
 if k in SEQ:
  return '<section class="sim sequence"><h3>Diễn giải theo bước</h3><div class="steps">'+''.join('<div>'+escape(x)+'</div>' for x in SEQ[k][1])+'</div><button onclick="playSteps(this)">Chạy từng bước</button></section>'
 return ''
def inline(t):
 t=escape(unescape(t));t=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',t);t=re.sub(r'\*(.+?)\*',r'<em>\1</em>',t);t=re.sub(r'\x60(.+?)\x60',r'<code>\1</code>',t);return t
def tablehtml(rows):
 return '<table><thead><tr>'+''.join('<th>'+inline(c)+'</th>' for c in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+inline(c)+'</td>' for c in row)+'</tr>' for row in rows[1:])+'</tbody></table>'
def render(web=True):
 lines=s.splitlines();i=0;parts=[];nav=[];section=0
 while i<len(lines):
  line=lines[i].strip();i+=1
  if not line:continue
  if line.startswith('|'):
   rows=[[x.strip() for x in line.strip('|').split('|')]]
   while i<len(lines) and lines[i].strip().startswith('|'):
    row=[x.strip() for x in lines[i].strip().strip('|').split('|')];i+=1
    if all(re.fullmatch(r'[: -]+',c) for c in row):continue
    rows.append(row)
   parts.append(tablehtml(rows));continue
  m=re.match(r'^\[\[(\w+)\]\]$',line)
  if m:
   k=m.group(1);p,cap=F[k];uri='assets/'+p.name if web else p.resolve().as_uri()
   if web:parts.append('<figure><img src="'+uri+'" alt="'+escape(cap)+'"><figcaption>'+escape(cap)+'</figcaption></figure>'+interactive(k))
   else:parts.append('<p class="figure"><img src="'+uri+'" width="550" alt="'+escape(cap)+'"></p><p class="caption">'+escape(cap)+'</p>')
   continue
  m=re.match(r'^(#{1,3})\s+(.+)',line)
  if m:
   n=len(m[1]);h=clean(m[2]);section+=1;id='h'+str(section)
   if n==1 and section==1:parts.append('<h1 class="cover">'+inline(h)+'</h1>');continue
   if n==1 or (n==2 and h=='NHẬN ĐỊNH TỔNG QUAN'):nav.append((id,h))
   parts.append('<h'+str(n)+' id="'+id+'">'+inline(h)+'</h'+str(n)+'>');continue
  if line.startswith('- '):parts.append('<p class="bullet">• '+inline(line[2:])+'</p>');continue
  if line.startswith('> '):parts.append('<blockquote>'+inline(line[2:])+'</blockquote>');continue
  parts.append('<p>'+inline(line)+'</p>')
 return '\n'.join(parts),nav
CSS='''*{box-sizing:border-box}body{margin:0;background:#eef3f5;color:#253a49;font:16px/1.65 "Segoe UI",Arial,sans-serif}header{background:#302D80;color:white;padding:32px 40px}header small{letter-spacing:2px;color:#b9e0e3}header h1{font-size:30px;margin:8px 0;color:white;border:0}header p{margin:0;color:#d9e9ee}.shell{max-width:1530px;margin:auto;display:grid;grid-template-columns:275px minmax(0,1fr);gap:26px;padding:25px}aside{position:sticky;top:20px;align-self:start;background:white;border-radius:12px;padding:18px;box-shadow:0 4px 22px #302D8010}aside a{display:block;text-decoration:none;color:#302D80;border-left:3px solid transparent;padding:9px 10px;font-size:13px;font-weight:600}aside a:hover,aside a:focus{background:#e9f4f5;border-color:#39368F}aside input{width:100%;padding:10px;border:1px solid #b9ccd2;border-radius:6px}main{background:white;padding:35px 45px;border-radius:14px;min-width:0}h1{font-size:25px;color:#302D80;line-height:1.3;border-bottom:3px solid #39368F;padding-bottom:12px;scroll-margin-top:20px}h2{font-size:21px;color:#302D80;margin-top:32px}h3{font-size:18px;color:#39368F}p{margin:12px 0}.cover{font-size:28px}table{border-collapse:collapse;width:100%;font-size:14px;margin:18px 0;table-layout:auto}th{background:#302D80;color:white;text-align:left}td,th{border:1px solid #cbd8dd;padding:10px;vertical-align:top}tbody tr:nth-child(even){background:#f0f6f6}figure{margin:22px 0;padding:12px;border:1px solid #d6e2e6;border-radius:9px}figure img{display:block;width:100%;height:auto}figcaption,.note{font-size:13px;color:#536777}code{font-size:.9em;overflow-wrap:anywhere}blockquote{border-left:5px solid #39368F;padding:12px 20px;background:#FBF3D8;font-weight:600}button,select{font:inherit}button{background:#39368F;border:0;color:white;border-radius:7px;padding:9px 15px;cursor:pointer}button:hover{background:#302D80}button:focus-visible,a:focus-visible{outline:3px solid #C99E25}.sim{border:1px solid #b9d4d8;background:#f6fafb;border-radius:12px;padding:22px;margin:16px 0 28px}.sim h3{margin-top:0}.controls{display:grid;grid-template-columns:1fr 1fr;gap:12px 24px}label{display:block;font-weight:600}input[type=range]{display:block;width:100%;accent-color:#39368F}output{color:#39368F}.metric{font-size:36px;font-weight:700;color:#302D80;margin:10px 0}.stack,.meter{display:flex;background:#dbe5e9;height:23px;overflow:hidden;border-radius:6px}.stack i,.meter i{display:block;height:100%;transition:width .25s}.stack i:nth-child(1){background:#C99E25}.stack i:nth-child(2){background:#cb8050}.stack i:nth-child(3),.meter i{background:#C72836}.road{position:relative;height:86px;background:#647686;border-radius:8px;margin:18px 0;color:white;display:flex;align-items:end;justify-content:space-between;padding:8px 10px;font-size:12px;overflow:hidden}.road:before{content:"";position:absolute;top:40%;left:0;right:0;border-top:2px dashed white}.truck{position:absolute;left:5%;top:7px;font-size:34px;line-height:1;background:#403E9E;border:3px solid #c0e1e8;color:#dbe8ed;padding:6px 9px;border-radius:5px;transition:none}.diagram{display:block;width:min(100%,620px);margin:14px auto}.zone{opacity:.18;transition:opacity .3s}.zone.active{opacity:.82}.zones{display:flex;flex-wrap:wrap;gap:7px}.steps{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:15px}.steps div{flex:1;min-width:120px;padding:13px;border-radius:7px;background:#e3edef;color:#43576a;transition:background .35s,color .35s}.steps div.active{background:#39368F;color:white}.steps div:last-child.active{background:#C72836}footer{padding:20px;text-align:center;color:#536777}#searchResult{font-size:12px;color:#536777}.quick{display:flex;gap:8px;flex-wrap:wrap}.quick a{background:#eaf5f3;border-radius:6px;padding:7px 11px;color:#185852;text-decoration:none}@media(max-width:900px){.shell{display:block;padding:12px}aside{position:static;margin-bottom:12px}main{padding:22px}table{font-size:12px}td,th{padding:6px}.controls{grid-template-columns:1fr}header{padding:22px}}@media print{aside,header,footer,.sim{display:none}body,.shell,main{display:block;background:white;padding:0}h1{page-break-before:always}.cover{page-break-before:auto}figure,table tr{break-inside:avoid}table{font-size:11pt}main{width:100%}}@media(prefers-reduced-motion:reduce){*{transition:none!important}}'''
JS='''const $=id=>document.getElementById(id),fmt=n=>n.toLocaleString("vi-VN",{minimumFractionDigits:1,maximumFractionDigits:1});function calc(){let s=+$("speed").value,r=+$("react").value,l=+$("lag").value,a=+$("decel").value,v=s/3.6,d=[v*r,v*l,v*v/(2*a)],t=d.reduce((a,b)=>a+b,0);["sv","rv","lv","av"].forEach((x,i)=>$(x).textContent=[s,r,l,a][i]);$("distance").textContent=fmt(t)+" m";d.forEach((x,i)=>$("b"+(i+1)).style.width=x/t*100+"%");$("parts").textContent="Nhận biết/phản ứng "+fmt(d[0])+" m • Độ trễ "+fmt(d[1])+" m • Giảm tốc "+fmt(d[2])+" m";return {s,r,l,a,v,d,t}}["speed","react","lag","decel"].forEach(x=>$(x).addEventListener("input",calc));calc();function animate(el,from,to,ms){el.getAnimations().forEach(a=>a.cancel());el.animate([{left:from},{left:to}],{duration:ms,fill:"forwards",easing:"linear"})}function runBrake(){let c=calc(),e=$("truck");e.getAnimations().forEach(a=>a.cancel());let f=(x)=>5+75*x/c.t,T=c.r+c.l+c.v/c.a;let frames=[{left:"5%",offset:0},{left:f(c.d[0])+"%",offset:c.r/T}];if(c.l>0)frames.push({left:f(c.d[0]+c.d[1])+"%",offset:(c.r+c.l)/T});for(let i=1;i<=20;i++){let t=i/20*c.v/c.a,dist=c.d[0]+c.d[1]+c.v*t-.5*c.a*t*t;frames.push({left:f(dist)+"%",offset:(c.r+c.l+t)/T})}e.animate(frames,{duration:1000*T,fill:"forwards"})}function resetBrake(){["speed","react","lag","decel"].forEach((x,i)=>$(x).value=[60,1.5,.4,4][i]);$("truck").getAnimations().forEach(a=>a.cancel());calc()}function micro(){let d=+$("mspeed").value/3.6*3;$("mresult").textContent=fmt(d)+" m";return d}$("mspeed").onchange=micro;function runMicro(){micro();animate($("mtruck"),"5%","80%",3000)}function curve(){let v=+$("cspeed").value,q=(v/40)**2;$("cv").textContent=v;$("cratio").textContent=q.toLocaleString("vi-VN",{minimumFractionDigits:2,maximumFractionDigits:2})+" lần";$("cbar").style.width=q/4*100+"%"}$("cspeed").oninput=curve;curve();function pathMove(path,el,ms){let p=$(path),e=$(el),start=performance.now(),len=p.getTotalLength();function tick(t){let f=Math.min(1,(t-start)/ms),pt=p.getPointAtLength(f*len),n=p.getPointAtLength(Math.min(len,f*len+1));e.setAttribute("transform","translate("+pt.x+" "+pt.y+") rotate("+Math.atan2(n.y-pt.y,n.x-pt.x)*180/Math.PI+")");if(f<1)requestAnimationFrame(tick)}requestAnimationFrame(tick)}function runCurve(){pathMove("cpath","ctruck",3800*40/+$("cspeed").value)}function runTurn(){pathMove("fp","fw",3800);pathMove("rp","rw",3800)}runTurn();document.querySelectorAll("[data-zone]").forEach(b=>b.onclick=()=>{document.querySelectorAll(".zone").forEach(x=>x.classList.remove("active"));$(b.dataset.zone).classList.add("active");let xy={front:[220,48],left:[120,155],right:[320,180],rear:[220,295]}[b.dataset.zone];$("bike").setAttribute("transform","translate("+xy.join(" ")+")");$("zoneText").textContent=b.textContent+": vùng có thể hạn chế quan sát. Phạm vi thực tế tùy thiết kế xe."});document.querySelector("[data-zone=right]").click();function playSteps(btn){let els=[...btn.parentElement.querySelectorAll(".steps div")];els.forEach(x=>x.classList.remove("active"));btn.disabled=true;els.forEach((x,i)=>setTimeout(()=>{x.classList.add("active");if(i===els.length-1)btn.disabled=false},i*650))}function searchReport(){let q=$("query").value.trim().toLocaleLowerCase("vi"),els=[...document.querySelectorAll("main h1,main h2,main h3,main p,main tr")];els.forEach(x=>x.style.background="");if(!q){$("searchResult").textContent="";return}let matches=els.filter(x=>x.textContent.toLocaleLowerCase("vi").includes(q));matches.forEach(x=>x.style.background="#fff0c6");$("searchResult").textContent=matches.length+" đoạn/bảng phù hợp";if(matches.length)matches[0].scrollIntoView({behavior:"smooth",block:"center"})} $("query").addEventListener("keydown",e=>{if(e.key==="Enter")searchReport()});'''
body,nav=render(True)
menu=''.join('<a href="#'+i+'">'+escape(h)+'</a>' for i,h in nav)
web='<!doctype html><html lang="vi"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Thẩm định học liệu CSGT</title><style>'+CSS+'</style><header><small>NGHIÊN CỨU ĐẦU VÀO • AN TOÀN XE TẢI NẶNG</small><h1>Hồ sơ thẩm định học liệu giao thông</h1><p>12 tài liệu · 162 bản ghi · 6 video · 5 phần phân tích</p></header><div class="shell"><aside><strong>Mục lục</strong><p><input id="query" placeholder="Tìm nội dung (ví dụ: điểm mù)" aria-label="Tìm nội dung"><button onclick="searchReport()">Tìm</button></p><div id="searchResult"></div>'+menu+'<p><button onclick="window.print()">In báo cáo</button></p><div class="quick"><a href="#brakeLab">Mô phỏng phanh</a></div></aside><main>'+body+'</main></div><footer>Chỉ sử dụng nội dung bản phân tích đã cung cấp • Bản nghiên cứu, chưa phải giáo án</footer><script>'+JS+'</script></html>'
(W/'index.html').write_text(web,encoding='utf-8')
body,nav=render(False)
wordcss='''@page{size:A4;margin:2cm}body{font-family:Arial;font-size:11pt;color:#24394a}h1{font-size:18pt;color:#302D80;page-break-before:always;line-height:125%;margin-top:14pt}h1.cover{page-break-before:auto;font-size:24pt;color:#302D80}h2{font-size:15pt;color:#302D80;margin:15pt 0 7pt;page-break-after:avoid}h3{font-size:12pt;color:#39368F;margin:12pt 0 6pt;page-break-after:avoid}p{line-height:145%;margin:6pt 0}table{border-collapse:collapse;width:100%;font-size:9.5pt;margin:8pt 0}td,th{border:1px solid #aabcc6;padding:5pt;vertical-align:top}th{background-color:#302D80;color:white;font-weight:bold}tr{page-break-inside:avoid}.figure{margin:10pt 0;text-align:center;page-break-inside:avoid}.caption{font-size:9pt;color:#536777;font-style:italic}blockquote{border-left:4pt solid #39368F;background:#edf6f4;padding:10pt;font-weight:bold}code{font-family:Arial}'''
doc='<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Báo cáo thẩm định</title><style>'+wordcss+'</style></head><body>'+body+'</body></html>'
(D/'Bao-cao-tham-dinh.html').write_text(doc,encoding='utf-8-sig')
(W/'README.txt').write_text('MỞ WEB: nhấp đúp index.html (offline). Có mục lục, tìm kiếm, các mô phỏng tương tác, sơ đồ chạy từng bước và nút in. Không cần Internet.\nTẠO LẠI: python build.py (yêu cầu Pillow đã có trên máy). Nguồn duy nhất: bao-cao-nguon.txt, là bản phân tích đã cung cấp. Không sửa tệp gốc.\nMÔ PHỎNG: chỉ minh họa; không dùng để xác định khoảng cách vận hành, giới hạn lật hoặc quy trình phanh khẩn cấp. Nội dung pháp lý cần xác minh trước khi dùng chính thức.\n',encoding='utf-8')
(W/'Mo-web.bat').write_text('@echo off\r\nstart "" "%~dp0index.html"\r\n',encoding='ascii')
print('OK',len(src),'source lines',len(s),'characters',len(F),'visuals',len(web),'HTML chars')
