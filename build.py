# 產生所有頁面：在這個資料夾執行 python build.py。文字內容都在這個檔案裡。
j=''.join
from PIL import Image
def img(n,alt='',lazy=True):  # 真實截圖放在 img/，自動帶入寬高避免版面跳動
    w,h=Image.open(f'img/{n}.webp').size
    return f'<img src="img/{n}.webp" width="{w}" height="{h}" alt="{alt}"'+(' loading="lazy"' if lazy else '')+'>'
def full(n,alt,lazy=True): return f'<div class="plate"><a class="scr" href="img/{n}.webp" target="_blank" rel="noopener">{img(n,alt,lazy)}</a></div>'
def half(n,alt,cap): return f'<figure class="half">{full(n,alt)}<figcaption>{cap}</figcaption></figure>'
def zoom(n,alt,cap): return f'<figure class="zoom pic">{img(n,alt)}<figcaption>{cap}</figcaption></figure>'
def steps_(t,l): return f'<section class="flow one"><h2>{t}</h2><div class="after"><ol style="--n:{len(l)}">'+j(f'<li>{x}</li>' for x in l)+'</ol></div></section>'
def side(name,items,on): return f'<div class="side"><b>{name}</b>'+j(f'<span{" class=on" if i==on else ""}>{i}</span>' for i in items)+'</div>'
def shot(cls,label,inner,tab=True): return f'<div class="shot" role="img" aria-label="{label}"'+(' tabindex="0"' if tab else '')+f'><div class="ui {cls}">{inner}</div></div>'
# ---- 真實案例：裝備出入庫管理系統（畫面已去識別化重繪，色碼取自原色系方案）----
ROLES=['深底側欄','主色','強調／選中','強調亮色','第三色','資訊','頁面底']
SCHEMES=[('a','橄欖綠','Olive + Brass','穩重、低彩度',['#1e261a','#3d4f2f','#8a6a23','#c29a3f','#b0612f','#3f6f80','#f4f4f0'],'8.9','5.0'),
 ('b','深藍','Blue + Sky','資訊系統感最強',['#0f1f33','#1f3f66','#2a68a8','#5aa0e6','#c07a2c','#3a7d8c','#f3f5f8'],'10.7','5.8'),
 ('c','石墨琥珀','Graphite + Amber','重點動作最醒目',['#1b1e21','#2e3338','#a45f0c','#e0922e','#4d7a70','#3d6d8a','#f3f3f2'],'12.7','5.0')]
