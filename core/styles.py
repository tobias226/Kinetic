CSS = r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
:root { --mint:#b1c8e4; --bright:#dde6f0; --bg:#080f16; --panel:#111d28; --ink:#eef2f6; --muted:#84aed2; --gold:#6a90c9; --line:#24394b; }
html, body, [class*="css"], [data-testid="stApp"] {font-family:'DM Sans',sans-serif!important;}
.stApp {background: radial-gradient(ellipse 80% 45% at 83% -10%,#172c3f 0%,transparent 74%),#0a1219;color:var(--ink);}
.main .block-container {padding-top:1.55rem;padding-bottom:4rem;max-width:1300px;}
header[data-testid="stHeader"] {background: transparent!important;}
[data-testid="stSidebar"] {background:#0a151f;border-right:1px solid #1e3040;}
[data-testid="stSidebar"] .block-container {padding-top:2rem;}
[data-testid="stSidebar"] hr {border-color:#243a4d;}
[data-testid="stSidebar"] [role="radiogroup"] label {padding:.36rem .5rem;border-radius:8px;}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {background:#172837;}
[data-testid="stMetric"] {background:#121f2a;border:1px solid #223648;padding:18px 20px;border-radius:14px;min-height:122px;}
[data-testid="stMetricLabel"] {color:#8eaed6;font-size:.80rem;}
[data-testid="stMetricValue"] {color:#ebf0f7;font-size:2rem;font-weight:700;}
[data-testid="stMetricDelta"] {font-size:.72rem;}
[data-testid="stVerticalBlock"] {gap:.75rem;}
.stButton>button[kind="primary"], .stDownloadButton>button[kind="primary"] {background:#b1c8e4;color:#0f1a24;border:1px solid #b1c8e4;font-weight:700;border-radius:9px;padding:.64rem 1.15rem;}
.stButton>button[kind="primary"]:hover {background:#dde6f0;color:#0a1219;border-color:#dde6f0;}
.stButton>button[kind="secondary"],.stDownloadButton>button {border:1px solid #365773;background:#162532;color:#e4ebf3;border-radius:9px;}
.stButton>button:hover,.stDownloadButton>button:hover {border-color:#b1c8e4;color:#b1c8e4;}
[data-testid="stTabs"] button {color:#98bbda;}
[data-testid="stMarkdownContainer"] a {color:#bbd1ec;text-decoration-color:#4b7fbe;}
[data-testid="stDataFrame"] {border:1px solid #223648;border-radius:11px;overflow:hidden;}
[data-testid="stExpander"] {border:1px solid #23384b;border-radius:10px;}
[data-testid="stAlert"] {border-radius:10px;}
h1,h2,h3{font-family:'Manrope','DM Sans',sans-serif!important;letter-spacing:-.035em;}
h1{font-weight:800!important;} h2{font-weight:700!important;}
.portal-eyebrow,.eyebrow{color:#97b5da;font-size:.73rem;font-weight:700;letter-spacing:.17em;text-transform:uppercase;}
.portal-wordmark{font-family:Manrope,sans-serif;font-size:1.42rem;letter-spacing:.10em;font-weight:800;line-height:1.5;}
.portal-wordmark span {color:#b1c8e4;}
.concept-tag {color:#7eaad1;font-size:.74rem;letter-spacing:.09em;}
.portal-hero{margin-top:1.4rem;border:1px solid #2c475f;border-radius:25px;position:relative;overflow:hidden;padding:clamp(1.45rem,3.8vw,3.6rem);min-height:540px;background:radial-gradient(circle at 78% 28%,rgba(69,123,188,.18),transparent 33%),radial-gradient(circle at 25% 95%,rgba(35,58,78,.45),transparent 32%),linear-gradient(122deg,#121f2a,#081118 78%);}
.portal-hero:before{content:"";position:absolute;inset:0;background:linear-gradient(120deg,rgba(255,255,255,.02),transparent 23%,transparent 78%,rgba(255,255,255,.02));pointer-events:none;}
.portal-hero:after{content:"";pointer-events:none;position:absolute;right:-7%;top:6%;width:44%;height:92%;border:1px solid rgba(177,200,228,.12);transform:skew(-23deg) rotate(-9deg);box-shadow:-30px 20px 0 -2px rgba(170,198,233,.05),-65px 55px 0 -2px rgba(170,198,233,.04),-110px 90px 0 -2px rgba(170,198,233,.03);}
.hero-grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(360px,.85fr);gap:1.7rem;align-items:center;position:relative;z-index:2;min-height:460px;}
.portal-hero .hero-title{font-family:Manrope,sans-serif;font-weight:800;font-size:clamp(2.7rem,5.6vw,5.1rem);line-height:1.04;letter-spacing:-.068em;color:#eef1f5;max-width:740px;margin:22px 0 20px;}
.portal-hero em{font-style:normal;color:#b1c8e4;}
.portal-hero .subhead{font-size:1.11rem;line-height:1.8;max-width:585px;color:#91b0d7;}
.hero-footer{display:flex;gap:20px;flex-wrap:wrap;margin-top:36px;padding-top:22px;border-top:1px solid var(--line);max-width:740px;}
.hero-footer span{font-size:.73rem;color:#a1bcdd;letter-spacing:.08em;}
.hero-footer strong{display:block;font-size:.92rem;color:#ecf0f5;letter-spacing:0;margin-top:6px;}
.main-intro{margin:0 0 20px 0;}
.main-intro .page-title{font-family:Manrope,sans-serif;font-weight:800;font-size:2.28rem;letter-spacing:-.05em;color:#f0f3f6;margin:8px 0 8px;}
.main-intro .page-desc{color:#8fafd7;font-size:.99rem;line-height:1.7;max-width:780px;}
.glass-card{min-height:140px;border:1px solid #233749;background:linear-gradient(135deg,#15222e,#0f1922);border-radius:14px;padding:23px 23px;margin-bottom:9px;}
.glass-card .card-value{font-family:Manrope,sans-serif;font-size:1.24rem;font-weight:700;letter-spacing:-.04em;margin:12px 0;color:#e9eff6;}
.muted{color:#81a5d2;font-size:.83rem;line-height:1.65;}
.section-line{border-top:1px solid #223647;margin-top:22px;padding-top:13px;}
.topic-card{min-height:155px;padding:22px 23px;border-radius:15px;background:#121f2b;border:1px solid #24394c;}
.topic-card .tag{color:#adc5e2;font-size:.72rem;letter-spacing:.11em;font-weight:700;}
.topic-card .title{font-size:1.08rem;font-weight:700;color:#eef1f5;margin:11px 0 6px;}
.topic-card p{font-size:.87rem;color:#95b4d9;line-height:1.63;}
.ribbon{display:inline-block;font-size:.72rem;letter-spacing:.08em;padding:6px 10px;border-radius:22px;background:#193044;border:1px solid #315075;color:#cbdcf0;font-weight:700;}
.ribbon-demo{background:#1b273a;border-color:#33588f;color:#a7c2ea;}
.score{font-family:Manrope,sans-serif;font-size:2.65rem;line-height:1.15;font-weight:800;color:#e0e8f2;}
.evidence-line{color:#90b0d7;font-size:.82rem;padding:.56rem 0;border-bottom:1px solid #1e3141;}
.highlight-text{color:#b8cfeb;}
.hero-smallnote{font-size:.8rem;color:#6d97ca;margin-top:15px;}

.hero-visual{position:relative;height:440px;border:1px solid rgba(177,200,228,.12);border-radius:22px;background:radial-gradient(circle at 70% 20%,rgba(98,147,206,.14),transparent 24%),linear-gradient(180deg,rgba(15,24,32,.92),rgba(10,17,24,.84));box-shadow:inset 0 1px 0 rgba(255,255,255,.03);overflow:hidden;}
.hero-visual .grid-lines{position:absolute;inset:0;background-image:linear-gradient(rgba(177,200,228,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(177,200,228,.06) 1px,transparent 1px);background-size:46px 46px;mask-image:linear-gradient(180deg,rgba(255,255,255,.85),rgba(255,255,255,.25));}
.hero-visual .map-sheen{position:absolute;inset:-10% -5% auto auto;width:88%;height:88%;background:radial-gradient(circle at 50% 45%,rgba(63,122,173,.15),transparent 34%);filter:blur(6px);animation:drift 10s ease-in-out infinite;}
.flow{position:absolute;height:2px;border-radius:999px;background:linear-gradient(90deg,transparent,rgba(221,230,240,.95),transparent);opacity:.9;transform-origin:left center;animation:flow 3.8s linear infinite;}
.flow.f1{width:170px;left:36px;top:102px;transform:rotate(8deg);animation-delay:0s;}
.flow.f2{width:200px;left:112px;top:176px;transform:rotate(-10deg);animation-delay:1.1s;}
.flow.f3{width:185px;left:48px;top:278px;transform:rotate(11deg);animation-delay:2s;}
.flow.f4{width:155px;left:174px;top:86px;transform:rotate(31deg);animation-delay:.65s;}
.flow.f5{width:175px;left:198px;top:228px;transform:rotate(-24deg);animation-delay:1.8s;}
.node{position:absolute;width:14px;height:14px;border-radius:50%;background:#dde6f0;box-shadow:0 0 0 0 rgba(177,200,228,.85);animation:pulse 2.8s infinite;}
.node.n1{left:52px;top:96px;animation-delay:.2s;}
.node.n2{left:212px;top:150px;animation-delay:.7s;}
.node.n3{left:115px;top:262px;animation-delay:1.2s;}
.node.n4{left:303px;top:206px;animation-delay:1.7s;}
.node.n5{left:248px;top:321px;animation-delay:2.2s;}
.node-label{position:absolute;font-size:.70rem;letter-spacing:.06em;color:#aac2e0;text-transform:uppercase;}
.node-label.l1{left:72px;top:84px;} .node-label.l2{left:230px;top:138px;} .node-label.l3{left:135px;top:250px;} .node-label.l4{left:324px;top:194px;}
.energy-card{position:absolute;padding:.7rem .85rem;border:1px solid rgba(177,200,228,.16);border-radius:12px;background:rgba(10,19,27,.88);backdrop-filter:blur(7px);box-shadow:0 10px 32px rgba(0,0,0,.22);animation:floaty 6.2s ease-in-out infinite;}
.energy-card strong{display:block;font-size:.83rem;color:#eef1f5;letter-spacing:.01em;}
.energy-card span{display:block;font-size:.72rem;color:#82add2;margin-top:4px;line-height:1.45;}
.energy-card.c1{right:18px;top:24px;animation-delay:0s;} .energy-card.c2{right:28px;top:145px;animation-delay:1.4s;} .energy-card.c3{right:38px;bottom:32px;animation-delay:2.5s;}
.turbine{position:absolute;left:52%;bottom:38px;width:155px;height:310px;transform:translateX(-50%);}
.turbine .mast{position:absolute;left:50%;bottom:0;width:10px;height:196px;border-radius:10px;background:linear-gradient(180deg,#d1dfef,#81acd1);transform:translateX(-50%);box-shadow:0 0 28px rgba(221,230,240,.09);}
.turbine .hub{position:absolute;left:50%;bottom:182px;width:18px;height:18px;border-radius:50%;background:#e9eff6;transform:translateX(-50%);z-index:3;box-shadow:0 0 18px rgba(221,230,240,.55);}
.turbine .rotor{position:absolute;left:50%;bottom:191px;width:0;height:0;transform:translateX(-50%);animation:spin 7s linear infinite;transform-origin:center center;z-index:2;}
.turbine .blade{position:absolute;left:-4px;top:-84px;width:8px;height:92px;border-radius:999px;background:linear-gradient(180deg,#eef3f8,#729acc);transform-origin:50% 84px;box-shadow:0 0 12px rgba(221,230,240,.22);}
.turbine .blade.b2{transform:rotate(120deg);}
.turbine .blade.b3{transform:rotate(240deg);}
.turbine .baseglow{position:absolute;left:50%;bottom:10px;width:178px;height:28px;transform:translateX(-50%);background:radial-gradient(circle,rgba(177,200,228,.24),transparent 65%);filter:blur(4px);}
.orbit{position:absolute;border:1px solid rgba(177,200,228,.12);border-radius:50%;}
.orbit.o1{width:270px;height:270px;left:104px;top:88px;animation:rotateSlow 18s linear infinite;}
.orbit.o2{width:336px;height:336px;left:72px;top:55px;animation:rotateSlow 25s linear infinite reverse;}
.orbit-dot{position:absolute;width:8px;height:8px;border-radius:50%;background:#b1c8e4;top:18px;left:48%;box-shadow:0 0 14px rgba(221,230,240,.55);}
.visual-tag{position:absolute;left:22px;bottom:18px;font-size:.72rem;letter-spacing:.14em;color:#95b4d9;text-transform:uppercase;}

@keyframes spin {from{transform:translateX(-50%) rotate(0deg)} to{transform:translateX(-50%) rotate(360deg)}}
@keyframes pulse {0%{box-shadow:0 0 0 0 rgba(177,200,228,.55)} 70%{box-shadow:0 0 0 15px rgba(177,200,228,0)} 100%{box-shadow:0 0 0 0 rgba(177,200,228,0)}}
@keyframes flow {0%{opacity:0;transform:translateX(-18px) scaleX(.7)} 25%{opacity:.92;} 75%{opacity:.92;} 100%{opacity:0;transform:translateX(26px) scaleX(1.02)}}
@keyframes floaty {0%,100%{transform:translateY(0px)} 50%{transform:translateY(-8px)}}
@keyframes drift {0%,100%{transform:translateY(0) translateX(0)} 50%{transform:translateY(10px) translateX(-10px)}}
@keyframes rotateSlow {from{transform:rotate(0deg)} to{transform:rotate(360deg)}}

@media (max-width: 1080px){
  .hero-grid{grid-template-columns:1fr;}
  .hero-visual{height:360px;}
  .portal-hero{min-height:unset;}
}
@media (max-width: 720px){
  .portal-hero .hero-title{font-size:clamp(2.4rem,8vw,4.2rem)}
  .hero-visual{height:320px;}
  .energy-card{display:none;}
  .turbine{left:58%;transform:translateX(-58%) scale(.87);transform-origin:bottom center;}
}
/* KINETIC v2: restrained introduction and spacious three-area workspace */
.intro-mark{font-size:1.65rem;margin:1rem 0 .05rem;}
.kinetic-hero{display:grid;grid-template-columns:minmax(0,1.16fr) minmax(290px,.84fr);align-items:center;gap:3rem;margin-top:1.6rem;min-height:430px;padding:clamp(2.1rem,4.8vw,4.6rem);background:linear-gradient(120deg,#0f1a24,#081119);border:1px solid #2a4359;border-radius:22px;overflow:hidden;position:relative;isolation:isolate;}
.kinetic-copy{position:relative;z-index:2;min-width:0;}
.kinetic-copy .portal-eyebrow{font-size:.70rem;letter-spacing:.13em;}
.kinetic-headline{font:800 clamp(2.65rem,4.55vw,4.85rem)/1.10 Manrope,sans-serif;letter-spacing:-.06em;margin:1.4rem 0 1.25rem;max-width:750px;color:#f1f4f7;overflow-wrap:normal;}
.kinetic-headline em{font-style:normal;color:#b1c8e4;}
.kinetic-copy p{font-size:1.06rem;line-height:1.8;color:#a1bcdd;max-width:510px;}
.kinetic-visual{height:320px;width:100%;max-width:400px;min-width:0;position:relative;justify-self:center;overflow:hidden;isolation:isolate;background:radial-gradient(circle at 50% 49%,rgba(81,131,192,.12),transparent 62%);}
.kinetic-glow{position:absolute;inset:14%;border-radius:50%;background:radial-gradient(circle,rgba(93,140,197,.13),transparent 70%);filter:blur(14px);}
.kinetic-ring{position:absolute;border:1px solid rgba(170,194,224,.22);border-radius:50%;left:50%;top:49%;transform:translate(-50%,-50%);}
.kinetic-ring.ring-one{width:202px;height:202px;}.kinetic-ring.ring-two{width:280px;height:280px;border-color:rgba(170,194,224,.09);}
.kinetic-tower{position:absolute;left:50%;top:46%;width:8px;height:171px;background:linear-gradient(#dbe3ec,#5891c3);transform:translateX(-50%);border-radius:6px 6px 2px 2px;z-index:2;}
.kinetic-rotor{position:absolute;left:50%;top:46%;height:0;width:0;animation:kinetic-spin 10s linear infinite;z-index:3;}
.kinetic-rotor i{position:absolute;display:block;left:-4px;bottom:-4px;height:99px;width:8px;background:linear-gradient(#fcfcfd,#91b1d8);border-radius:100% 100% 45% 45%;transform-origin:4px calc(100% - 4px);box-shadow:0 0 14px rgba(192,216,246,.10);}
.kinetic-rotor i:nth-child(2){transform:rotate(120deg);}.kinetic-rotor i:nth-child(3){transform:rotate(240deg);}
.kinetic-hub{position:absolute;left:50%;top:46%;width:17px;height:17px;transform:translate(-50%,-50%);border-radius:50%;background:#eff3f8;box-shadow:0 0 16px #a4bfe1;z-index:4;}
.kinetic-trace{position:absolute;left:9%;height:1px;width:80%;background:linear-gradient(90deg,transparent,rgba(177,200,228,.42),transparent);z-index:1;}
.trace-one{top:36%;transform:rotate(-18deg)}.trace-two{top:69%;transform:rotate(22deg)}
.kinetic-dot{position:absolute;width:8px;height:8px;border-radius:50%;background:#a3c0e3;box-shadow:0 0 0 0 rgba(177,200,228,.43);animation:kinetic-pulse 4s ease-out infinite;}
.dot-one{left:13%;top:30%}.dot-two{right:16%;top:23%;animation-delay:1.4s}.dot-three{right:12%;bottom:18%;animation-delay:2.5s}
@keyframes kinetic-spin{to{transform:rotate(360deg)}}
@keyframes kinetic-pulse{0%{box-shadow:0 0 0 0 rgba(177,200,228,.35)}70%{box-shadow:0 0 0 12px rgba(177,200,228,0)}100%{box-shadow:0 0 0 0 rgba(177,200,228,0)}}
.area-card{padding:1.85rem 1.55rem;min-height:255px;background:linear-gradient(145deg,#15222d,#101a23);border:1px solid #263c50;border-radius:17px;display:flex;flex-direction:column;gap:.95rem;margin-top:1.1rem;}
.area-card h3{font:700 clamp(1.2rem,1.7vw,1.55rem)/1.35 Manrope,sans-serif;margin:0;color:#f1f4f8;letter-spacing:-.03em;}
.area-card p{color:#9ab7da;line-height:1.7;font-size:.95rem;margin:0;}
.kinetic-table-scroll{overflow-x:auto;border:1px solid #273e53;border-radius:14px;background:#101b25;margin:.65rem 0 1.1rem;}
.kinetic-table{border-collapse:collapse;width:100%;min-width:650px;font-size:.88rem;color:#e9eff6;}
.kinetic-table th{text-align:left;color:#9fbadc;background:#182836;letter-spacing:.045em;font-size:.73rem;padding:15px 17px;font-weight:700;white-space:nowrap;}
.kinetic-table td{border-top:1px solid #233749;padding:16px 17px;line-height:1.55;vertical-align:top;}
.kinetic-table tbody tr:nth-child(even){background:#13202c;}
.kinetic-table tbody tr:hover{background:#1d2e3d;}
[data-testid="stDataFrame"]{background:#121f2a!important;}
[data-testid="stDataFrame"] canvas{border-radius:9px;}
[data-testid="stMarkdownContainer"] p{line-height:1.65;}
[data-testid="stPlotlyChart"]{padding:.25rem 0 .6rem;}
[data-testid="stMetric"]{min-height:134px;}
[data-testid="stMetricLabel"] p{font-size:.81rem!important;line-height:1.45!important;}
.stButton>button{min-height:2.7rem;}
@media(max-width:1040px){.kinetic-hero{grid-template-columns:minmax(0,1fr) minmax(250px,.72fr);gap:1.25rem;padding:2.3rem}.kinetic-headline{font-size:clamp(2.2rem,4vw,3.65rem)}}
@media(max-width:780px){.kinetic-hero{grid-template-columns:1fr;gap:1rem;padding:2rem 1.5rem}.kinetic-visual{height:265px;max-width:315px}.kinetic-headline{font-size:clamp(2.3rem,7vw,3.5rem)}.area-card{min-height:170px}}
@media(prefers-reduced-motion:reduce){.kinetic-rotor,.kinetic-dot{animation:none!important}}
/* KINETIC v3 — editorial layout, dark form controls, spacious navigation */
:root {--kin-bg:#060f16;--kin-pine:#0f1d2a;--kin-moss:#162838;--kin-fern:#2a425f;--kin-sage:#a2bdde;--kin-text:#f1f4f8;--kin-muted:#aac3e1;}
.stApp{background:radial-gradient(circle at 80% -5%,rgba(47,77,114,.22),transparent 35%),linear-gradient(180deg,#0a131a,#09121a 68%,#0a1219)!important;color:#eff3f7!important;}
.main .block-container{max-width:1380px!important;padding-top:2rem!important;padding-bottom:5rem!important;}
[data-testid="stVerticalBlock"]{gap:1.0rem!important;}
[data-testid="stMarkdownContainer"] h2,[data-testid="stMarkdownContainer"] h3,[data-testid="stMarkdownContainer"] h4{color:#eef3f8!important;}
[data-testid="stMarkdownContainer"] p,[data-testid="stMarkdownContainer"] li{color:#c6d7eb;line-height:1.7;}
[data-testid="stCaptionContainer"] p{color:#a5bfdf!important;}
[data-testid="stMarkdownContainer"] strong{color:#ecf1f7;}
[data-testid="stMetric"]{background:linear-gradient(145deg,#152635,#0f1b25)!important;border-color:#2c435f!important;border-radius:17px!important;}
[data-testid="stMetricLabel"] p{color:#b7cce5!important;}
[data-testid="stMetricValue"]{color:#ebf0f7!important;font-size:1.85rem!important;}
[data-testid="stExpander"]{background:#101d28!important;border-color:#294258!important;border-radius:13px!important;}
[data-testid="stExpander"] summary{color:#edf2f7!important;font-weight:600!important;}
[data-testid="stForm"]{background:#101d28!important;border:1px solid #2a405a!important;border-radius:15px!important;padding:1.1rem!important;}
/* Inputs, dropdown lists, text boxes and date controls have consistent dark surfaces. */
[data-testid="stTextInput"] input,[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,[data-testid="stDateInput"] input,
[data-testid="stFileUploader"] section,[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea{
  color:#f4f7fa!important;background:#162431!important;caret-color:#c2d5ed!important;
  border-color:#2e4663!important;
}
[data-baseweb="input"],[data-baseweb="textarea"],[data-baseweb="select"] > div,
[data-testid="stDateInput"] [data-baseweb="input"]{
  background:#162431!important;color:#eef2f7!important;border-color:#2e4562!important;
  border-radius:9px!important;
}
[data-baseweb="select"] *{color:#edf2f7!important;}
[data-baseweb="popover"] [role="listbox"],[data-baseweb="menu"],[data-baseweb="popover"] ul,
[role="listbox"]{background:#142330!important;color:#eef2f7!important;}
[role="option"]{background:#142330!important;color:#eef2f7!important;}
[role="option"]:hover,[role="option"][aria-selected="true"]{background:#28405d!important;}
[data-testid="stSelectbox"] label p,[data-testid="stTextInput"] label p,
[data-testid="stNumberInput"] label p,[data-testid="stTextArea"] label p,
[data-testid="stDateInput"] label p,[data-testid="stSlider"] label p{
 color:#e0e7ef!important;font-weight:600!important;
}
[data-testid="stRadio"] label p,[data-testid="stCheckbox"] label p{color:#ecf1f7!important;}
[data-testid="stAlert"]{background:#1a2936!important;color:#f0f3f7!important;border:1px solid #334d6d!important;}
[data-testid="stAlert"] p{color:#e6ecf4!important;}
.stButton>button[kind="secondary"],.stDownloadButton>button{
 background:linear-gradient(135deg,#192d3e,#12202d)!important;
 border:1px solid #3c5a7f!important;color:#f0f4f8!important;
 border-radius:10px!important;min-height:3rem!important;
}
.stButton>button[kind="secondary"]:hover,.stDownloadButton>button:hover{
 background:#243851!important;color:#f7f9fc!important;border-color:#81a5d2!important;
}
.stButton>button[kind="primary"]{background:linear-gradient(135deg,#2b5282,#72a3de)!important;color:#f9fafc!important;border-color:#75a4de!important;border-radius:14px!important;min-height:3.35rem!important;font-weight:800!important;font-size:1.01rem!important;letter-spacing:.01em;box-shadow:0 10px 28px rgba(61,113,177,.22)!important;} 
.stButton>button[kind="primary"]:hover{background:linear-gradient(135deg,#35649e,#92b8e6)!important;color:#ffffff!important;border-color:#9bbfea!important;transform:translateY(-1px);} 
.stButton>button:disabled{background:#263d5a!important;color:#edf2f8!important;opacity:1!important;border-color:#779ece!important;cursor:default!important;}
.stButton>button:focus-visible,a:focus-visible{outline:2px solid #cadcf1!important;outline-offset:3px;}

/* Hero stays legible even at laptop widths: animation is confined to its own column. */
.kinetic-brand{font-family:Manrope,sans-serif;font-weight:800;font-size:clamp(4rem,8.5vw,7.8rem);line-height:1.01;letter-spacing:.13em;color:#f4f7fa;margin:.55rem 0 .35rem;text-shadow:0 0 18px rgba(167,199,239,.08);} 
.kinetic-brand span{color:#bed8f7;} 
.kinetic-brand.compact{font-size:clamp(2.2rem,4vw,3.5rem);margin-top:.3rem;}
.kinetic-brand-subtitle{font-size:.78rem;font-weight:800;color:#cadaee;letter-spacing:.22em;margin:.55rem 0 1.15rem;} 
.welcome-stage{display:grid;grid-template-columns:minmax(0,1.02fr) minmax(340px,.98fr);gap:clamp(1.2rem,4vw,4.3rem);align-items:center;background:radial-gradient(circle at 75% 35%,rgba(46,77,115,.17),transparent 45%),linear-gradient(121deg,#12202d 0%,#061018 100%);border:1px solid #2f4765;border-radius:25px;padding:clamp(1.7rem,4.5vw,4.5rem);min-height:470px;margin:1.3rem 0 1.8rem;overflow:hidden;isolation:isolate;}
.welcome-copy{min-width:0;position:relative;z-index:2;}
.welcome-copy .portal-eyebrow{color:#c3d6ee;letter-spacing:.16em;font-size:.76rem;} 
.welcome-headline{font:800 clamp(3.2rem,5.9vw,5.8rem)/1.03 Manrope,sans-serif;letter-spacing:-.07em;color:#f4f7fa;margin:1.35rem 0 1.1rem;text-wrap:balance;} 
.welcome-headline em{font-style:normal;color:#bdd6f5;} 
.welcome-copy p{max-width:520px;font-size:1.14rem;line-height:1.82;color:#d0ddee;} 
.constellation{height:410px;width:100%;max-width:620px;margin:0 auto;min-width:0;position:relative;isolation:isolate;overflow:hidden;} 
.constellation:before{content:"";position:absolute;inset:3%;border-radius:32px;background:radial-gradient(circle at 28% 28%,rgba(122,171,232,.22),transparent 26%),radial-gradient(circle at 74% 34%,rgba(46,98,161,.18),transparent 26%),radial-gradient(circle at 50% 68%,rgba(178,209,246,.14),transparent 30%);filter:blur(8px);z-index:-1;} 
.constellation svg{display:block;width:100%;height:100%;overflow:visible;}
.mesh-orbit circle{fill:none;stroke:rgba(118,157,205,.13);stroke-width:1;stroke-dasharray:3 8;}
.mesh-lines line{stroke:rgba(126,163,209,.43);stroke-width:1.4;stroke-dasharray:4 7;animation:kinetic-dash 10s linear infinite;}
.mesh-nodes .mesh-node{fill:#aec9ea;stroke:#14283a;stroke-width:3;filter:drop-shadow(0 0 5px rgba(149,186,232,.7));animation:kinetic-node 4s ease-in-out infinite;transform-origin:center;transform-box:fill-box;}
.mesh-nodes .mesh-node.core{fill:#ebf0f7;stroke:#27466d;stroke-width:4;}
.mesh-nodes .mesh-node.small{fill:#5486c2;}
.mesh-particle{fill:#e5ecf4;filter:drop-shadow(0 0 5px #a6c7f0);}
.mesh-label{font-family:Manrope,sans-serif;fill:#b8cce5;font-weight:600;font-size:12px;}
.mesh-core-label{font-family:Manrope,sans-serif;fill:#eff3f8;font-weight:800;font-size:13px;letter-spacing:3px;}
.visual-caption{position:absolute;bottom:2px;left:0;right:0;text-align:center;color:#b5cce8;letter-spacing:.12em;font-size:.66rem;font-weight:800;} 
.live-dot{display:inline-block;vertical-align:middle;background:#9fbde1;width:6px;height:6px;border-radius:50%;margin-right:7px;box-shadow:0 0 10px #8eb1dc;}
@keyframes kinetic-dash{to{stroke-dashoffset:-100;}}
@keyframes kinetic-node{0%,100%{opacity:.8;transform:scale(.95);}50%{opacity:1;transform:scale(1.1);}}

/* Explore cards: three harmonious shades of green, explicit concept then title */
.area-card{position:relative;min-height:290px;padding:2.0rem 1.7rem;border-radius:20px;border:1px solid #365172;overflow:hidden;margin-top:1rem;gap:1rem;}
.area-card.pine{background:linear-gradient(145deg,#15293a,#0d1a26)!important;}
.area-card.moss{background:linear-gradient(145deg,#20374c,#11202e)!important;}
.area-card.sage{background:linear-gradient(145deg,#2c435f,#182937)!important;}
.area-card:before{content:"";position:absolute;right:-42px;top:-42px;width:180px;height:180px;border:1px solid rgba(189,213,243,.13);border-radius:50%;box-shadow:0 0 0 35px rgba(148,179,217,.035),0 0 0 80px rgba(148,179,217,.025);}
.area-card .area-number{color:#b6cbe4;font-size:.70rem;font-weight:700;letter-spacing:.12em;line-height:1.6;position:relative;z-index:1;}
.area-card h3{font:800 clamp(1.22rem,1.7vw,1.5rem)/1.3 Manrope,sans-serif;color:#f4f7fa!important;position:relative;z-index:1;margin:0;}
.area-card p{font-size:.92rem;line-height:1.75;color:#c8d8eb!important;position:relative;z-index:1;}
.area-bottom-mark{position:absolute;bottom:12px;right:22px;color:#b9cde6;font-size:1.4rem;opacity:.6;}
.section-divider-large{margin:3.3rem 0 2rem;height:1px;background:linear-gradient(90deg,#356094,rgba(134,169,211,.07));}
.feature-heading{display:flex;justify-content:space-between;gap:2rem;align-items:center;margin:0 0 1rem;}
.feature-heading h3{font:800 clamp(1.5rem,2.4vw,2.25rem) Manrope,sans-serif;letter-spacing:-.04em;color:#f1f4f8;margin:.6rem 0 .4rem;}
.feature-heading p{color:#afc6e2;font-size:.95rem;max-width:640px;line-height:1.7;margin:0;}
.feature-pill{font-size:.67rem;letter-spacing:.12em;border:1px solid #366196;background:#1f3147;color:#cbdbee;padding:9px 13px;border-radius:22px;white-space:nowrap;}
/* Navigation and step-by-step narrative */
.nav-area-name{font-size:.8rem;font-weight:800;letter-spacing:.12em;color:#b2c8e3;padding:0 .2rem;}
.nav-area-name span{color:#6893c8;font-size:.68rem;font-weight:600;}
.navigation-divider{margin:1.2rem 0 1.55rem;border-bottom:1px solid #2b455c;}
.step-heading{display:flex;align-items:flex-start;gap:1rem;padding:1.1rem 0 .65rem;margin:1.45rem 0 .7rem;border-top:1px solid #2c425d;}
.step-index{flex:0 0 auto;color:#c4d6eb;background:#1a2c41;border:1px solid #365274;border-radius:11px;font:800 1rem Manrope,sans-serif;padding:.7rem .75rem;line-height:1;}
.step-copy h3{font:800 clamp(1.18rem,2.1vw,1.45rem)/1.4 Manrope,sans-serif;color:#eff3f8;margin:0;letter-spacing:-.025em;}
.step-copy p{font-size:.93rem;color:#a7c0df;line-height:1.7;margin:.4rem 0 0;}
.brief-note{padding:1.35rem 1.4rem;border-radius:15px;border:1px solid #375376;min-height:155px;background:#142335;margin:.6rem 0 1.2rem;}
.brief-note.pine{background:linear-gradient(145deg,#18293e,#101d29);}
.brief-note.moss{background:linear-gradient(145deg,#1e3346,#152330);}
.brief-note.sage{background:linear-gradient(145deg,#263a52,#1a2b39);}
.brief-note.gold{background:linear-gradient(145deg,#1f2d43,#182232);border-color:#364f74;}
.brief-note-label{font-size:.68rem;font-weight:800;letter-spacing:.14em;color:#c6d9f0;line-height:1.5;}
.brief-note p{margin:.7rem 0 0;color:#e2e8f0!important;line-height:1.7;font-size:.91rem;}
/* Read-only tables use real HTML, keeping them truly dark across browsers */
.kinetic-table-scroll{border:1px solid #365172!important;background:#0f1b26!important;border-radius:14px!important;margin:.9rem 0 1.6rem!important;overflow-x:auto!important;}
.kinetic-table{font-family:'DM Sans',sans-serif;min-width:650px;color:#eaeff6!important;font-size:.85rem!important;}
.kinetic-table thead th{background:#1f3148!important;color:#e1e8f1!important;padding:18px!important;font-size:.69rem!important;text-transform:uppercase;letter-spacing:.07em!important;}
.kinetic-table td{background:#101c2b;color:#f0f4f8;border-color:#25384f!important;padding:17px 18px!important;line-height:1.6!important;}
.kinetic-table tbody tr:nth-child(even) td{background:#162538!important;}
.kinetic-table tbody tr:hover td{background:#23374f!important;}
.kinetic-table td.cell-emphasis{font-weight:800;color:#bad2f0!important;}
/* Market signal cards */
.content-label{color:#a8c1df!important;letter-spacing:.09em;font-size:.72rem;margin:1rem 0;}
.signal-card{border:1px solid #344e6d;background:linear-gradient(135deg,#182b3c,#101d28);padding:clamp(1.25rem,2.5vw,2rem);border-radius:17px;margin:1.8rem 0 .5rem;}
.signal-top{display:flex;align-items:center;gap:.75rem;flex-wrap:wrap;}
.signal-number{color:#dce5f0;font:800 1rem Manrope,sans-serif;}
.signal-sector{padding:6px 11px;background:#2b4462;color:#e6ecf4;border-radius:999px;font-size:.70rem;font-weight:700;}
.signal-date{margin-left:auto;font-size:.75rem;color:#aec5e2;}
.signal-card h3{font:800 clamp(1.2rem,2vw,1.5rem)/1.35 Manrope,sans-serif;color:#f3f6fa!important;letter-spacing:-.028em;margin:1.2rem 0 1.45rem;}
.signal-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;align-items:stretch;}
.signal-pane{padding:1.1rem 1rem;border-radius:12px;min-height:170px;}
.signal-pane.fact{background:#15283f;}.signal-pane.meaning{background:#203855;}.signal-pane.question{background:#2e4561;}
.signal-pane h4{font-size:.78rem;font-weight:800;letter-spacing:.035em;color:#e0e8f2!important;margin:0 0 .6rem;}
.signal-pane p{color:#dfe6ee!important;font-size:.85rem;line-height:1.67;margin:0;}
.signal-source{margin:1.2rem 0 0;font-size:.74rem;color:#87aad4;letter-spacing:.035em;line-height:1.65;}
.signal-source a{color:#cfe1f6!important;font-weight:600;}
/* Export preview is a document, not an edit box */
.brief-preview{background:linear-gradient(135deg,#17273b,#101e2a)!important;border:1px solid #395679;border-radius:14px;padding:1.55rem 1.7rem;max-height:460px;overflow-y:auto;margin:.8rem 0 1.4rem;}
.brief-preview pre{font:500 .86rem/1.82 ui-monospace,Menlo,Consolas,monospace;color:#e7edf5!important;white-space:pre-wrap;overflow-wrap:anywhere;margin:0;}
.main-intro{margin:0 0 1.5rem;}
.main-intro .page-title{font-size:clamp(1.85rem,3.7vw,2.8rem);margin:.45rem 0 .9rem;}
.main-intro .page-desc{max-width:850px;color:#b6cbe5;font-size:1rem;line-height:1.8;}
.glass-card{min-height:168px!important;border-color:#304866!important;border-radius:15px!important;background:linear-gradient(145deg,#162a3b,#0f1c28)!important;}
.glass-card .card-value{overflow-wrap:anywhere;line-height:1.34;font-size:1.13rem;}
[data-testid="stPlotlyChart"]{background:linear-gradient(145deg,#101d28,#0c1822);border:1px solid #2b415c;border-radius:15px;padding:.8rem!important;margin:0 0 1.1rem;}
@media(max-width:1100px){.welcome-stage{grid-template-columns:minmax(0,1fr) minmax(290px,.9fr);gap:1rem;padding:2rem;}.welcome-headline{font-size:clamp(2.7rem,4.9vw,4.4rem);}.constellation{height:340px;}}
@media(max-width:850px){.signal-grid{grid-template-columns:1fr;}.signal-pane{min-height:unset;}.area-card{min-height:230px;}}
@media(max-width:760px){.welcome-stage{grid-template-columns:1fr;padding:1.7rem;gap:0;}.kinetic-brand{font-size:clamp(3rem,12vw,4.8rem);letter-spacing:.07em;}.kinetic-brand-subtitle{font-size:.62rem;letter-spacing:.12em;}.welcome-headline{font-size:clamp(2.55rem,9vw,4.2rem);}.constellation{height:315px;max-width:470px;}.feature-pill{display:none;}.brief-note{min-height:unset;}}
@media(prefers-reduced-motion:reduce){.mesh-lines line,.mesh-nodes .mesh-node{animation:none!important;}.mesh-pulses{display:none!important;}}


.check-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:1.1rem 0 1.7rem;}
.check-card{background:linear-gradient(135deg,#17293e,#101f2c);border:1px solid #375274;border-radius:13px;padding:1.3rem;}
.check-card h4{font:800 .88rem/1.5 Manrope,sans-serif;color:#e0e8f2;margin:0 0 .5rem;}
.check-card p{font-size:.86rem;line-height:1.65;color:#d1deee;margin:0;}
@media(max-width:780px){.check-grid{grid-template-columns:1fr;}}

.area-card{box-sizing:border-box;min-height:275px;}
.brief-note.compact{min-height:0;padding:1.1rem 1.4rem;margin-bottom:1.1rem;}
.brief-note.compact p{margin-top:.35rem;}
.signal-pane{min-height:145px;}

/* DEPLOYMENT-HARDENED WIDGET THEME (v4).
   Native .streamlit/config.toml does the primary work. The rules below catch
   alternate BaseWeb/popover structure across hosted Streamlit versions. */
html,body,[data-testid="stAppViewContainer"],.stApp{color-scheme:dark!important;}
[data-testid="stAppViewContainer"]{background:#081119!important;}
[data-testid="stSidebar"]{background:#0c1925!important;}
[data-testid="stSelectbox"] [data-baseweb="select"],
[data-testid="stMultiSelect"] [data-baseweb="select"],
[data-baseweb="select"] > div,
[data-baseweb="select"] [role="combobox"],
[data-testid="stTextInput"] [data-baseweb="base-input"],
[data-testid="stTextArea"] [data-baseweb="textarea"],
[data-testid="stNumberInput"] [data-baseweb="base-input"],
[data-testid="stDateInput"] [data-baseweb="base-input"],
[data-baseweb="input-container"],
[data-baseweb="base-input"]{
 background-color:#152737!important;color:#edf2f8!important;
 border-color:#365274!important;box-shadow:none!important;
}
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,
[data-testid="stDateInput"] input,
[data-testid="stSelectbox"] input,
[data-baseweb="input"] input,
[data-baseweb="textarea"] textarea,
textarea,input[type="text"],input[type="number"],input[type="date"]{
 background-color:#152737!important;color:#edf2f8!important;
 -webkit-text-fill-color:#edf2f8!important;caret-color:#c7dcf5!important;
}
input::placeholder,textarea::placeholder{color:#99b6da!important;opacity:1!important;}
/* BaseWeb renders some menus outside the selectbox element in a portal. */
[data-baseweb="popover"],
[data-baseweb="popover"] > div,
[data-baseweb="popover"] [role="listbox"],
[data-baseweb="menu"],
[data-baseweb="menu"] ul,
[role="listbox"],
ul[role="listbox"] {
  background:#132534!important;
  color:#edf2f8!important;
  border-color:#3c5b81!important;
}
[data-baseweb="popover"] li,
[data-baseweb="popover"] [role="option"],
[role="listbox"] [role="option"],
li[role="option"] {
  color:#edf2f8!important;
  background:#132534!important;
  -webkit-text-fill-color:#edf2f8!important;
}
[data-baseweb="popover"] li:hover,
[role="option"][aria-selected="true"],
[role="option"][data-highlighted="true"],
[role="option"]:hover {background:#2a4362!important;color:#ffffff!important;}
[data-baseweb="select"] svg,[data-baseweb="input"] svg{fill:#c3d5eb!important;color:#c3d5eb!important;}
[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stSelectbox"] label,
[data-testid="stTextInput"] label,
[data-testid="stTextArea"] label,
[data-testid="stDateInput"] label{
 color:#e0e8f1!important;
}
/* Secondary native controls, if a hosted frontend renders them separately. */
[data-baseweb="calendar"],
[data-baseweb="calendar"] > div,
[data-baseweb="datepicker"],
[data-baseweb="timepicker"],
[data-baseweb="file-uploader"],
[data-testid="stFileUploader"] section,
[data-testid="stFileUploaderDropzone"]{
 background-color:#152737!important;color:#f0f4f9!important;border-color:#365274!important;
}
[data-baseweb="calendar"] button,
[data-baseweb="calendar"] span,
[data-baseweb="calendar"] div,
[data-testid="stFileUploader"] *{
 color:#e7edf5!important;
}
/* Welcome: side-by-side Streamlit columns rather than SVG inside Markdown. */
.welcome-headline{font-family:Manrope,sans-serif!important;font-size:clamp(3rem,5.4vw,5.25rem)!important;font-weight:800!important;letter-spacing:-.058em!important;line-height:1.08!important;color:#f2f5f9!important;margin:1rem 0 .95rem!important;} 
.welcome-headline em{font-style:normal;color:#cadff8;} 
.welcome-introduction{color:#cedcee!important;font-size:1.14rem!important;line-height:1.86!important;max-width:520px;} 
[data-testid="stImage"] img{border-radius:20px;max-width:100%;height:auto;}
@media(max-width:820px){.welcome-headline{font-size:clamp(2.35rem,7.5vw,3.9rem)!important;}}

.cta-kicker{margin:.1rem 0 .55rem;text-align:center;color:#dbe4f0;font-size:.72rem;font-weight:800;letter-spacing:.2em;}

/* KINETIC v6 — restrained editorial finish. Scoped to the welcome and entry CTA. */
.kinetic-brand:not(.compact){
  font-size:clamp(4.0rem,8.1vw,7.4rem)!important;
  font-weight:800!important;
  letter-spacing:.115em!important;
  line-height:1.02!important;
  margin:.55rem 0 .35rem!important;
  text-shadow:0 2px 30px rgba(137,182,237,.09);
}
.kinetic-brand-subtitle{
  font-size:clamp(.66rem,.85vw,.81rem)!important;
  font-weight:800!important;
  letter-spacing:.185em!important;
  line-height:1.65!important;
  color:#c1d6f0!important;
  margin-bottom:1.35rem!important;
}
.welcome-headline{
  font-family:Manrope,'DM Sans',sans-serif!important;
  font-size:clamp(2.5rem,4.2vw,4.35rem)!important;
  line-height:1.16!important;
  font-weight:800!important;
  color:#f7f9fc!important;
  letter-spacing:-.057em!important;
  margin:1.05rem 0 1.25rem!important;
  text-wrap:balance;
}
.welcome-headline em{color:#b6d1f2!important;font-style:normal!important;}
.welcome-introduction{
  font-size:1.065rem!important;
  line-height:1.85!important;
  max-width:510px!important;
  color:#ccdbed!important;
}
.cta-kicker{
  color:#c4d6eb!important;
  font-size:.70rem!important;
  line-height:1.5!important;
  font-weight:800!important;
  letter-spacing:.205em!important;
  margin:0 0 .65rem!important;
  text-align:center!important;
}
/* Streamlit renders button text in p/span elements, so style descendants explicitly. */
div[class*="st-key-enter_kinetic"] button{
  background:linear-gradient(105deg,#b0cbec 0%,#c6dbf4 50%,#e6ecf4 100%)!important;
  border:1px solid #e6ecf4!important;
  color:#0f2335!important;
  border-radius:13px!important;
  min-height:3.85rem!important;
  box-shadow:0 11px 34px rgba(77,139,214,.26), inset 0 1px 0 rgba(255,255,255,.56)!important;
  font-weight:800!important;
  transition:transform .16s ease,box-shadow .16s ease,filter .16s ease!important;
}
div[class*="st-key-enter_kinetic"] button *{
  color:#0f2335!important;
  -webkit-text-fill-color:#0f2335!important;
  font-size:1.08rem!important;
  font-weight:800!important;
  letter-spacing:.02em!important;
}
div[class*="st-key-enter_kinetic"] button:hover{
  background:linear-gradient(105deg,#d9e3ef 0%,#eaeff6 55%,#f5f8fb 100%)!important;
  box-shadow:0 15px 38px rgba(73,135,211,.32),inset 0 1px 0 rgba(255,255,255,.65)!important;
  transform:translateY(-2px)!important;
}
div[class*="st-key-enter_kinetic"] button:focus-visible{
  outline:3px solid #eaeff6!important;
  outline-offset:3px!important;
}
[data-testid="stImage"] img{border:1px solid rgba(130,168,214,.24)!important;box-shadow:0 18px 44px rgba(0,0,0,.20)!important;}
@media(max-width:900px){
  .kinetic-brand:not(.compact){font-size:clamp(3rem,10.5vw,5rem)!important;letter-spacing:.065em!important;}
  .welcome-headline{font-size:clamp(2.25rem,4.65vw,3.25rem)!important;}
  .welcome-introduction{font-size:1rem!important;}
}
@media(max-width:600px){
  .kinetic-brand-subtitle{font-size:.65rem!important;letter-spacing:.085em!important;}
  .welcome-headline{font-size:clamp(2.05rem,8.5vw,2.85rem)!important;letter-spacing:-.047em!important;}
  .cta-kicker{font-size:.62rem!important;letter-spacing:.14em!important;}
  div[class*="st-key-enter_kinetic"] button{min-height:3.65rem!important;}
}
@media(prefers-reduced-motion:reduce){
  div[class*="st-key-enter_kinetic"] button{transition:none!important;transform:none!important;}
}


/* KINETIC v7 — final interface polish. Accessible state-specific overrides.
   Streamlit theme controls the base; these rules cover BaseWeb portal and
   expander interaction states which can otherwise flash white on click. */
:root{
  --k-bg:#081119;
  --k-surface:#122433;
  --k-surface-hover:#1f334b;
  --k-surface-active:#273f5d;
  --k-ink:#edf2f8;
  --k-muted:#b0c7e3;
  --k-accent:#b8d2f2;
  --k-border:#365274;
}
::selection{background:#3c5c83;color:#f9fbfd;}

/* Expanders (including Assess Value: Change Building and Optional Comparison).
   These are DETAILS/SUMMARY, not Streamlit selectboxes. */
[data-testid="stExpander"]{
  background:linear-gradient(145deg,#101e2b,#0c1822)!important;
  border:1px solid #334d6d!important;
  border-radius:16px!important;
  overflow:hidden!important;
  box-shadow:0 5px 18px rgba(0,0,0,.10)!important;
  margin:.55rem 0 1.05rem!important;
}
[data-testid="stExpander"] details,
[data-testid="stExpander"] details > summary,
[data-testid="stExpander"] summary,
[data-testid="stExpander"] [data-testid="stExpanderHeader"]{
  background:#132535!important;
  color:#f2f6fa!important;
  -webkit-text-fill-color:#f2f6fa!important;
  border-color:#334d6d!important;
}
[data-testid="stExpander"] details > summary{
  padding:1rem 1.2rem!important;
  min-height:3.25rem!important;
  border-radius:15px!important;
  transition:background-color .16s ease,border-color .16s ease!important;
  font-weight:700!important;
}
[data-testid="stExpander"] details > summary:hover,
[data-testid="stExpander"] details > summary:active,
[data-testid="stExpander"] details > summary:focus,
[data-testid="stExpander"] details > summary:focus-visible,
[data-testid="stExpander"] details > summary[aria-expanded="true"],
[data-testid="stExpander"] details[open] > summary{
  background:#243a55!important;
  color:#ffffff!important;
  -webkit-text-fill-color:#ffffff!important;
}
[data-testid="stExpander"] details > summary:focus-visible{outline:2px solid #b3cded!important;outline-offset:-3px!important;}
[data-testid="stExpander"] details > summary :is(p,span,div,svg),
[data-testid="stExpander"] [data-testid="stExpanderToggleIcon"],
[data-testid="stExpander"] [data-testid="stExpanderHeader"] :is(p,span,div,svg){
  color:#f3f6fa!important;
  fill:currentColor!important;
  -webkit-text-fill-color:#f3f6fa!important;
}
[data-testid="stExpander"] details[open] > div:not(summary){
  background:linear-gradient(160deg,#0f1d29,#0d1923)!important;
  color:#edf2f8!important;
}

/* Dropdowns, open menus, selected/highlighted rows and multiselect chips. */
[data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stSelectbox"] [data-baseweb="select"] > div:hover,
[data-testid="stSelectbox"] [data-baseweb="select"] > div:focus-within,
[data-testid="stMultiSelect"] [data-baseweb="select"] > div,
[data-testid="stMultiSelect"] [data-baseweb="select"] > div:hover,
[data-testid="stMultiSelect"] [data-baseweb="select"] > div:focus-within,
[data-baseweb="select"] [role="combobox"],
[data-baseweb="select"] [role="combobox"]:focus,
[data-baseweb="select"] [aria-expanded="true"]{
  background-color:#15293b!important;
  color:#f1f5f9!important;
  border-color:#4176b6!important;
  -webkit-text-fill-color:#f1f5f9!important;
  box-shadow:none!important;
}
[data-testid="stSelectbox"] [data-baseweb="select"] :is(span,div,p),
[data-testid="stMultiSelect"] [data-baseweb="select"] :is(span,p),
[data-baseweb="select"] [aria-selected="true"] :is(span,div,p){
  color:#f1f5f9!important;
  -webkit-text-fill-color:#f1f5f9!important;
}
[data-baseweb="popover"],
[data-baseweb="popover"] [role="listbox"],
[data-baseweb="popover"] [role="option"],
[data-baseweb="menu"],
[data-baseweb="menu"] [role="option"]{
  background-color:#122433!important;
  color:#f1f5f9!important;
  -webkit-text-fill-color:#f1f5f9!important;
}
[data-baseweb="popover"] [role="option"]:hover,
[data-baseweb="popover"] [role="option"]:focus,
[data-baseweb="popover"] [role="option"][aria-selected="true"],
[data-baseweb="popover"] [role="option"][data-highlighted="true"],
[data-baseweb="menu"] [role="option"]:hover,
[data-baseweb="menu"] li:hover{
  background-color:#294260!important;
  color:#ffffff!important;
  -webkit-text-fill-color:#ffffff!important;
}
[data-baseweb="tag"]{
  background:#29415f!important;
  border:1px solid #366195!important;
  color:#f4f7fb!important;
}
[data-baseweb="tag"] :is(span,svg){color:#f4f7fb!important;fill:currentColor!important;}

/* Numeric and text fields: retain green backgrounds on hover, click and focus. */
[data-testid="stNumberInput"] [data-baseweb="input"],
[data-testid="stTextInput"] [data-baseweb="input"],
[data-testid="stTextArea"] [data-baseweb="textarea"],
[data-testid="stDateInput"] [data-baseweb="input"],
[data-baseweb="base-input"]:focus-within,
[data-baseweb="textarea"]:focus-within{
  background:#15293b!important;
  color:#f1f5f9!important;
  border-color:#6894c9!important;
  box-shadow:none!important;
}
[data-testid="stNumberInput"] button,
[data-testid="stNumberInput"] button:hover,
[data-testid="stNumberInput"] button:focus{
  background:#1e3148!important;
  color:#e9eff6!important;
  border-color:#385477!important;
}
[data-testid="stForm"]{
  background:linear-gradient(145deg,#122433,#0f1c28)!important;
  border:1px solid #324c6b!important;
  border-radius:17px!important;
  padding:1.2rem!important;
}
[data-testid="stWidgetLabel"] :is(p,span),
[data-testid="stExpander"] label :is(p,span){color:#e2e9f1!important;}

/* Cards and key data: stronger hierarchy without visual noise. */
.main .block-container{max-width:1320px;padding-bottom:5rem;}
.main-intro{padding:.3rem 0 .5rem;margin-bottom:1.65rem!important;}
.main-intro .page-title{font-size:clamp(2rem,3.75vw,3rem)!important;line-height:1.18!important;letter-spacing:-.05em!important;}
.main-intro .page-desc{max-width:880px;font-size:1.03rem!important;line-height:1.8!important;}
.portal-eyebrow,.eyebrow{letter-spacing:.13em!important;color:#a9c3e2!important;}
[data-testid="stMetric"]{
  background:linear-gradient(145deg,#15273d 0%,#0f1d29 100%)!important;
  border:1px solid #355071!important;
  border-radius:17px!important;
  min-height:128px!important;
  padding:19px 20px!important;
  box-shadow:0 7px 21px rgba(0,0,0,.11)!important;
}
[data-testid="stMetricLabel"] :is(p,span){color:#b3c9e4!important;line-height:1.55!important;}
[data-testid="stMetricValue"]{color:#f4f7fb!important;letter-spacing:-.04em!important;}
[data-testid="stPlotlyChart"]{
  background:linear-gradient(155deg,#12212f,#0a1722)!important;
  border:1px solid #314967!important;
  border-radius:17px!important;
  padding:1.15rem!important;
  box-shadow:0 8px 22px rgba(0,0,0,.12)!important;
}
.area-card{
  border-color:#38659d!important;
  border-radius:19px!important;
  box-shadow:0 14px 30px rgba(0,0,0,.14)!important;
}
.area-card.pine{background:linear-gradient(150deg,#183146,#0f1d29)!important;}
.area-card.moss{background:linear-gradient(150deg,#243b58,#142232)!important;}
.area-card.sage{background:linear-gradient(150deg,#314a69,#1d2c3f)!important;}
.area-card h3{font-size:clamp(1.3rem,1.9vw,1.64rem)!important;}
.area-card p{line-height:1.78!important;}
.step-heading{gap:1.1rem!important;padding-top:1.4rem!important;margin-top:1.65rem!important;}
.step-index{
  min-width:3.05rem;text-align:center;
  background:linear-gradient(145deg,#264265,#182b42)!important;
  border-color:#3f72b0!important;
  color:#e6edf5!important;
  border-radius:13px!important;
  font-size:1.1rem!important;
}
.signal-number{font-size:1.14rem!important;color:#e9eff6!important;}
.signal-card,.topic-card,.brief-note,.check-card,.glass-card{
  box-shadow:0 8px 25px rgba(0,0,0,.10)!important;
}
.signal-pane.fact{background:linear-gradient(150deg,#182d46,#132637)!important;}
.signal-pane.meaning{background:linear-gradient(150deg,#243e5d,#192d45)!important;}
.signal-pane.question{background:linear-gradient(150deg,#2f4969,#203855)!important;}
.kinetic-table-scroll{box-shadow:0 7px 23px rgba(0,0,0,.13)!important;}
.kinetic-table tbody tr:hover td{background:#273f5c!important;}
.nav-area-name{line-height:1.6;}
.navigation-divider{margin:1.4rem 0 1.8rem!important;}

/* Native buttons retain visible labels, particularly on selected/hovered tabs. */
.stButton > button[kind="primary"] :is(p,span,strong),
.stDownloadButton > button[kind="primary"] :is(p,span,strong){
  color:#091723!important;
  -webkit-text-fill-color:#091723!important;
  font-weight:800!important;
}
.stButton > button[kind="secondary"] :is(p,span,strong),
.stDownloadButton > button[kind="secondary"] :is(p,span,strong){color:#ebf0f6!important;-webkit-text-fill-color:#ebf0f6!important;}
.stButton > button:disabled :is(p,span,strong){color:#ebf0f7!important;-webkit-text-fill-color:#ebf0f7!important;}
.stButton > button,.stDownloadButton > button{transition:background-color .16s ease,border-color .16s ease,box-shadow .16s ease!important;}
.stButton > button:not(:disabled):hover,.stDownloadButton > button:not(:disabled):hover{box-shadow:0 5px 18px rgba(78,132,197,.16)!important;}

@media(max-width:850px){
  .main .block-container{padding-left:1rem;padding-right:1rem;}
  .signal-card{padding:1.25rem!important;}
  .signal-pane{min-height:0!important;}
  .area-card{min-height:245px!important;}
  .kinetic-table th,.kinetic-table td{padding:13px!important;}
}
@media(prefers-reduced-motion:reduce){
 .stButton > button,.stDownloadButton > button,[data-testid="stExpander"] details > summary{transition:none!important;}
}


/* KINETIC v7 — final contrast, interaction and spacing refinement.
   Target the actual deployed Streamlit/BaseWeb structures, including OPEN,
   FOCUSED and SELECTED states (not only the resting controls). */
:root {
  --kin-field:#132637;
  --kin-field-hover:#1a3146;
  --kin-field-active:#273f5d;
  --kin-field-border:#366094;
  --kin-focus:#a5c4eb;
  --kin-foreground:#f0f4f9;
}

/* Expander headers in Streamlit are SUMMARY elements. Prevent them from
   turning white on click, hover, keyboard focus or when expanded. */
[data-testid="stExpander"],
details[data-testid="stExpander"],
[data-testid="stExpander"] > details,
[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
  background-color:#101f2d!important;
  color:var(--kin-foreground)!important;
  border-color:#324c6b!important;
}
[data-testid="stExpander"] summary,
details[data-testid="stExpander"] > summary {
  background-color:#16293a!important;
  color:var(--kin-foreground)!important;
  border-radius:12px!important;
  box-shadow:none!important;
  transition:background-color .16s ease, border-color .16s ease!important;
}
[data-testid="stExpander"] summary:hover,
[data-testid="stExpander"] summary:focus,
[data-testid="stExpander"] summary:active,
[data-testid="stExpander"] summary:focus-visible,
[data-testid="stExpander"] details[open] > summary,
details[data-testid="stExpander"][open] > summary,
[data-testid="stExpander"] summary[aria-expanded="true"] {
  background-color:#233b59!important;
  color:#ffffff!important;
  box-shadow:inset 0 0 0 1px rgba(159,191,230,.28)!important;
}
[data-testid="stExpander"] summary:focus-visible,
details[data-testid="stExpander"] > summary:focus-visible {
  outline:2px solid var(--kin-focus)!important;
  outline-offset:2px!important;
}
[data-testid="stExpander"] summary *,
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span,
[data-testid="stExpander"] summary svg,
details[data-testid="stExpander"] > summary * {
  color:#f0f4f9!important;
  -webkit-text-fill-color:#f0f4f9!important;
  fill:currentColor!important;
}
[data-testid="stExpander"] [data-testid="stExpanderDetails"] {
  padding-top:1.25rem!important;
  padding-bottom:.9rem!important;
}

/* Native selector focus and expanded/selected states; these override the
   white highlight introduced by some versions of BaseWeb. */
[data-testid="stSelectbox"] [data-baseweb="select"]:focus-within > div,
[data-testid="stMultiSelect"] [data-baseweb="select"]:focus-within > div,
[data-testid="stSelectbox"] [role="combobox"]:focus,
[data-testid="stSelectbox"] [role="combobox"][aria-expanded="true"],
[data-testid="stNumberInput"] [data-baseweb="base-input"]:focus-within,
[data-testid="stTextInput"] [data-baseweb="base-input"]:focus-within,
[data-testid="stTextArea"] [data-baseweb="textarea"]:focus-within,
[data-testid="stDateInput"] [data-baseweb="base-input"]:focus-within {
  background-color:var(--kin-field-hover)!important;
  border-color:#81a5d1!important;
  color:var(--kin-foreground)!important;
  box-shadow:0 0 0 1px #81a5d1!important;
}
[data-baseweb="popover"] [role="option"],
[data-baseweb="menu"] [role="option"],
[data-baseweb="select"] [role="option"],
[role="listbox"] [role="option"] {
  background-color:var(--kin-field)!important;
  color:var(--kin-foreground)!important;
}
[data-baseweb="popover"] [role="option"]:hover,
[data-baseweb="popover"] [role="option"][aria-selected="true"],
[data-baseweb="popover"] [role="option"][data-highlighted="true"],
[data-baseweb="menu"] [role="option"]:hover,
[data-baseweb="menu"] [role="option"][aria-selected="true"],
[data-baseweb="menu"] [role="option"][data-highlighted="true"],
[role="listbox"] [role="option"]:hover,
[role="listbox"] [role="option"][aria-selected="true"],
[role="listbox"] [role="option"][data-highlighted="true"],
[data-baseweb="select"] [aria-selected="true"],
[data-baseweb="select"] [data-highlighted="true"] {
  background-color:var(--kin-field-active)!important;
  color:#ffffff!important;
}
[data-baseweb="popover"] [role="option"] *,
[data-baseweb="menu"] [role="option"] *,
[role="listbox"] [role="option"] * {
  color:inherit!important;
  -webkit-text-fill-color:currentColor!important;
}

/* Other controls that often inherit browser-white focus/hover styling */
[data-testid="stNumberInput"] button,
[data-testid="stDateInput"] button {
  background-color:#1d2f46!important;
  color:#edf2f8!important;
  border-color:#335c8f!important;
}
[data-testid="stNumberInput"] button:hover,
[data-testid="stDateInput"] button:hover {
  background-color:#2c4563!important;
  color:#ffffff!important;
}
[data-testid="stRadio"] label:hover,
[data-testid="stCheckbox"] label:hover {
  background-color:rgba(119,159,208,.07)!important;
  border-radius:9px!important;
}

/* Editorial spacing and contrast, shared across all three work areas */
[data-testid="stMainBlockContainer"] {max-width:1320px!important;}
.main-intro{margin-bottom:1.85rem!important;}
.main-intro .page-title{letter-spacing:-.045em!important;line-height:1.16!important;}
.main-intro .page-desc{color:#c2d4e9!important;}
.navigation-divider{margin:1.35rem 0 1.9rem!important;}
div[class*="st-key-top_nav_"] button {
  border:1px solid #385578!important;
  border-radius:12px!important;
  color:#e1e9f2!important;
  min-height:3.25rem!important;
  background:linear-gradient(145deg,#17293e,#101f2d)!important;
  transition:background-color .16s ease, border-color .16s ease!important;
}
div[class*="st-key-top_nav_"] button * {color:inherit!important;-webkit-text-fill-color:currentColor!important;}
div[class*="st-key-top_nav_"] button:not(:disabled):hover {
  background:linear-gradient(145deg,#243c5a,#182a3f)!important;
  border-color:#9fbce0!important;
}
div[class*="st-key-top_nav_"] button:disabled {
  background:linear-gradient(145deg,#35547a,#244062)!important;
  color:#ffffff!important;
  border-color:#8fafd7!important;
  opacity:1!important;
}
.step-heading{padding-top:1.35rem!important;margin-top:1.7rem!important;}
.step-index{
  border-radius:12px!important;
  color:#0f1b29!important;
  background:linear-gradient(135deg,#c4dbf7,#89adda)!important;
  border:1px solid #b9d1ef!important;
  min-width:3.05rem!important;
  text-align:center!important;
  box-shadow:0 6px 22px rgba(58,107,166,.13)!important;
}
.kinetic-table-scroll{box-shadow:0 8px 32px rgba(0,0,0,.11)!important;}
.kinetic-table thead th{background:#223955!important;color:#f4f7fb!important;}
.kinetic-table tbody tr:hover td{background:#243a54!important;}
.area-card{box-shadow:0 14px 38px rgba(0,0,0,.12)!important;}
.area-number{font-size:.78rem!important;letter-spacing:.15em!important;color:#dae3ef!important;}
.glass-card,.brief-note,.signal-card,.check-card,[data-testid="stMetric"]{
  box-shadow:inset 0 1px 0 rgba(239,243,248,.045),0 8px 26px rgba(0,0,0,.10)!important;
}
.glass-card .card-value{color:#f6f8fb!important;}
[data-testid="stPlotlyChart"] {border-color:#385476!important;}
[data-testid="stCaptionContainer"] p {color:#afc6e2!important;}

/* Modest, clearly attributable creator credit — never compete with the CTA */
.creator-credit{
  display:flex;
  flex-wrap:wrap;
  align-items:center;
  justify-content:center;
  gap:.5rem .9rem;
  margin:1.35rem auto .55rem;
  padding-top:1rem;
  color:#acc4e1;
  font-family:'DM Sans',sans-serif;
}
.creator-credit span{font-size:.67rem;font-weight:700;letter-spacing:.2em;color:#91b0d7!important;}
.creator-credit strong{font-size:.97rem;font-weight:700;letter-spacing:.03em;color:#eef3f8!important;}
@media(max-width:850px){
  .navigation-divider{margin:1rem 0 1.35rem!important;}
  div[class*="st-key-top_nav_"] button{min-height:3rem!important;}
  .creator-credit{margin-top:1.1rem;}
}
@media(prefers-reduced-motion:reduce){
  div[class*="st-key-top_nav_"] button,[data-testid="stExpander"] summary{transition:none!important;}
}


/* ============= KINETIC v8 / COPLEY-INSPIRED NAVY EDITION =============
   This design is independently created; not an official Copley Point identity.
   All UI states (including BaseWeb portals) keep readable contrast. */
:root {
  --kin-bg:#071321;
  --kin-surface:#0D2035;
  --kin-surface-raised:#142E4C;
  --kin-panel:#172F4E;
  --kin-field:#142E4C;
  --kin-field-active:#254E78;
  --kin-border:#355B7D;
  --kin-ink:#F0F7FF;
  --kin-muted:#B5CBE1;
  --kin-accent:#ACD9FF;
  --kin-accent-strong:#5DA8ED;
  --kin-button-ink:#092540;
}
html,body,.stApp,[data-testid="stAppViewContainer"] {
  background:#071321!important;
  color:#F0F7FF!important;
  color-scheme:dark!important;
}
.stApp {
  background:radial-gradient(ellipse 67% 46% at 82% -12%,rgba(48,95,155,.26),transparent 73%),#071321!important;
}
[data-testid="stSidebar"] {background:#0B1C2E!important;border-right:1px solid #294765!important;}
[data-testid="stMetric"] {background:linear-gradient(140deg,#142E4C,#0E2238)!important;border:1px solid #355B7D!important;}
[data-testid="stMetricValue"] {color:#F0F7FF!important;}
[data-testid="stMetricLabel"] {color:#BED4E9!important;}
.kinetic-brand:not(.compact) {color:#F4FAFF!important;text-shadow:0 8px 48px rgba(68,130,207,.15);}
.kinetic-brand span {color:#A9D8FF!important;}
.kinetic-brand-subtitle,.creator-credit,.creator-credit span,.cta-kicker {color:#BFDDF6!important;}
.welcome-headline {color:#F2F9FF!important;}
.welcome-headline em {color:#AFD8FF!important;}
.welcome-introduction,.portal-eyebrow,.main-intro .page-desc {color:#BFD3E7!important;}
/* Clear, bright but understated editorial call to action. */
.st-key-enter_kinetic button,
[data-testid="stButton"] button[kind="primary"],
.stButton>button[kind="primary"] {
  background:linear-gradient(108deg,#A6D6FF,#C8E9FF)!important;
  color:#08213B!important;
  -webkit-text-fill-color:#08213B!important;
  border:1px solid #DAEEFF!important;
  box-shadow:0 10px 34px rgba(55,132,213,.24)!important;
  font-weight:800!important;
}
.st-key-enter_kinetic button *,
[data-testid="stButton"] button[kind="primary"] *,
.stButton>button[kind="primary"] * {
  color:#08213B!important;
  -webkit-text-fill-color:#08213B!important;
  opacity:1!important;
}
.st-key-enter_kinetic button:hover,
.stButton>button[kind="primary"]:hover {
  background:linear-gradient(108deg,#BBDFFF,#E0F2FF)!important;
  color:#08213B!important;
  -webkit-text-fill-color:#08213B!important;
  box-shadow:0 14px 38px rgba(55,132,213,.30)!important;
}
.stButton>button[kind="secondary"],.stDownloadButton>button {
  background:#163251!important;color:#F0F7FF!important;
  border:1px solid #466F96!important;
}
.stButton>button[kind="secondary"]:hover,.stDownloadButton>button:hover {
  background:#244B75!important;color:#FFFFFF!important;border-color:#8FC5F6!important;
}
.stButton>button:disabled {background:#244969!important;color:#F0F7FF!important;border-color:#537EA6!important;}
/* Three cards retain different blue shades for a visual hierarchy. */
.area-card.pine{background:linear-gradient(148deg,#102940,#0A1F33)!important;border-color:#2D5B86!important;}
.area-card.moss{background:linear-gradient(148deg,#183856,#0F2742)!important;border-color:#4575A3!important;}
.area-card.sage{background:linear-gradient(148deg,#234569,#17334E)!important;border-color:#5C87AD!important;}
.area-card .area-number{color:#B8DAF9!important;}
.area-card h3{color:#F3F9FF!important;}
.area-card p{color:#CFE3F5!important;}
.area-card:before {border-color:rgba(151,202,247,.20)!important;box-shadow:0 0 0 35px rgba(107,176,238,.045),0 0 0 80px rgba(107,176,238,.025)!important;}
/* Clear step progression and visual dividers. */
.step-index{color:#08213B!important;background:#B8DFFF!important;border-color:#D0ECFF!important;}
.navigation-divider,.section-divider-large{border-color:#365C82!important;background-color:#365C82!important;}
.nav-area-name,.nav-area-name span{color:#BED9F0!important;}
.brief-note.pine{background:linear-gradient(145deg,#122E49,#0D2137)!important;}
.brief-note.moss{background:linear-gradient(145deg,#173956,#122B45)!important;}
.brief-note.sage{background:linear-gradient(145deg,#214867,#173452)!important;}
.brief-note,.glass-card,.check-card,.signal-card,.kinetic-table-scroll,
[data-testid="stPlotlyChart"],.brief-preview {border-color:#355B7D!important;}
.brief-note p,.brief-note-label,.check-card h4,.check-card p,
.signal-pane p,.signal-pane h4 {color:#E6F2FF!important;}
.signal-pane.fact{background:#123452!important;}
.signal-pane.meaning{background:#1B4268!important;}
.signal-pane.question{background:#2A547D!important;}
.signal-sector{background:#234B73!important;color:#E5F3FF!important;}
.kinetic-table-scroll {background:#0D2136!important;}
.kinetic-table thead th{background:#1B4165!important;color:#E6F3FF!important;}
.kinetic-table td{background:#0F2943!important;color:#EDF7FF!important;}
.kinetic-table tbody tr:nth-child(even) td{background:#163654!important;}
.kinetic-table tbody tr:hover td{background:#234E77!important;}
.kinetic-table td.cell-emphasis{color:#AAD8FF!important;}
/* Deployed Streamlit widgets, hover/focus, select popovers, expander summary. */
[data-testid="stSelectbox"] [data-baseweb="select"],
[data-testid="stMultiSelect"] [data-baseweb="select"],
[data-baseweb="select"] > div,
[data-baseweb="select"] [role="combobox"],
[data-baseweb="base-input"],
[data-baseweb="input-container"],
[data-testid="stTextArea"] [data-baseweb="textarea"],
[data-testid="stTextInput"] [data-baseweb="base-input"],
[data-testid="stNumberInput"] [data-baseweb="base-input"],
[data-testid="stDateInput"] [data-baseweb="base-input"] {
  background:#142E4C!important;color:#F0F7FF!important;
  border-color:#456C95!important;box-shadow:none!important;
}
[data-baseweb="select"] input,
[data-baseweb="input"] input,
[data-testid="stTextInput"] input,
[data-testid="stTextArea"] textarea,
[data-testid="stNumberInput"] input,
[data-testid="stDateInput"] input,textarea,input[type="text"],input[type="number"],input[type="date"]{
  background:#142E4C!important;color:#F0F7FF!important;
  -webkit-text-fill-color:#F0F7FF!important;caret-color:#B8DFFF!important;
}
[data-testid="stSelectbox"]:focus-within [data-baseweb="select"] > div,
[data-testid="stTextInput"]:focus-within [data-baseweb="base-input"],
[data-testid="stTextArea"]:focus-within [data-baseweb="textarea"],
[data-testid="stNumberInput"]:focus-within [data-baseweb="base-input"]{
  background:#1B4165!important;border-color:#A6D6FF!important;
}
[data-baseweb="popover"],
[data-baseweb="popover"] > div,
[data-baseweb="popover"] [role="listbox"],
[data-baseweb="menu"],
[data-baseweb="menu"] ul,
[role="listbox"],ul[role="listbox"]{
  background:#122B45!important;color:#F0F7FF!important;border-color:#456C95!important;
}
[data-baseweb="popover"] li,
[data-baseweb="popover"] [role="option"],
[role="listbox"] [role="option"],li[role="option"]{
  background:#122B45!important;color:#F0F7FF!important;-webkit-text-fill-color:#F0F7FF!important;
}
[data-baseweb="popover"] [role="option"][aria-selected="true"],
[data-baseweb="popover"] [role="option"][data-highlighted="true"],
[data-baseweb="popover"] li:hover,
[role="option"][aria-selected="true"],[role="option"]:hover{
  background:#285781!important;color:#FFFFFF!important;-webkit-text-fill-color:#FFFFFF!important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] details,
[data-testid="stExpander"] [data-testid="stExpanderDetails"]{
  background:#142E4C!important;color:#F0F7FF!important;border-color:#456C95!important;
}
[data-testid="stExpander"] summary:hover,
[data-testid="stExpander"] summary:focus-visible,
[data-testid="stExpander"] summary[aria-expanded="true"],
[data-testid="stExpander"] details[open] summary{
  background:#254E78!important;color:#FFFFFF!important;
}
[data-testid="stExpander"] summary *,
[data-testid="stExpander"] details summary svg,
[data-testid="stExpander"] details summary p,
[data-testid="stExpander"] details summary span{
  color:inherit!important;-webkit-text-fill-color:currentColor!important;
}
[data-baseweb="calendar"],[data-baseweb="datepicker"],[data-baseweb="timepicker"],
[data-testid="stFileUploader"] section{background:#142E4C!important;color:#F0F7FF!important;border-color:#456C95!important;}
[data-testid="stWidgetLabel"],[data-testid="stWidgetLabel"] p{color:#E5F2FE!important;}
/* Keep keyboard focus visibly blue, not swallowed by the dark palette. */
.stButton>button:focus-visible,a:focus-visible,input:focus-visible,textarea:focus-visible{
  outline:2px solid #B8DFFF!important;outline-offset:3px!important;
}
@media(prefers-reduced-motion:reduce){.st-key-enter_kinetic button:hover{transform:none!important;}}


/* KINETIC v9.1 — Fibre field. FIX: the energy fibres occupy a visible,
   in-flow header instead of disappearing below Streamlit's opaque background. */
.kinetic-fibre-field{
 position:relative;display:block;width:100%;height:clamp(118px,13vw,156px);
 margin:.12rem 0 1.1rem;overflow:hidden;isolation:isolate;
 border:1px solid rgba(120,180,239,.30);border-radius:15px;
 background:radial-gradient(ellipse at 93% 48%,rgba(48,120,187,.29),transparent 48%),
            linear-gradient(110deg,#0b2135 0%,#0b1b2d 59%,#0a1a2c 100%);
 box-shadow:inset 0 1px 0 rgba(187,226,255,.055),0 10px 25px rgba(0,0,0,.08);
 pointer-events:none;
}
.kinetic-fibre-field::after{
 content:"";position:absolute;inset:0;pointer-events:none;z-index:1;
 background:linear-gradient(90deg,rgba(8,23,39,.78),rgba(8,23,39,.20) 30%,transparent 71%);
}
.kinetic-fibre-visual{position:absolute;inset:0;z-index:0;}
.kinetic-fibre-svg{width:100%;height:100%;display:block;overflow:visible;}
.kinetic-fibre-strands path{stroke-width:var(--fibre-width,1px);animation:kinetic-fibre-current 18s linear infinite;animation-delay:var(--fibre-delay,0s);stroke-dasharray:350 75;}
.kinetic-fibre-haze{pointer-events:none;}
.kinetic-fibre-strands{
 opacity:.93;
 animation:kinetic-fibre-breath 8s ease-in-out infinite alternate;
}
.kinetic-fibre-topline{
 position:absolute;inset:16px 20px auto 20px;z-index:3;
 display:flex;justify-content:space-between;gap:10px;
 color:rgba(210,233,252,.80);font:600 10px/1.45 'DM Sans',sans-serif;
 letter-spacing:.17em;text-transform:uppercase;
 text-shadow:0 1px 4px #081727;
}
.kinetic-fibre-topline span:last-child{color:rgba(199,225,247,.68);}
.kinetic-fibre-sweep{
 position:absolute;z-index:2;inset:-60% auto -60% -25%;width:18%;
 transform:skewX(-24deg);pointer-events:none;
 background:linear-gradient(90deg,transparent,rgba(169,221,255,.12),transparent);
 animation:kinetic-fibre-lightpass 11s linear infinite;
}
@keyframes kinetic-fibre-current{to{stroke-dashoffset:-425;}}
@keyframes kinetic-fibre-lightpass{0%{left:-38%;opacity:0}11%{opacity:1}70%{opacity:.7}100%{left:125%;opacity:0}}
@keyframes kinetic-fibre-breath{0%{opacity:.77}100%{opacity:1}}
/* Decorative ambient layer is behind actual widgets, never over interactive elements. */
[data-testid="stAppViewContainer"]{isolation:isolate;}
[data-testid="stMain"] .block-container{position:relative;z-index:1;}
.stApp{background:#071321!important;}
[data-testid="stAppViewContainer"]{background:radial-gradient(ellipse at 86% 5%,rgba(33,70,108,.37),transparent 48%),#071321!important;}
[data-testid="stMainBlockContainer"] iframe[title^="Animated point-cloud"]{
 border:none!important;box-shadow:0 24px 90px rgba(0,0,0,.18);border-radius:18px;
}
@media(max-width:850px){
 .kinetic-fibre-field{height:125px;border-radius:12px;margin-bottom:1rem;}
 .kinetic-fibre-svg{width:145%;margin-left:-16%;}
 .kinetic-fibre-topline{inset:12px 13px auto 13px;font-size:9px;letter-spacing:.10em;}
 .kinetic-fibre-topline span:last-child{max-width:48%;text-align:right;}
}
@media(max-width:480px){.kinetic-fibre-topline span:last-child{display:none;}}
@media(prefers-reduced-motion:reduce){
 .kinetic-fibre-sweep,.kinetic-fibre-strands,.kinetic-fibre-strands path{animation:none!important;}
 .kinetic-fibre-strands path{stroke-dasharray:none!important;}
 .kinetic-fibre-field{transition:none!important;}
}
</style>
"""