MENU=['首頁','借用單管理','裝備主檔','人員管理','借用紀錄','櫃位管理','異常紀錄','系統設定']
pill=lambda x:f'<em class="{ {"在庫":"ok","借出":"in","保養中":"th","異常":"bad"}[x] }">{x}</em>'
erow=[('EQ-0012817','無線電','A 區','周小姐','A-03-07','在庫','09/02 08:12'),('EQ-0012802','無線電','A 區','林先生','A-03-08','借出','09/02 07:55'),('EQ-0012766','照明設備','B 區','張先生','B-02-12','在庫','09/01 17:40'),('EQ-0010524','測量儀','B 區','吳小姐','B-01-04','在庫','09/01 16:22'),('EQ-0010513','測量儀','C 區','王先生','C-02-03','異常','09/01 15:08'),('EQ-0009931','防護裝備','C 區','李小姐','C-04-01','保養中','08/31 14:30'),('EQ-0009902','防護裝備','C 區','陳先生','C-04-02','在庫','08/31 11:16'),('EQ-0009870','照明設備','B 區','黃小姐','B-02-09','借出','08/31 09:47')]
elist=side('裝備出入庫',MENU,'裝備主檔')+'<div class="main"><div class="ttl"><b>裝備主檔</b><span>王小明，登出</span></div><div class="tool"><span class="in1">搜尋編號、保管人</span><span class="btn o">全部類別</span><span class="btn o">全部狀態</span><span class="btn o" style="margin-left:auto">匯出</span><span class="btn">新增裝備</span></div><div class="er h"><span>編號</span><span>類別</span><span>單位</span><span>保管人</span><span>櫃位</span><span>狀態</span><span>最後異動</span></div>'+j('<div class="er">'+j(f'<span>{pill(x) if i==5 else x}</span>' for i,x in enumerate(q))+'</div>' for q in erow)+'<div class="pg"><span>共 128 筆</span><i class="on">1</i><i>2</i><i>3</i><i>4</i></div></div>'
elogin='<div class="lg"><b>裝備出入庫<br>管理系統</b></div><div class="lf"><b>登入</b><span>帳號</span><i>請輸入帳號</i><span>密碼</span><i>請輸入密碼</i><span class="btn">登入</span></div>'
ehome=side('裝備出入庫',MENU[:6],'首頁')+'<div class="main"><div class="hi"><b>王小明，歡迎回來</b><span>借出 <b>2</b></span><span>待歸還 <b>1</b></span><span>待簽核 <b>4</b></span></div><div class="cd"><div><b>借用單管理</b>進入管理</div><div><b>裝備主檔</b>進入管理</div><div><b>借用紀錄</b>進入管理</div></div><p><b>近期出入庫</b></p>'+j(f'<div class="hr"><span>{q[6]}</span>{pill(q[5])}<span>{q[0]}</span><span>{q[3]}</span></div>' for q in erow[:5])+'</div>'
eq=dict(id='equipment',n='裝備出入庫管理系統',short='裝備出入庫',k='後台管理系統',y='2026',s1='比較三組配色後，採用穩重、低彩度的橄欖綠，再往下製作 prototype。',b='3×3',o='三組配色，各套用到登入、首頁和列表三個畫面。',pic='equipment/list',tool='Claude Design')
import zlib
VER=format(zlib.crc32(open('style.css','rb').read()),'x')  # 樣式改了就換版本號，避免瀏覽器用舊快取
STEPS=[(0,'規格與流程圖','工程師和客戶談定後交給我'),(1,'需求分析','讀懂規格，釐清疑問'),(1,'設計系統','訂出元件與規範，提供版本'),(0,'客戶選版','由工程師帶給客戶選擇'),(1,'Prototype','依流程圖製作，不確定就先問'),(1,'討論修改','和工程師確認哪裡要改'),(0,'整體確認','主管看過完整畫面')]
ROLE='獨立負責 UI/UX 設計'
TODO='<span class="todo">待補</span>'
# ---- 真實案例：列車資訊、試務（截圖來自作者的作品資料夾；文案只描述畫面上看得到的功能）----
train=dict(id='train',y='2025',bg='給中心端和車站的站務人員使用。客戶原本的系統太舊，想要改版，也希望確保資訊送達各車站。',tool='Figma',h='列車資訊<br>顯示系統',n='列車資訊顯示系統',short='列車資訊',k='車站營運後台',pic='train/lane',b='32',o='個畫面，涵蓋行車資訊、廣播、看板內容與設備報修。',
 s1='用泳道看月台、用列表找車次，同時掌握誤點並控制廣播。')
exam=dict(id='exam',y='2025',bg='給考試主辦單位的工作人員使用。他們定期舉辦考試，需要一套系統把試務工作整合在一起。',tool='Figma',n='試務管理系統',short='試務管理',k='考試營運後台',pic='exam/staff',b='52',o='個畫面，從新增場次一路做到成績管理。',
 s1='場次、報名審查、座位、監考人員和成績，都在同一套後台處理。')
otc=dict(id='otc',bg='給交易員使用的備用系統。平常的交易系統無法使用時，才會切換到這一套。',tool='Figma、Claude Design',n='交易備援系統',short='交易備援',k='金融交易後台',y='2026',r='儀表板、行情、下單、查詢',pic='otc/dash',b='F1/F2',o='買進與賣出各有快捷鍵，可以直接用鍵盤下單。',
 s1='盤前檢查、行情、下單與委託查詢，都在同一套備援介面完成。')
vgate=dict(id='vgate',tool='Claude Design、Claude',role='設計與前後端開發',n='vGate',k='資產與存取管理',y='2026',pic='vgate/dashboard',b='30',
 bg='管理實驗室的主機、網段、虛擬機和 VPN 帳號，給使用實驗室的部門和維運人員使用，用來取代原本的 Excel 台帳。',
 o='個畫面，從 prototype 一路做到前後端開發。',s1='把實驗室的主機、網段和 VPN 權限放在同一套系統，並先指出有風險的項目。')
ALL=[vgate,train,exam,otc,eq]
def page(file,title,desc,body,cur=''):
    nav=j(f'<a href="{h}"{" aria-current=page" if n==cur else ""}>{n}</a>' for n,h in [('作品','index.html#work'),('關於我','about.html'),('聯絡','#contact')])
    open(file,'w',encoding='utf8',newline='\n').write(f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..800&family=Noto+Sans+TC:wght@300..900&display=swap">
<link rel="stylesheet" href="style.css?v={VER}">
</head>
<body>
<header><a href="index.html">Wei，UI/UX 設計師</a><nav>{nav}</nav></header>
<main>
{body}
</main>
<footer id="contact"><p>想聊聊職缺，寫信給我</p><a href="mailto:bin2dy14@gmail.com">bin2dy14@gmail.com</a></footer>
</body>
</html>
""")

# ---- 首頁 ----
def feat(c,i):
    ui=img(c['pic']) if 'pic' in c else c['s'].split('>',1)[1].rsplit('</div>',1)[0]
    pic='' if i==0 else f'<a class="crop" href="{c["id"]}.html" tabindex="-1" aria-hidden="true"><div class="shot{" ph" if "pic" in c else ""}">{ui}</div></a>'
    return f"""<article class="feat{' first' if i==0 else ''}">{pic}<div class="ft"><h2><a href="{c['id']}.html">{c['n'].replace('管理系統','<span style="white-space:nowrap">管理系統</span>')}</a></h2><p class="kind">{c['k']}</p><p>{c['s1']}</p></div><div class="fig"><b>{c['b']}</b><p>{c['o']}</p><a class="more" href="{c['id']}.html" aria-label="看{c['n']}的完整案例">看完整案例 →</a></div></article>"""
CD='Claude Design'
# 其他作品：名稱、類型、一句話、說明、主圖、兩張小圖（檔名, 替代文字, 圖說）
others=[
 dict(id='subsidy',n='補助卡申辦平台',k='公共服務後台',s='從申請建檔、線上審查到發卡紀錄',p='承辦人員要核對兒童、監護人和附件。審查需要的資料集中在同一頁，不必在多個畫面之間來回。',
  m=('review-list','線上申辦審查清單，顯示案件類型與審核狀態'),h=[('apply','新增用戶卡片表單，左側為三步驟流程','左側列出三個步驟，並先寫明每一步有幾個必填欄位。'),('review','案件審查頁，集中顯示申請原因、附件與過往案件','申請原因、上傳文件和過往案件放在一起對照。')]),
 dict(id='job',n='職務媒合系統',k='人事後台',s='線上申請、多層審核與案件統計',p='申請人送出後可以自己查進度，承辦人員和主管則依狀態處理案件。',
  m=('cases','案件管理清單，申請人姓名已遮蔽'),h=[('dashboard','儀表板，每月申請案件數長條圖','依月份或類別查看申請量，日期區間可以自訂。'),('lookup','申請人查詢辦況的頁面','輸入案件編號和身分資料，就能查到目前進度。')]),
 dict(id='test',n='線上測驗系統',k='測驗平台',s='場次管理、線上作答與成績單',p='作答時隨時看得到剩餘時間、完成題數和漏答的題目，後台則管理場次的開放時間和對象。',
  m=('answer','線上作答畫面，右側為答題卡，上方顯示剩餘時間'),h=[('sessions','場次管理清單，開放對象已遮蔽','場次清單用標籤區分未開始、進行中、已取消和已結束。'),('score','成績單畫面，考生資料已遮蔽','交卷後先提醒保存成績單，再顯示分數和是否通過。')]),
 dict(id='counsel',tool='Figma、Claude Design',n='心理輔導管理系統',k='心理健康服務',s='管理個案、晤談次數與年度預算',p='每位個案的晤談次數、有效期限和補簽都要追蹤，預算也要隨時掌握。原版以 Figma 設計，這裡是用 Claude Design 改版的畫面。',
  m=('home','心理輔導管理系統首頁，顯示各項預算使用率與年度諮商人次'),h=[('people','個案人員清單，姓名與身分證字號已遮蔽','快到期、已過期和待補簽都用標籤標出，常用操作直接放在同一列。'),('budget','年度預算明細，以燈號標示剩餘比例','各區預算用燈號提醒，超支的金額以紅字顯示。')]),
 dict(id='scale',tool='Figma、Claude Design',n='心理評量施測系統',k='心理健康服務',s='設計量表、管理施測場次與分析結果',p='從設計量表、開放施測到查看結果，都在同一套後台。原版以 Figma 設計，這裡是用 Claude Design 改版的畫面。',
  m=('dashboard','問卷儀表板，顯示完成度、作答狀態與各題作答分布'),h=[('risk','量表風險設定，三段風險以色帶呈現','設定分數區間時，上方色帶會對照出低、中、高風險，再決定通知哪些單位。'),('session','施測場次畫面，受測者編號已部分隱碼','先看整場完成度，再依未填寫、填寫中、已完成查看人員。')]),
 dict(id='iam',n='身分與權限管理',k='單一登入平台',s='一個帳號登入多套系統，集中管理權限',p='使用者、系統清單和系統權限分成三個入口，每張卡片都說明可以在裡面做什麼。',
  m=('home','身分與權限管理系統首頁，三張功能卡片'),h=[('permission','系統權限管理清單，系統名稱已遮蔽','每套系統的存取模式、管理員和白名單人數列在同一列。'),('login','單一登入畫面','登入頁寫明可用的系統依名單而定，無法登入時也知道該找誰。')])]
old=['查號系統','值勤系統','繳費管理','機關官網','單位入口網']
page('index.html','Wei 後台設計作品集','UI/UX 設計師 Wei 的後台設計作品集：vGate、列車資訊、試務管理、交易備援與裝備出入庫。',f"""<section class="hero g">
<h1><span>再複雜的後台，</span><span>也能一眼知道下一步。</span></h1>
<p>我是 UI/UX 設計師 Wei，專做後台與內部系統。我把表格、流程和權限整理清楚，讓每天用它工作的人少走幾步。<a href="about.html">更多關於我</a></p>
<a class="shot ph" href="vgate.html" aria-label="vGate，看完整案例">{img('vgate/dashboard','',False)}</a>
</section>
<div id="work">{j(feat(c,i) for i,c in enumerate(ALL))}</div>
<section class="others"><h2>其他作品</h2><ul>{j(f'<li><a href="more.html#{o["id"]}">{img(o["id"]+"/"+o["m"][0])}<h3>{o["n"]}</h3><p>{o["s"]}</p><p>{o["k"]}</p><p>{o.get("tool",CD)}</p></a></li>' for o in others)}</ul><p class="old"><b>2025 年以前，以 Figma 設計</b>{'、'.join(old)}</p></section>""")

# ---- 作品詳細頁 ----
def case(c,nx,body):
    page(c['id']+'.html',f"{c['n']}｜Wei 後台設計作品集",c['s1'],f"""<article class="case">
<h1>{c.get('h',c['n'])}</h1>
<p class="lead">{c['s1']}</p>
<dl class="meta"><div><dt>類型</dt><dd>{c['k']}</dd></div><div><dt>範圍</dt><dd>{c.get('r',c['b']+' 個畫面')}</dd></div><div><dt>時間</dt><dd>{c.get('y',TODO)}</dd></div><div><dt>工具</dt><dd>{c['tool']}</dd></div><div><dt>我的角色</dt><dd>{c.get('role',ROLE)}</dd></div></dl>
{body}
</article>
<nav class="next" aria-label="其他案例"><a href="{nx['id']}.html"><span>下一個作品</span><b>{nx['n']} →</b><span>{nx['s1']}</span></a><a href="index.html#work">回到所有作品</a></nav>""",'作品')
hint='<p class="hint">左右滑動看完整畫面，點圖看原尺寸</p>'
bg=lambda c:f'<section class="txt"><h2>專案背景</h2><p>{c["bg"]}</p></section>'
case(vgate,train,full('vgate/dashboard','vGate 首頁：資產數量、待處理的風險項目、最近查看與快速入口',False)+hint+bg(vgate)+f"""
<section class="txt"><h2>先看風險</h2><p>首頁不只列數字，也把需要處理的項目排在前面，並寫明影響範圍。</p></section>
<section class="txt"><h2>我做到哪裡</h2><p>從 prototype 一路做到前後端開發。前端用 React，後端用 ASP.NET Core，都由我和 Claude 協作完成。</p></section>
{steps_('從設計到開發',['分析需求','用 Claude Design 做 prototype','用 Claude 開發前後端'])}
<h2 class="sub">同一件事，依急迫程度提醒</h2>
{zoom('vgate/z2','待處理清單局部：VPN 防火牆規則即將到期，剩 11 天','到期前先用黃色提醒，寫明剩幾天，以及到期後會影響誰。')}
{zoom('vgate/z1','待處理清單局部：VPN 防火牆規則已過期 78 天','過期後轉為紅色，改寫已過期幾天，以及目前可能無法連線的範圍。')}
{full('vgate/topology','網路拓樸圖的群組泳道檢視，依網段分組顯示主機、虛擬機與帳號')}{hint}
<section class="txt"><h2>泳道：看一個網段</h2><p>每個網段一列，上面有哪些主機、虛擬機和帳號一眼看完。</p></section>
<section class="txt"><h2>樹狀：看誰能連到哪</h2><p>從部門、VPN 帳號、網段到主機逐層往下，適合追查權限。</p></section>
<section class="txt"><h2>狀態不只靠顏色</h2><p>停用的節點用虛線，有問題的加上警示圖示和文字，例如「網段已停用」。</p></section>
{half('vgate/tree','網路拓樸圖的分層樹狀檢視','樹狀檢視分成部門、VPN 帳號、網段和主機四層。')}
{half('vgate/focus','選取 VLAN 30 後，相關節點與連線加亮','選取一個節點，只加亮和它相關的連線，並顯示摘要。')}
<h2 class="sub">在清單裡直接找到答案</h2>
{full('vgate/vlan','VLAN 管理清單，展開後顯示網段上的虛擬機與可存取的 VPN 帳號')}{hint}
{half('vgate/ip','在 VLAN 清單搜尋 IP 位址，顯示所屬網段','輸入一個 IP，就會告訴你它落在哪個網段。')}
{half('vgate/vm-list','VM 清單，展開一列顯示其上的應用','點開一台虛擬機，直接看到上面有哪些應用。')}
<h2 class="sub">降低出錯的機會</h2>
{zoom('vgate/import','匯入預覽：九列資料中三列有錯誤，逐列說明原因','從 Excel 匯入前先預覽。錯誤逐列說明原因，也能整份複製，貼給填表的人修改。')}
{zoom('vgate/cred','主機帳密視窗，密碼預設隱藏','密碼預設隱藏，要有權限才能查看明文，關閉後立即清除。')}
<h2 class="sub">依權限調整首頁</h2>
{half('vgate/perm-host','只有主機權限時的首頁','只有主機權限的人，選單和首頁只留下用得到的內容。')}
{half('vgate/perm-none','沒有功能權限時的首頁','還沒開通功能的人，畫面會說明原因，以及該找誰處理。')}""")
case(train,exam,full('train/lane','行車訊息管理的泳道檢視：每個月台一列，車次以卡片依序排列',False)+hint+bg(train)+f"""
<section class="txt"><h2>泳道：看月台</h2><p>每個月台一列，車次依序排開。哪一個月台有狀況，不必讀表格就看得到。</p></section>
<section class="txt"><h2>列表：找車次</h2><p>可依車站、車次、車種和準誤狀態查詢，並排比對表定與實際時間。</p></section>
{full('train/list','行車訊息管理的列表檢視，誤點車次以黃底標示，重要車次可釘選')}{hint}
<h2 class="sub">異常要先被看見</h2>
{zoom('train/z1','泳道局部：誤點車次為黃色，發車時間未定的月台為紅色','誤點的車次變黃，發車時間未定時整個月台變紅。準誤狀態同時寫成文字，不只靠顏色分辨。')}
{zoom('train/z2','畫面下方固定列：停駛與開車時間未定的車次','停駛和開車時間未定的車次固定在畫面下方，捲動月台時也不會漏看。宣導廣播和停止播放留在左側。')}
{steps_('建立一個車次',['填車次資料','選停靠站','填行駛時間','確認並通知車站'])}
{half('train/stops','停靠站選擇畫面，車站依縣市與路線順序排列','停靠站依地區和縣市排列，可以逐站點選、整個縣市全選，或直接設為各站皆停。')}
{half('train/confirm','確認建立車次的對話框','送出前說清楚後果：哪些車次不會同步，發布後會通知哪些車站。')}
<h2 class="sub">看板、廣播與設備</h2>
{half('train/led','LED 節慶圖片設定畫面，依看板尺寸分區上傳','節慶圖片依看板類型和尺寸分區上傳，尺寸與檔案格式直接標在旁邊。')}
{half('train/tts','AI 文字轉語音對話框，可調整國語與英語的語速和音高','廣播可以輸入文字產生語音，國語和英語並排調整語速、音高，存檔前先試聽。')}
{full('train/dash','儀表板：介接服務狀態與各區營運處設備異常數')}{hint}
<section class="txt"><h2>設備狀態總覽</h2><p>先看介接服務是否正常，再看各營運處哪一類設備出問題，展開後往下追。</p></section>
<section class="txt"><h2>操作引導</h2><p>功能多，所以在畫面上直接逐步說明，隨時可以從右側選單重新開啟。</p></section>
<section class="txt"><h2>字級切換</h2><p>頁首固定提供大、中、小三種字級，依閱讀需要切換。</p></section>""")
case(exam,otc,full('exam/sessions','場次管理列表，顯示場次狀態與審核狀態',False)+hint+bg(exam)+f"""
<section class="txt"><h2>以場次為中心</h2><p>報名、座位、人員和成績都掛在場次底下，進入後標題旁會標出目前是哪一場。</p></section>
<section class="txt"><h2>用狀態推進工作</h2><p>場次狀態和審核狀態分成兩欄，看得出工作做到哪裡、卡在哪一關。</p></section>
{steps_('一場考試的主要工作',['新增場次','審核場次','審查報名','安排座位','分派人員','管理成績'])}
{half('exam/dates','新增場次的日期設定步驟','新增場次分成三步。報名、撤銷、異動和查詢等日期集中在同一步，方便對照先後。')}
{half('exam/review','報名資料審查列表，姓名與身分證字號已遮蔽','AI 與人工審核的結果列在同一張表，可依審核狀態篩選。')}
<h2 class="sub">介面細節</h2>
{zoom('exam/z1','場次列表局部：狀態與可用操作','操作隨狀態改變：暫存時可以修改或刪除，審核成功後只剩確認。')}
{zoom('exam/z2','報名審查局部：審核狀態與未通過項目','標籤區分 AI 通過和人工通過；沒通過時，旁邊直接寫出是哪一項有問題。')}
{full('exam/staff','場次人員管理畫面，員工編號與姓名已遮蔽')}{hint}
<section class="txt"><h2>人員分派</h2><p>上方先看各職能還缺幾人，下方再依考場、大樓和教室逐一安排，也可以自動分派。</p></section>
<section class="txt"><h2>座位圖</h2><p>座位照教室實際的講台和門口位置排列，安排時就像看著現場。</p></section>
<section class="txt"><h2>特殊需求</h2><p>考生的特殊身分和考場的無障礙設施顯示在同一個視窗，排座位時直接對照。</p></section>
{half('exam/seat','手動安排座位視窗，考生姓名與身分證字號已遮蔽','依序選大樓、樓層和教室，再從座位圖點選位置。')}
{half('exam/room','教室座位圖設定視窗','先輸入欄數、列數、門和講台位置，再產生座位圖。')}""")

case(otc,eq,full('otc/dash','儀表板：交易筆數、備援切換次數、盤前準備、自我檢測、即時監控與公告',False)+hint+bg(otc)+f"""
<section class="txt"><h2>先確認能不能交易</h2><p>儀表板把盤前準備、系統檢測和緊急公告放在一起，開盤前先看這一頁。</p></section>
<section class="txt"><h2>同一套買賣顏色</h2><p>行情、下單和查詢都用紅色代表買、綠色代表賣，並附上文字，換頁也不用重新適應。</p></section>
<h2 class="sub">異常直接指出來</h2>
{zoom('otc/z1','盤前準備區塊，行情檔連線異常以紅框標示','標題先寫出有幾項異常，出問題的項目再用紅框標示，並寫明原因。')}
{zoom('otc/z2','自我檢測區塊，四項服務正常','每項服務都顯示回應時間。系統每 5 分鐘自動檢測，也可以手動重新檢測。')}
{full('otc/order','委託下單畫面：上方為下單表單與報價，下方為委託清單，帳號與券商代號已遮蔽')}{hint}
<section class="txt"><h2>一頁完成下單</h2><p>填單、看報價和確認委託結果都在同一頁，送出後不用切換畫面追蹤。</p></section>
<section class="txt"><h2>速報列</h2><p>最新一筆委託的狀態固定顯示在清單上方，不用在表格裡找。</p></section>
<section class="txt"><h2>多筆委託</h2><p>除了逐筆填寫，也可以一次匯入多筆。清單可以依委託單號搜尋並匯出。</p></section>
<h2 class="sub">下單細節</h2>
{zoom('otc/z3','下單表單局部：買進 F1、賣出 F2','買進和賣出用顏色、文字和快捷鍵三種方式區分，降低按錯的機會。')}
{zoom('otc/z4','委託清單局部：委託狀態與刪除按鈕','只有委託中和部分成交的單會出現刪除按鈕，已結束的單不會誤按。')}
{half('otc/quote','行情列表，暫停交易的股票整列變淡','行情列表把報買、報賣和成交分組。暫停交易的股票整列變淡，並加上標籤。')}
{half('otc/panel','下單頁右側的單一股票報價','下單頁右側只留這一檔股票的報價，填價格時可以直接對照。')}
{full('otc/query','委託與成交查詢畫面，帳號與券商名稱已遮蔽')}{hint}
<section class="txt"><h2>委託與成交分開查</h2><p>兩種紀錄用頁籤切換，頁籤上直接顯示筆數。</p></section>
<section class="txt"><h2>先看重點，再展開</h2><p>列表只放常用欄位，點擊任一列再展開詳情。</p></section>
<section class="txt"><h2>四種狀態</h2><p>委託與查詢的 prototype 都準備了有資料、空狀態、載入中和錯誤四種情況。</p></section>""")

page('more.html','其他作品｜Wei 後台設計作品集','補助卡申辦、職務媒合、線上測驗、心理輔導、心理評量與身分權限管理的介面設計。',f"""<article class="case more-page">
<h1>其他作品</h1>
<p class="lead">六套 2026 年的後台系統，單位名稱與個人資料已遮蔽或替換。</p>
<ul class="jump">{j(f'<li><a href="#{o["id"]}">{o["n"]}</a></li>' for o in others)}</ul>
{j(f'''<section class="work" id="{o['id']}"><div><h2>{o['n']}</h2><p class="kind">{o['k']}，{o.get('tool',CD)}</p></div><p class="about-work">{o['p']}</p>{full(o['id']+'/'+o['m'][0],o['m'][1])}{hint}{j(half(o['id']+'/'+a,t,c) for a,t,c in o['h'])}</section>''' for o in others)}
</article>
<nav class="next" aria-label="其他案例"><a href="vgate.html"><span>看完整案例</span><b>{vgate['n']} →</b><span>{vgate['s1']}</span></a><a href="index.html#work">回到所有作品</a></nav>""",'作品')

def card(x):
    k,n,e,d,cs,c1,c2=x
    return f'<label class="card"><input type="radio" name="scheme" value="{k}"{" checked" if k=="a" else ""}><span class="bars">'+j(f'<i style="background:{h}"></i>' for h in cs)+f'</span><b>{n}{"<mark>最後採用</mark>" if k=="a" else ""}</b><span>{e}</span><span>{d}</span><span class="hex">'+j(f'<span><i style="background:{h}"></i>{q}<code>{h}</code></span>' for q,h in zip(ROLES,cs))+f'</span><span class="cr">白字對比：主色 {c1}:1，強調色 {c2}:1</span></label>'
steps=['定義 7 個色彩角色','做出三組色票','套用到三個關鍵畫面','並排比較','用 Claude Design 做 prototype']
page('equipment.html','裝備出入庫管理系統｜Wei 後台設計作品集',eq['s1'],f"""<article class="case eqp">
<h1>裝備出入庫<br>管理系統</h1>
<p class="lead">{eq['s1']}</p>
<dl class="meta"><div><dt>類型</dt><dd>{eq['k']}</dd></div><div><dt>時間</dt><dd>2026</dd></div><div><dt>工具</dt><dd>Claude Design</dd></div><div><dt>我的角色</dt><dd>{ROLE}</dd></div></dl>
{full('equipment/list','裝備主檔：序號、型號、庫房、保管人與狀態',False)}<p class="hint">左右滑動看完整畫面，點圖看原尺寸。單位、品項與人員皆為替換過的示意資料。</p>
<section class="flow one"><h2>先決定配色，再做畫面</h2><div class="after"><ol>{j(f'<li>{x}</li>' for x in steps)}</ol></div></section>
<fieldset class="cards"><legend>三組配色，點選後套用到下方示意畫面</legend>{j(map(card,SCHEMES))}</fieldset>
<div class="plate">{shot('eq','裝備主檔列表畫面，依選擇的配色顯示',elist)}</div><p class="hint">左右滑動看完整畫面</p>
<figure class="half"><div class="plate">{shot('eq sm login','登入畫面，依選擇的配色顯示',elogin,False)}</div><figcaption>登入：大面積深色最能看出整體氣氛。</figcaption></figure>
<figure class="half"><div class="plate">{shot('eq sm','首頁畫面，依選擇的配色顯示',ehome,False)}</div><figcaption>首頁：檢查橫幅、卡片和狀態標籤放在一起是否清楚。</figcaption></figure>
<section class="txt"><h2>比較方法</h2><p>三組配色使用相同的色彩角色，版面完全不變，差異只來自顏色，比較時不會被其他因素干擾。</p></section>
<section class="txt"><h2>可讀性</h2><p>三組的主色與強調色搭配白字，對比都超過 4.5:1，符合 WCAG AA 對一般文字的要求。</p></section>
<section class="txt"><h2>最後的選擇</h2><p>採用橄欖綠搭配黃銅色。它低彩度、穩重，最貼近這套系統的裝備管理情境；黃銅色只留給選中狀態和重點動作。</p></section>
<section class="txt"><h2>定案後的畫面</h2><p>配色確定後，用 Claude Design 做出可操作的 prototype。領用單從填寫、送審到核准，都用相同的左右分欄：左邊是單據資訊，右邊是裝備明細。</p></section>
{full('equipment/form','編輯領用單：左側基本資料，右側領用裝備與附件數量')}{hint}
{half('equipment/review','領用單審核詳情，下方為退回與核准按鈕','審核時沿用同樣的分欄，核准和退回固定在畫面下方。')}
{half('equipment/home','首頁：今日概況與三個功能入口','首頁先看領用中、在庫和待審核的數量，再進入各項功能。')}
</article>
<nav class="next" aria-label="其他案例"><a href="vgate.html"><span>下一個作品</span><b>{vgate['n']} →</b><span>{vgate['s1']}</span></a><a href="index.html#work">回到所有作品</a></nav>""",'作品')

# ---- 關於我 ----
jobs=[('大四實習至今','網頁設計師','凌群電腦股份有限公司'),('2020 年 6 月畢業','多媒體設計系','德明財經科技大學')]
# 照片：把 me.jpg / me.png / me.webp 放進 img 後重新執行，就會取代預留圖
ME=next((f'img/me.{e}' for e in('webp','jpg','jpeg','png') if __import__('os').path.exists(f'img/me.{e}')),None)
PHOTO=f'<div class="photo"><img src="{ME}" alt="Wei 的照片"></div>' if ME else '''<div class="photo" role="img" aria-label="照片預留位置"><svg viewBox="0 0 400 500" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><path fill="#c9270f" d="M0 0h400v500H0z"/><circle cx="200" cy="205" r="82" fill="#fff"/><path fill="#fff" d="M40 500c0-110 66-178 160-178s160 68 160 178z"/></svg><p>換成你的照片</p></div>'''
page('about.html','關於 Wei｜UI/UX 設計師','Wei 的自我介紹、能力與經歷。',f"""<section class="me g">
{PHOTO}
<div><h1><span>我喜歡別人覺得</span><span>很難整理的系統。</span></h1>
<p>我是 Wei，專做後台與內部系統的 UI/UX 設計師。後台的使用者沒辦法選擇要不要用，每天要用上好幾個小時，所以少一個步驟、少一次確認，對他們都很有感。</p>
<p>我會先分析規格和流程圖，訂好設計系統，再做成可以操作的 prototype。最常處理的是大量清單、複雜權限和數據報表。</p>
<p>目前在找 UI/UX 設計師的全職工作。</p></div></section>
<section class="skill"><h2>我怎麼完成一個專案</h2>
<p class="scope">我負責需求分析、設計系統、介面和 prototype，和工程師密切合作。黑色是我做的，白色由工程師、客戶或主管進行。</p>
<p class="scope"><a href="vgate.html">vGate</a> 比較不同：設計完成後，前後端開發也由我用 Claude 完成。</p>
<ol class="chain">{j(f'<li{"" if me else " class=dev"}><b>{a}</b><span>{t}</span></li>' for me,a,t in STEPS)}</ol>
<p class="tools"><b>常用工具</b>早期以 Figma 設計，現在用 Claude Design 製作 prototype，也用 Claude 開發</p></section>
<section class="about g"><h2>經歷</h2><ul>{j('<li>'+j(f'<span>{x}</span>' for x in r)+'</li>' for r in jobs)}</ul></section>""",'關於我')
