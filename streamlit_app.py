import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="من زاخو للفاو", layout="wide")

html_code = """
<!DOCTYPE html>
<html lang="ar" dir="rtl" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover, maximum-scale=1">
<meta name="theme-color" content="#0B1220">
<title>من زاخو للفاو — دليل العراق للمحلات والخدمات</title>
<meta name="description" content="دليل عراقي شامل: مطاعم، فنادق، صيدليات، مستشفيات، خدمات، عقارات، وظائف وأكثر. من زاخو للفاو — كل العراق بخدمتك.">
<meta name="keywords" content="دليل العراق, مطاعم بغداد, صيدليات, خدمات, عقارات, وظائف, البصرة, الموصل, زاخو, الفاو">
<meta property="og:title" content="من زاخو للفاو — كل العراق بخدمتك">
<meta property="og:description" content="كل محلات وخدمات العراق بمكان واحد. دوّر واتصل بثانية.">
<meta property="og:type" content="website">
<meta property="og:locale" content="ar_IQ">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;900&family=Tajawal:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>
 .zf-res{margin-bottom:8px;background:rgba(128,128,128,.15)}
.zf-res, .zf-res *{color:#000000!important;font-weight:700!important;opacity:1!important}
[data-theme="dark"] .zf-res, [data-theme="dark"] .zf-res *{color:#FFFFFF!important}
[data-theme="light"] .zf-res, [data-theme="light"] .zf-res *{color:#000000!important}
.zf-res small{opacity:1!important}
/* ===== رفع محتوى الهيدر فوق طبقتي التدرج ::before و ::after ===== */
.hero::before,.hero::after{z-index:0}
.hero>*{position:relative;z-index:2}
#smartHits{position:relative;z-index:9}
#smartHits .zf-res{background:var(--surface);border:1px solid var(--line)}
#zfSearch, #searchBox, input[type="search"], .searchbar input{color:#000000!important;font-weight:700!important}
[data-theme="dark"] #zfSearch, [data-theme="dark"] #searchBox, [data-theme="dark"] input[type="search"], [data-theme="dark"] .searchbar input{color:#FFFFFF!important}
/* ============ 1. النظام اللوني — الوضع الليلي والنهاري ============ */
:root{
  --bg:#0B1220;
  --hero-1:#07101F; --hero-2:#12213C; --hero-3:#1E3557;
  --surface:#141E32;
  --surface-2:#1B2740;
  --text:#EAF1FC;
  --muted:#8FA1BF;
  --gold:#F2A93B;
  --gold-2:#D4840F;
  --line:rgba(255,255,255,.09);
  --shadow:0 10px 24px rgba(0,0,0,.45);
  --tile-text:#FFFFFF;
  --tile-sub:rgba(255,255,255,.78);
  --nav-bg:rgba(17,25,42,.94);
  --sky-1:#0A1428; --sky-2:#1B3358; --ground:#0D1A2E;
}
[data-theme="light"]{
  --bg:#EDF2F9;
  --hero-1:#8CC6EE; --hero-2:#BFE2F7; --hero-3:#E7F3FC;
  --surface:#FFFFFF;
  --surface-2:#F4F8FD;
  --text:#122132;
  --muted:#5D7288;
  --gold:#E08A00;
  --gold-2:#B96C00;
  --line:rgba(12,35,64,.12);
  --shadow:0 8px 20px rgba(20,45,80,.12);
  --nav-bg:rgba(255,255,255,.96);
  --sky-1:#A9D8F2; --sky-2:#D6ECFA; --ground:#7FA85C;
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;padding:0}
body{
  background:var(--bg);
  color:var(--text);
  font-family:'Tajawal','Cairo','Noto Naskh Arabic',system-ui,'Segoe UI',sans-serif;
  min-height:100vh;
  transition:background .35s ease,color .35s ease;
}
.app{max-width:480px;margin:0 auto;padding-bottom:96px;position:relative;overflow:hidden}

/* ============ 2. الواجهة العلوية (الهيدر) ============ */
.hero{
  position:relative;
  padding:40px 14px 8px;
  background:
    radial-gradient(120% 80% at 50% 0%,var(--hero-3) 0%,var(--hero-2) 45%,var(--hero-1) 100%);
  border-radius:0 0 26px 26px;
  overflow:hidden;
  transition:background .35s ease;
}
.hero::after{ /* توهج ذهبي خلف العنوان */
  content:"";position:absolute;inset:auto 0 -40% 0;height:70%;
  background:radial-gradient(60% 100% at 50% 100%,rgba(242,169,59,.22),transparent 70%);
  pointer-events:none;
}
[data-theme="light"] .hero::after{background:radial-gradient(60% 100% at 50% 100%,rgba(255,255,255,.55),transparent 70%)}
.stars{position:absolute;inset:0;opacity:.55;pointer-events:none}
[data-theme="light"] .stars{opacity:0}

.topbar{position:relative;z-index:3;display:flex;align-items:center;justify-content:space-between;gap:8px;direction:ltr}
.icon-btn{
  width:42px;height:42px;border-radius:14px;border:1px solid rgba(255,255,255,.16);
  background:rgba(255,255,255,.10);backdrop-filter:blur(8px);
  color:#fff;font-size:19px;display:grid;place-items:center;cursor:pointer;position:relative;
  transition:transform .15s ease,background .2s ease;
}
[data-theme="light"] .icon-btn{background:rgba(255,255,255,.7);border-color:rgba(20,50,90,.14);color:#14263C}
.icon-btn:active{transform:scale(.92)}
.topbar .right-tools{display:flex;gap:8px}
.dot-badge{
  position:absolute;top:-5px;right:-5px;min-width:19px;height:19px;padding:0 5px;
  background:#E4322B;color:#fff;border-radius:20px;font-size:11px;font-weight:700;
  display:grid;place-items:center;border:2px solid var(--hero-1);
}
.dot-badge[hidden]{display:none !important}
[data-theme="light"] .dot-badge{border-color:#fff}

/* شعار وعنوان التطبيق */
.brand-row{position:relative;z-index:2;display:grid;grid-template-columns:1fr 104px;align-items:center;gap:6px;margin-top:2px;direction:ltr}
.brand{text-align:center;line-height:1}
.brand-row{margin-top:14px}
.brand-title{display:flex;align-items:baseline;justify-content:center;gap:9px;direction:rtl;flex-wrap:wrap}
.brand .from{font-family:'Cairo',sans-serif;font-weight:800;font-size:28px;color:#fff;letter-spacing:.5px;text-shadow:0 2px 14px rgba(0,0,0,.7)}
[data-theme="light"] .brand .from{color:#0E2A47;text-shadow:0 1px 8px rgba(255,255,255,.85)}
.brand .to{
  font-family:'Cairo',sans-serif;font-weight:900;font-size:44px;
  background:linear-gradient(180deg,#FFEFB8 0%,#F7BE45 45%,#C7841A 100%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 3px 10px rgba(0,0,0,.55)) drop-shadow(0 0 18px rgba(242,169,59,.4));
}
.brand .slogan{margin-top:11px;display:inline-block;font-family:'Cairo',sans-serif;font-size:13.5px;font-weight:700;
  color:#FFE9B8;padding:5px 16px;border-radius:22px;letter-spacing:.3px;
  background:linear-gradient(90deg,rgba(242,169,59,.22),rgba(242,169,59,.10));
  border:1px solid rgba(242,169,59,.45);
  box-shadow:0 2px 10px rgba(0,0,0,.35),inset 0 0 12px rgba(242,169,59,.12);
  text-shadow:0 1px 6px rgba(0,0,0,.5)}
[data-theme="light"] .brand .slogan{color:#8A5200;background:linear-gradient(90deg,rgba(242,169,59,.20),rgba(255,255,255,.5));border-color:rgba(226,150,20,.4);text-shadow:none}
.brand .slogan b{color:#fff;font-weight:900}
[data-theme="light"] .brand .slogan b{color:var(--gold-2)}


/* شريط البحث */
.search-wrap{position:relative;z-index:3;margin-top:16px;display:flex;align-items:center;gap:8px;
  background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18);
  border-radius:16px;padding:6px 8px;backdrop-filter:blur(10px);direction:ltr}
[data-theme="light"] .search-wrap{background:rgba(255,255,255,.85);border-color:rgba(20,50,90,.12)}
.search-wrap .mag{width:34px;height:34px;display:grid;place-items:center;color:rgba(255,255,255,.8);font-size:16px}
[data-theme="light"] .search-wrap .mag{color:#4A6480}
.search-wrap input{
  flex:1;border:0;background:transparent;outline:none;direction:rtl;text-align:right;
  color:#fff;font-family:inherit;font-size:14.5px;font-weight:500;padding:0 4px;
}
[data-theme="light"] .search-wrap input{color:#12202F}
.search-wrap input::placeholder{color:rgba(255,255,255,.62)}
[data-theme="light"] .search-wrap input::placeholder{color:#7A8CA0}
.filter-btn{
  width:44px;height:34px;border:0;border-radius:11px;cursor:pointer;font-size:15px;color:#3A2200;
  background:linear-gradient(180deg,#FBC55E,#E29614);box-shadow:0 3px 10px rgba(226,150,20,.4);
}
.filter-btn:active{transform:scale(.94)}

/* ============ 3. الخدمات السريعة ============ */
.quick{
  display:grid;grid-template-columns:repeat(4,1fr);gap:8px;
  margin:-2px 12px 0;position:relative;z-index:4;direction:ltr;
}
.quick .q{
  background:var(--surface);border:1px solid var(--line);border-radius:16px;
  padding:10px 4px 9px;text-align:center;cursor:pointer;box-shadow:var(--shadow);
  transition:transform .15s ease,border-color .2s ease;
}
.quick .q:active{transform:translateY(2px) scale(.97)}
.quick .q .qi{font-size:20px;line-height:1;filter:drop-shadow(0 3px 5px rgba(0,0,0,.35))}
.quick .q .qt{margin-top:6px;font-size:12px;font-weight:700;color:var(--text);direction:rtl}
.quick .q .qs{margin-top:2px;font-size:9px;color:var(--muted);direction:rtl;line-height:1.3}

/* ============ 4. شبكة الأقسام ============ */
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:9px;padding:14px 12px 0;direction:rtl}
.tile{padding-top:10px;
  position:relative;border-radius:18px;padding:12px 8px 11px;min-height:118px;
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;
  cursor:pointer;overflow:hidden;direction:rtl;text-align:center;border:1px solid rgba(255,255,255,.12);
  box-shadow:0 8px 18px rgba(0,0,0,.28);
  transition:transform .16s ease,box-shadow .2s ease;
}
.tile::before{ /* لمعة زجاجية علوية */
  content:"";position:absolute;inset:0 0 55% 0;
  background:linear-gradient(180deg,rgba(255,255,255,.22),transparent);
  pointer-events:none;
}
.tile:active{transform:translateY(3px) scale(.975);box-shadow:0 4px 10px rgba(0,0,0,.3)}
.tile .ic{position:relative;width:46px;height:46px;display:block}
.tile .ic svg{width:100%;height:100%;display:block;
  filter:drop-shadow(0 5px 7px rgba(0,0,0,.42));}
.tile .tt.long{font-size:11.5px}
.tile .tt{font-family:'Cairo',sans-serif;font-weight:700;font-size:14px;color:var(--tile-text);text-shadow:0 2px 4px rgba(0,0,0,.35)}
.tile .ts{font-size:9.5px;line-height:1.45;color:var(--tile-sub);font-weight:500}

/* ألوان الأقسام حسب الترتيب المطلوب */
.c1 {background:linear-gradient(160deg,#E23B2E,#8E1512)}   /* المطاعم — أحمر */
.c2 {background:linear-gradient(160deg,#7B3FD4,#3A1B7A)}   /* الفنادق — بنفسجي */
.c3 {background:linear-gradient(160deg,#22B15C,#0B6B32)}   /* الصيدليات — أخضر */
.c4 {background:linear-gradient(160deg,#2E8FE8,#123F86)}   /* المستشفيات — أزرق */
.c5 {background:linear-gradient(160deg,#1D3E7E,#0A1B3E)}   /* التعليم — أزرق داكن */
.c6 {background:linear-gradient(160deg,#F08A22,#A24A05)}   /* الوظائف — برتقالي */
.c7 {background:linear-gradient(160deg,#17B0AE,#075F60)}   /* الإيجارات — تركوازي */
.c8 {background:linear-gradient(160deg,#FBA94C,#D2711A)}   /* السوق — برتقالي فاتح */
.c9 {background:linear-gradient(160deg,#3C7BE0,#16346F)}   /* الخدمات — أزرق */
.c10{background:linear-gradient(160deg,#1E8F52,#07451F)}   /* سيارتي تعطلت — أخضر غامق */
.c11{background:linear-gradient(160deg,#4CBF4A,#186F22)}   /* الزراعة — أخضر */
.c12{background:linear-gradient(160deg,#F1453C,#901009)}   /* الطوارئ — أحمر */
.c13{background:linear-gradient(160deg,#D97A0C,#7E3B02)}   /* الوقود — برتقالي داكن */
.c14{background:linear-gradient(160deg,#6B36B8,#2B0F5C)}   /* الصالات الرياضية — بنفسجي غامق */
.c15{background:linear-gradient(160deg,#37D2CE,#0E8C93)}   /* الإعلانات — تركوازي فاتح */
.c17{background:linear-gradient(160deg,#6FA4FF,#12357E)}   /* السيارات — أزرق معدني */

/* وميض متحرك لأيقونة الطوارئ */
.c12 .ic svg{animation:siren 1.6s ease-in-out infinite}
@keyframes siren{0%,100%{filter:drop-shadow(0 5px 7px rgba(0,0,0,.42))}
50%{filter:drop-shadow(0 0 12px rgba(255,120,110,.95)) drop-shadow(0 5px 7px rgba(0,0,0,.42))}}

/* ============ 5. شريط العروض المتحرك (رفيع + بألوان) ============ */
.ticker.in-hero{margin:58px 0 8px 0}
.tkcolors{display:flex;gap:8px;flex-wrap:wrap;margin:4px 0 6px}
.tkc{width:34px;height:34px;border-radius:9px;border:2px solid transparent;cursor:pointer;padding:0}
.tkc.on{border-color:#fff;box-shadow:0 0 0 2px var(--gold)}
.ticker{
  margin:12px 12px 0;height:36px;border-radius:11px;overflow:hidden;
  display:flex;align-items:center;direction:rtl;position:relative;
  background:linear-gradient(90deg,#7A1FA2,#C2185B,#E29614,#1F9E6E,#1565C0);
  background-size:300% 100%;animation:tickerHue 14s linear infinite;
  box-shadow:0 4px 14px rgba(0,0,0,.32);
}
@keyframes tickerHue{0%{background-position:0% 50%}100%{background-position:300% 50%}}
.ticker .tk-tag{
  flex-shrink:0;padding:0 11px;height:100%;display:flex;align-items:center;gap:5px;
  font-family:'Cairo',sans-serif;font-weight:800;font-size:11.5px;color:#fff;white-space:nowrap;
  background:rgba(0,0,0,.30);border-inline-end:1px solid rgba(255,255,255,.18);
}
.ticker .tk-view{flex:1;overflow:hidden;position:relative;height:100%;display:flex;align-items:center}
.ticker .tk-track{display:inline-flex;gap:44px;white-space:nowrap;padding-inline-start:44px;
  will-change:transform;animation:tickerScroll 30s linear infinite}
.ticker .tk-item{font-size:12.5px;font-weight:700;color:#fff;text-shadow:0 1px 5px rgba(0,0,0,.45)}
.ticker .tk-item b{color:#FFE9A8;font-weight:900}
@keyframes tickerScroll{0%{transform:translateX(0)}100%{transform:translateX(50%)}}
.ticker:active .tk-track{animation-play-state:paused}

/* ============ كارت أعلن معنا ============ */
.ads{
  margin:12px 12px 0;padding:11px 12px;border-radius:16px;direction:ltr;cursor:pointer;
  display:flex;align-items:center;justify-content:space-between;gap:10px;
  background:var(--surface);border:1px solid var(--line);box-shadow:var(--shadow);
  position:relative;overflow:hidden;
}
.ads::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(242,169,59,.16),transparent 60%)}
.ads:active{transform:scale(.99)}
.ads .ad-cta{
  position:relative;border:0;cursor:pointer;border-radius:12px;padding:10px 14px;
  font-family:'Cairo',sans-serif;font-weight:700;font-size:12.5px;color:#3A2200;white-space:nowrap;
  background:linear-gradient(180deg,#FBC55E,#E29614);box-shadow:0 4px 12px rgba(226,150,20,.42);
}
.ads .ad-cta:active{transform:scale(.95)}
.ads .ad-txt{position:relative;direction:rtl;text-align:right;flex:1;padding-inline-start:8px}
.ads .ad-txt b{display:block;font-family:'Cairo',sans-serif;font-size:13px;font-weight:700;color:var(--text)}
.ads .ad-txt span{font-size:10.5px;color:var(--muted)}
.ads .ad-ic{position:relative;font-size:26px;filter:drop-shadow(0 4px 6px rgba(0,0,0,.4))}

/* ============ بطاقة المفضلة (إعلان كامل) ============ */
.favcard{background:var(--surface);border:1px solid var(--line);border-radius:16px;overflow:hidden;margin-bottom:12px;box-shadow:var(--shadow)}
.favimg{width:100%;max-height:200px;object-fit:cover;display:block}
.favinfo{padding:12px 13px}
.favinfo h3{margin:0 0 4px;font-family:'Cairo',sans-serif;font-size:15.5px;font-weight:800;color:var(--text)}
.favprice{font-family:'Cairo',sans-serif;font-weight:900;font-size:16px;color:var(--gold);margin-bottom:4px}
.favloc{font-size:12px;color:var(--muted);margin-bottom:6px}
.favdesc{font-size:13px;color:var(--text);line-height:1.6;margin:6px 0;opacity:.9}
.favacts{display:flex;gap:8px;align-items:center;margin-top:8px;flex-wrap:wrap}
.favacts .call{background:linear-gradient(180deg,#3FD495,#1F9E6E);color:#04231A;padding:8px 14px;border-radius:10px;font-weight:700;font-size:13px;text-decoration:none}
.favdel{background:rgba(228,50,43,.12);color:#E4322B;border:1px solid rgba(228,50,43,.3);padding:8px 12px;border-radius:10px;font-weight:700;font-size:13px;cursor:pointer}

/* ============ شاشة تفاصيل الإعلان ============ */
.biz,.mkitem{cursor:pointer}
.dtl-overlay{position:fixed;inset:0;z-index:9999;background:rgba(3,8,18,.72);backdrop-filter:blur(3px);
  display:flex;align-items:flex-end;justify-content:center;animation:dtlFade .2s ease}
@keyframes dtlFade{from{opacity:0}to{opacity:1}}
.dtl-card{background:var(--bg);width:100%;max-width:480px;max-height:92vh;overflow-y:auto;
  border-radius:22px 22px 0 0;position:relative;box-shadow:0 -8px 30px rgba(0,0,0,.5);animation:dtlUp .28s ease}
@keyframes dtlUp{from{transform:translateY(40px)}to{transform:translateY(0)}}
.dtl-close{position:absolute;top:12px;inset-inline-end:12px;z-index:3;width:38px;height:38px;border-radius:50%;
  background:rgba(0,0,0,.5);color:#fff;border:0;font-size:17px;cursor:pointer}
.dtl-gal{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:0;background:#000}
.dtl-gal img{width:100%;flex-shrink:0;scroll-snap-align:center;max-height:340px;object-fit:contain}
.dtl-info{padding:16px 16px 22px}
.dtl-info h2{margin:0 0 8px;font-family:'Cairo',sans-serif;font-size:20px;font-weight:900;color:var(--text)}
.dtl-price{font-family:'Cairo',sans-serif;font-weight:900;font-size:20px;color:var(--gold);margin-bottom:10px}
.dtl-meta{font-size:13.5px;color:var(--muted);margin-bottom:5px}
.dtl-desc{font-size:14.5px;color:var(--text);line-height:1.75;margin:12px 0;white-space:pre-wrap}
.dtl-acts{display:flex;gap:9px;flex-wrap:wrap;margin-top:16px}
.dtl-btn{flex:1;min-width:120px;text-align:center;padding:13px;border-radius:13px;font-family:'Cairo',sans-serif;
  font-weight:800;font-size:14px;text-decoration:none;cursor:pointer;border:0}
.dtl-btn.call{background:linear-gradient(180deg,#FBC55E,#E29614);color:#3A2200}
.dtl-btn.wa{background:linear-gradient(180deg,#3FD495,#1F9E6E);color:#04231A}
.dtl-btn.shr{background:var(--surface-2);color:var(--text);border:1px solid var(--line)}

/* ============ 6. شريط التنقل السفلي ============ */
.tabbar{
  position:fixed;left:0;right:0;bottom:0;z-index:20;max-width:480px;margin:0 auto;
  background:var(--nav-bg);backdrop-filter:blur(16px);border-top:1px solid var(--line);
  display:grid;grid-template-columns:repeat(5,1fr);align-items:end;
  padding:8px 6px calc(8px + env(safe-area-inset-bottom));direction:ltr;
}
.tab{background:none;border:0;cursor:pointer;color:var(--muted);font-family:inherit;
  display:flex;flex-direction:column;align-items:center;gap:4px;padding:4px 0;position:relative;transition:color .2s ease}
.tab .ti{font-size:17px}
.tab .tl{font-size:10.5px;font-weight:700;direction:rtl}
.tab.active{color:var(--gold)}
.tab .dot-badge{top:-2px;right:14px;border-color:transparent}
.tab.home{margin-top:-26px}
.tab.home .ti{
  width:54px;height:54px;border-radius:50%;display:grid;place-items:center;font-size:22px;color:#3A2200;
  background:linear-gradient(180deg,#FBC55E,#E08A00);box-shadow:0 6px 18px rgba(224,138,0,.5);
  border:4px solid var(--nav-bg);
}
.tab.home .tl{color:var(--gold)}

/* ============ القائمة الجانبية ============ */
.scrim{position:fixed;inset:0;background:rgba(4,10,20,.6);backdrop-filter:blur(2px);z-index:30;opacity:0;pointer-events:none;transition:opacity .25s ease}
.scrim.open{opacity:1;pointer-events:auto}
.drawer{
  position:fixed;top:0;bottom:0;right:0;width:min(300px,82vw);z-index:31;
  background:var(--surface);border-left:1px solid var(--line);
  transform:translateX(100%);transition:transform .3s cubic-bezier(.3,.8,.3,1);
  padding:18px 16px;overflow-y:auto;
}
.drawer.open{transform:translateX(0)}
.drawer h3{margin:0 0 4px;font-family:'Cairo',sans-serif;font-size:18px;color:var(--gold)}
.drawer p{margin:0 0 16px;font-size:12px;color:var(--muted)}
.drawer a{
  display:flex;align-items:center;gap:10px;padding:12px 10px;border-radius:12px;
  color:var(--text);text-decoration:none;font-size:14px;font-weight:500;border:1px solid transparent;
}
.drawer a:active{background:var(--surface-2);border-color:var(--line)}

/* ============ التنبيه المنبثق ============ */
.toast{
  position:fixed;bottom:104px;left:50%;transform:translate(-50%,16px);z-index:40;
  background:var(--surface);color:var(--text);border:1px solid var(--line);
  padding:11px 18px;border-radius:14px;font-size:13px;font-weight:600;box-shadow:var(--shadow);
  opacity:0;pointer-events:none;transition:opacity .25s ease,transform .25s ease;white-space:nowrap;
}
.toast.show{opacity:1;transform:translate(-50%,0)}

/* ============ تجاوب مع أحجام الشاشات ============ */
@media (max-width:360px){
  .brand .to{font-size:34px}
  .tile{min-height:108px}
  .tile .ic{width:38px;height:38px}
  .tile .tt{font-size:12.5px}
  .tile .ts{font-size:8.5px}
}
@media (min-width:481px){
  .app{border-inline:1px solid var(--line);min-height:100vh}
}
@media (prefers-reduced-motion:reduce){
  *{animation:none!important;transition:none!important}
}
:focus-visible{outline:2px solid var(--gold);outline-offset:2px;border-radius:8px}

/* خلفية الهيدر — معالم العراق */
.hero{background-image:url("data:image/webp;base64,UklGRvrQAABXRUJQVlA4IO7QAADQswOdASqYA2YCPpFCnEqlo6kuJxObOcASCWVukgw7GTObC+HcPq+raOqN2QJddoncQxHYNdob+B4dvpHQyW4nsD+Z/mvuKOan1ZYDxr+Bvi47vMg61zy/ee9h6iudP6u/790FGn0U3j8O/bP0UdW/D3VZYb/ifBfsm/6Pgv89/+n/S+wd7f/5fp7xPeef6H7Y+wd7hfff/L/nvWO/P87P5H1Av716Tf+PxnPw3/q9hX+nf6L0q9MGouXmn4MHYOwdik1L3ZYzcHYPYTC2leNB8D43JtEaSYHiYUypVmcOuGkHYOwdQdb6aji9tER52WgwN/if96NVda1XYUdCFJnLTj99m4I1g2VF+jBGqMKER8Cu5WAKLXt6YEA2jAYS7tpMhmUlJXkZSGEExQ7Nu2VCwSf+/Et/3tNNXGQTXmMMZtQrG3KAae1C2gkI3bRmDlXmSpVBSxKBdUOYGYsu3kVZiPdAV++3fV2G2JxCTljnaWvz1H1LXkOXK4KpX/e4zeWZ2LB4E/Ux44dT9eNrwGH/UExpF7YwWAiC/gRl+Fo2j2uN4huH5FA9j/idxSevOwuGdg+h4ndUVVIEj2sezZwR5PMon7Bj4Q+dz4DPU9MRqDk11JnVH5TA3WyrnqMyZ3JQxV0N8DwwOoUuBEmSaQnF6ExdNAag5RWxwj/xd5YJ9ZMzenYE0gl6lSACyUCT82unmXDBoYjlveDcCqTJKLeYhU0vUDsYhFHu6mNALG/EfI7a5j7VMJVIYn/unhdt+fZFw0B02GzQJPrN5Wso8CyKDg2TacYg+gKtJeYIaQxGsI3UwewUJMyCsuuKr9k/5VS2j8tozupCG0hlCK7VVrnxphFGVSY2XBzFf89wtehqr9k1deWEkWVNjHKhGj7u0v0RXM9PfvAHrOZxCQ/eE8Zr9pw+Yf+3Qnnqrxe5pOQKimzpnzO6a4kBFONSPOm8nM2RMWZZ0cUDFv6OvnbARcj+XhiL8gZoFQZ2/9cTM9GiXvP0hgs7QYio1JeyiNt0xUcdUhqB9SjV1Wr3SGG9RiBxPwa/FsIgHtVL+2SkWDCf8KJt0CTiaiiB5c0Dz7jyxec9aGB0NBsacpE4xedbrBgAsr6MJ+gBO/znZdL6h1aKZz1upAvqK3qQ8o0wYeanBcCTO92cliFRjc1wt5uMZu3X1YIBp319lhingn18SMAG9OtKnuzm3hGVujC81oCrV4A3oSc4KP+PwLd1LylCL8UeUFI41e/f/KHrqcZKEnuUWXjfCkCHX++OJ46P8dGGp3Z37UcYINByqU0tiAcJoIIjG87Y5rURbpFzmGXBMSRZQTpJBrBM569h/Rmav/HOfgMJck+qSzd3N9AshXxUfPJosGMYFKx7MJtwFJRnsIoEXX/fSBBMip6u571k0vDfKjZUQY3BRjpa7wcgWtEavVQVVpgVEM0SvNwY/d+mgPWmX1FuczfMVFoE3BAI12dNTDqraPwmcg3Y31VXG86U1rHZBa8hHcm36T8BIZceW3sz4R8IFDDvuS/dghNM6k+yCB8n7oSmo8blKB/SNzVK/abaAZcledQ9QlfMW33wjTcsWg8JCAc2dkCvJyDEFVuFJRfY8Lim3zb8tSX1OLrHdrUWonDbzoW5xhoiRaWwUjBKaoaZ2HVydxIu7V1jzzqOyivsDRVtQnzlBOKOj17mI9jfiPBwX25GSEOW5VrbqB9/4y1Qx5edDRME4d4KAx8Kw7NVDaCvZyACIoZBbbA7ylisBzoxkAYrAsmQbtiWLChkCgTWPUvlEH7DmGEGuL+yw8TcS/nR/AF8P6cXzI8PGRUsggnaSJ54nFOoRxbcXodRyT/5pHTMeUcyWRbSKwkPB4Rq3Lbk2V2XRibMx2RifH30Jzs4BtvGUXdemYY5DEKhz/fO/KqEnC0fgJdXeM5Eo5riM0XXksQellP7qk2lgqgOivlMqoLOmVr7+8W/OFGVuHE9rVp33QEQKcro0KRdXVC4LS4QrdIu7v6eGfyHXhjW0wkkoTD/w/lhebANLggeudIQbpVdXAHnL3C13H0o8R+gezmqQRMd2Rbd0Be70S6seSlcfswSXx3LhBdTmShv8zMehJyN6knp5TjqlFs9+iK/7Tx2HzhdEOEcz8oc/yzP53rLU4nJoT3bqFSTBO640a2XX6ktMoKAldbDVI5AUyQPfS/2Sgy1yLne92nkr/ohIo1qrOikvaBfBaGSx6ULx/FPcJmj883tgxLvQnlcBaikSQsx4i3PMOu5lSQVzzzVrAUClzeIPXpeQ7JJVw47bYUEjmic2JtIgZEMK38vWYfRLtXJrl3XgG1drzqdqKDuZK7/6RWFfulxK3HCntm60k90VyX4ehjsP4nB3euGVGb6GM//aTd2YNmzuDmlZDtCDZpGXasLctnLFps4RpzzrkkEi3IKuwd9yjCab/F54TSJ8EuzxusmBW70A2fqOM/ab0gf/l0DcUBOO5POcTuVCluwX49MveSvk076vqsPe/rtjfwTl1aAPl4vvvdn/hu1/AbpvIGN8MynmEwRyZqxVOeKGa6qnJpHMVRBFbv0A+JcDnjBaAnQyoZQSh/MXJRdmdoSXKF/+wV6ikC1NWIs3NRIHXvyzi5g3OF2t/KSUgwpkzFApaLpAY/DHMMZa1UB1x8eP56UmlMbTdlwwpmaNDtN3KL0L7Dilz/wU/aEJyTGVJXWxWeIlD8V1vKYuOc1WnSZnJSbUhFf5k2lwoxAta2sC+rdi+V3/w7ErUisFErSS4eoq7V+EklrO0Ba89McVnYur/8BbsGUlY3W8+V99WPBtPSLaH3w6Ibpdpqb2dpXW1/iBLzGZJoeyNcpXECSp44/WE9C/HWrVPfhnNgYYffoDza6nhqT6TK+mQYoRmIqVrDoEkBi5pO9nKti5yN+smQEldhY+3bPJzn4i2Djshj8aiWtu7zD272JPWOwrwMdgVsxi4UU73lcF8DLn1qo4CAK/e8jrt/8/etsfjcV3pjuwn5V2d3witEo7D12ThuiV090aP4jmw7v9a5p5t3QSAKVkvBxUFZNEBaY9DetMUQog6TuO0fvOA7o6PmEATIY2aWr/FR+mh3a6UjGekGYwfsr7+Mv06qlM5pGCy23M4jEpiszwzA34ZYtdAh46q+O6riaoev2mufJVlSmmznqus+AtmV5ExjcYa9BNaDut9K0juFMOS522fJbauDY+HxVs8lqTsQ2Gfev9h061pRoscsJaiHVOHJGkmTEPw+w0GOhKO1w2ssw2XNC+s/0yKLSMfAXh68CpWcecU1yfe3W48ExB8v9heo7+5br7xYlkEP1qYqCuPWd26gBDhGW7I4defWmsOm7f6Lp64u2x/l7BFdD5D3i8kGEPy+w12xRs2rYh+LY+fe5KzBHisOdBTjWqoFjgt0jugagEc9vvtTJNNr63cUeamrjDtevpAYRs3f/gsw9/U67oEDdRL79ejN0YCVBAtuCfOvqnGiHEimPuD3TKzIt35Yic5Grg71ZbLGXjXdI6K41QW7un5/ZzoJUAigbwfneNqdA+59PUts19JcFKbYuM2u6UD9cIqgsRTqZxqLJtRlVGOvLtomYJCsc0cdpC2BjWw9Q87r/MqtgcMZmS0hSVGoJvhGYRKZeZPY6EjqUaY5Z3Es/CyL66hRGzRtFNHu2UATkBAyHq6CBoz20bAVGY0neSlQamGEcycQPNHOvG2TJlL0+WUqRzG8hL8pQhPIeOGAF6rIMs8oEXWErevsV98nEpfZhi09UFpLY2ghze1gKFSxjMV7n7Ty4o4w1bXQTME58pHC8U/nzwP4l/eRzbXFJ6Gz2bXTl2tf1Z9at0qlmRCH/Yyp5SuNWDT3n8c2REbHTeV/4QnRWPSzTnMY61HTMI+OspzqOIhhbCoofL2oLaZY4M3OgyGDCql+lOSksEpfh7WOrxFAiB6UYpmoUwe7sFqKi15tAzIGoCyGnBHKU/iSFcM+7UvbUoQepPth0XFOMoLx48Z1okdra9RZz9krUSWSdjAEnTG0L4ayOH9b3+PzNgcIr4y+QWYj1Cdtsm704AfjLlxU/vJA7Tbu+i/55G4tUzTbVXyuzqMhTdOjZiPSdjHyMmF855UZFYEHFb/TFkqiDuECULUWsn0a51ShXlbAqTU+ZZedk2yvQTVmccbAnx97j2FfUK13C6eRKtbvhd3XYnlOJxOvwKG5Lclt4YwJT4fJ2R7qUxDOeSuRwbLhmkj7DylKTKgqxsL2+GImjBecGcF8uYRRfbcP2RqdjdqBHplrfMNhX5COCs0akABois6IXzHLOutknXYJLgJ4iFhT/VLrN9XU1kZdoXTBcnaWwCqlbTbgdo/18cFj6RDNTwU8mSP+So3EgP7enKygGrcINVaRivQYn70X2cdH4vDdNt8LzK1H+GkvpfFZI7d/d3Oiy5UiubvGQsj7sTITQc5PzfjU+tiMQVZJEGEzxWcwp9ml5V6W4O4oJBh3Js67Nb0uQ2oxp8uFKSTUAXyuAemXh5BGNRj7tGLpRnhtv7m8mO95XhcB7pcgw92betmOb/5oTgvqs/+86v83KEWOuoYvZq/X5GyMGbHTVyJqx3SNRBu0/W9yGZ6W5vf8mzwlPipj791j2a3tno5FRfaOqrxLzgyWX51NmfzruMk7fXVTdaQAlrvbkCPqJudxd82mDkCHs5tu/o9GsS7cTdHHrKFq13+PPyONUhY8aWsLv+FDksDzIbiAK87SloeOO7ILQYk/ETBY24kEAF4Git1n/gBVyi7faqnuer0yB/2yN7/djD1p0ZaSkxn+4NnEkAq5RXcRA4Pyu6Twz3TyvfHEdRn+/Tv78RattMPnWW42rAxhDxcj2BbLHCjfhVUOPBiteq2G/+tUgDm32h9RVMwW9Nit1q2YgnOIdUTGgfH0pwZdVn5kJ7ajcKApnkexN4QU0CHBggn7/J9ktdODnx6PqPCbdOLn7/7o+VTX/kmsWSMehzLBbfKPSgvWeqenwdek/GVYJPsLkEkredAAuvx+JkoVdWbJO+r854u07Kq1vq6okwgLsSCLpB6DAXs8NiLakrjt1pZK0tTKswk6RPd3pCsVxfwacbl1IQNJsdPlfEbCqgfTwox0hi0BjMQ8QWkfP1N3+Hu7+IrCjh1v/wEyWoPryqPXHr5OHggzwUZPQa8Z9zDoEqmaruOKVl3hzavMc/B3x6ZIEYupCI3sZyjpNFxpgSkCpJZlGddh331cXmGGJYdA65DTtj7oyfdQxFGBOo2yegzqBH4SVUHy8k4I/cXveA9RkwZAem9Vlkw4WAs0Mndgy848EOJJsbTEV/2tKAh5Mm+Pc9pnyX/vuCHM2KOm19U//GiDzX9LX5kekJZzWw4A1Fs8pc9Bl8Xs+kC9WR5c9I9PhX0eKa4WaQcOsY982B22IZnNlUobyuzzqVeN5qS5ApHOsTeXsY+gKoswPW8rzkt316saPXOE9+kPKciTo4WPTfS6ZTjFpYFW0i3qxSSssZJ1i26/+12WvtLbwApolK8wJewAhAfCevi0epoO97cMENzqIYsWL0onP419yykYF1+0a1mHjZW4fl6jFYeXWV6JspdhtanqpLJt4ApAvMaZhYUrR6hHohiiG+RGPFiUt3W1TCVpKEbS9ImGI57mVxAGEWxP+kauXdInpXTolUWzf3HcX//6OSG9MiECp5Tz6xGjZws03hB26OXQZhfOVNgw741a9wRlVByYzaN+V02cbUDFvBkwV5SPK/gehN1Fs5++M47S4e8GwXZC4rglvwOsJ/bLIJJwNd+ZTjWtN31AtolnZoN4HOteVR+vZcrgM3Ysff3wfYNt7aiYnlyPDhiy02Kk+Zc4aBbmTqErQaKF3C6VGLjAIt0AMUebOH9QHqymdwq51kGyEjWzpqF/iOMHqfAkKtMxiprNOsasVNotv0zBPE/r/6clcA3vvIkFlZ4f0B/IhC3zaCuWN6rMRvCthpCxgGPUejfR5kDkcyUfQXkRQnUaPye850Ixn7ZlpEZrr14ip5mHbflY0DjZuEaVbsXuj3Nr4DircJQsY+qpKhW4iawi3ObD9fycurTe3nYOfoi71uSHrMFFXFa/TCkknHR1rkCXo5FSGb+WYvly6IWcz//H6DeOIBLLUuJP7i+wgevx5A1xHxCNrd432Yct7ITdm8G+EN4PC9Bsx4U1QLHdcO4OTGbQ7eCaZHoIhWuJaMwDYjWf43DuxjuxUrmhopKWc2OLVZHoHIIgnnekLoAoV95dptHJ0Rhu1/PB1fmQ0sVPgHZkE22i0xgRC4Hp9yz/Y/IOLEcUlX155qWLMCF+lV6N67tcsbkgjjOfMIo0I3pILN/vv5qFJ2otHVlaxPJ0WfnH+QNIDvqPFB6dL1BwT18VL2y0u7piosGyZjksAIMb2aMsFZXcWj/ek7aoxhf5xrcjheSaqOVLDTLvgQaR1RyfTJ4oHNeiMdpp8vNRTc1NMRc7Mu/lhbqe9P5i0Qf2qy3zZhrPH3Fy7GtFU4+2U0lH34eR8xOX/+vm5Z0msUkNzvSiFDySsZnXPPCoX/xhxdxw7TQEsjvpNH6Zo5p+NECbTvmlqpocvhnZf/CyThw5dUcb/X5fglX3OSpFzf49sfsbLbWi95FXez9FxVnbPfk7aQsLrBPywR6GJ2ubgdryvD6Wzrpa+ZZYbIjLGZDGH+oZZV5uKSK98Qp2ZIfHC9RxTgVxbpLEQhTy7gRM8a0GdyHOhtFTT4z11DUcAM05bHmjzhgG1EAYxGL1tKpIGAqNW+Pwju84WChuNX9TJMeo7ML+Y/62HyQ/4H3VMcdL1BRjdECG3fgjd+1o80Y6vvG8/vpdeM8B8wnJlAaqjq4KgBHxvYLpTaCWoQY3O56nv33Q8zMM4l/FakNlu0ub4ofcgf9QKZ1s2Xmi9v/yy8GLc/qjibSJ2SJW8AzKOp/fpXEr7yVGtAqdtiQFbVMNGiigvTitAJY6KDA1mgWli89t42xQtwcU8VDoAAx9v1on7kWz9Lq1dmVvvWRPngkz9ZiOhT7tNhZMVXG4UiZxTioHd67kOPRtMUKpwxPSQzzypq/Wqh1Qpe3jiVBg2KfSujUZ49+URrUmewAbhqiEPpf1ZCUYhKb/NKvZ0pJsKuDwpWIED7OURnWpTBh8GA5Lu3rrvdWtrZqdUJzFtf0abhfZyNayLZ7bqUSszW3bLptqefsfmm4aZC6OuiCbaAupXm7TC8+VvxmGOBFNrZYYGZ69YCFEUy39TxNoYAebzH5JgkshYqW7Jeo8ejwBb29Orj/Wk4Gld2zxixrKpZH7AdCQrqyZoToZkH4WhqfrZE8zGG3hQSrCPNRzOe3KjUI+X+nrzt+v4rw5SQFjk/S+Mckw10t46sgmTPS/Idkxk/6o1N2Sn0aUPnKMXfuwNfE51AYqEFqZaze+SkQ619bGES1LKvKxy7KdJL7MykJ2iOu7swn/3ZfhgBQ4ulyCorfkqIP2c/AMaVNTu1cvuSXimqJ6xuWi4jXBsmhl+vtGIfpZXFJsmFjjlmP+0PSIhZ/tRG3xed3i/SN4lB85wB+qssCu4m8NkRHri7mAiIzB14IYAHDmfbslWvytGaXBY3IDwMg6lEO+x3GkE2TXrdy1l1r1B8wYWr/h+3Diqn+mw70AEkyxWue2/ox8Hs9yihK0WqCiWV7lIXHDALMQkI/Rf6hvBOi0XFGKvmCQTwU7z6MczH0URnsDd8ReZyG9ZZee9oqpGU2YZFT4/7/ataTgbSxQNnalWCavy6pWfPWVn5Mz755id0QRxXK1B0HqU1tT62mEXbS7pebjf7DL6uy79OnjGrPShSbPlMZLsBjBFRGt7HVGIfrsmigGxAJQPDhxWpal7Gv19any+6rWQcyt61sNKquiXLnI6LxEO4TiYJBhLOhl4a8BdqCeZGuNxEsrkgf9B6I8HyoexkE7m87RzpHE4n2XOw6+//r/Cw4PA+uOs0ATqmFJFhatQd2dPv8lYfgF+O+rbXoiVioAykWHwzJtWeZXRKMJCRCPThZ3lxDFDMGXf/zAL+tk4m+pYUGnjdnzbq86V3Zkdr9+rJ5kHnOYrPXDMZF2sT+Upceko39A5jw5APWM61Wl8tdhckCYJDihOMqZ5RtZZ3TIH7n5EsS8PIh58Yt7LFicAtKwM8G2lFteJxVzzKG0Ip/qf+e88aFlz/CXCbqO5cKqnwHdTZqARv4VtH5hUX9zlSy1d1Udw+ntVgbMOhss/B+R9iYkjpfM9CJBli6T/zvzQrKF8ZT6LcYNQxAuJtecMOnhfbUhJL/nJOpNbCXN3/CR3D37X1WRvh24B3v4y9e9WVv8vkUaiAiN8Dxuj/QkqL+pOW7WocC4P//WARafEU7viJiuUzyExhcFZXFNhHH8dPUb/sA2i60zCnULfqsohTNAzcC3qaNFjATm+I99ST5hIe6IbPH3v5i8VgMQ0KG3G8MphAsHFSXCb4ogjVUTOYUkN9D4NsCTJd3xWp6/GqTf0Qls9VEDPEyN1X+quW3W1pNHa6zF1KpwwsItNveb4X7FFEmoPMq6coB9i1qpc3Q9PEQVh99BjBMWdJjMBV9B1chHMsMLB9MTNBiodS5cj588CufLuvwcFBhvJRaliMuEtBRWZVhERaCTPR/ngQ+PVHXF05oWIs72a7I04/mb1BvQgx6P//jmL/2v5Qt+WZzHOhu10TYrCYqGCmbeL0TKp8c48CAWQfRBA4AWkXcND7ngf1pCcyl+fOiNv/i/5r+M+AMh3e8+DudlfvyL+vXO6nlPDbhk4nxOsL6pzQaRN2M75PT2MidxS9A48I9XHULzIaIx0KjlkPbT48EFuDvg7a7xEbcflwDtHC7nG6L/TZjSFGFY32nWu8SSXsDR7pJoYvQEcE6+7v/Ap7+9Pe0+/9xJ5+RsplXqfATl7OAc7s2EYbbZiivTbeEhY2Vn2ZbxHY/EPQis32vW+Br9sw2/kuImY5Hnl81KXJYudiudl0rLKTt1AYQEQpEnwfiOPwwZ7UQRs4Nte4Y9B1GHNGBPKSVsvLMtoy6wDzOuBdH+5XBh8jcy4mIVfFkHqG4NEVyqcor5tNZdy8UbJ9dZmnj4dA3aZhr3QEFP534x1ivL+ZvykWs4pDYC5Nc5h0kxU6KjgyTsf1Zv+XjOs9Hd1+svsJK0T3CmATGa/foTa/MTa4hQazkWodQLV96YHQ9gNBBmJ8PBbZCa66Eo8EHrqNK6ltozn0QYPoCeKBajIB3ROvBOKwj5nrehDCJNX7gurW5w3cOzRSCxJrlYhE/PvON+vppla3HnQIauUxGirqxTxh55BGBeCIJPtJ3o1YQ3ipc1T0ICnd14V7duHSQKMM+IIcc8zO63ipBzFnFhB86keWkPHtCKkCg0DqkR1TM28YFpAv/LSR2vlSTCT25/93pRr2MHyKIEaUIB0qu1ONOmv2trz7n7lfe0vCBy7kYAIqT8QvC2yYpR06Vh9TKFDIvHb5wIkxqESLp0mW//4XR6RIe+xUZc1TXvXRqarK+DIbOSmxX/3kezvkD0HXByJ9RpFCL+a0Ww0wQCm4U9uMtOScgVl+8OrQTQvcN8QQ9BaCqlkIDrFAAxdyYxkzsHO2QWCWi4lyhh02nqboxBJj5nswFRuIQK2ogCQ1b+SOZRJXdjV2MA/uPX5DbwgHjDJOXD505T8GJTeGeV14RdGRGqS9bGq8Hr9ZXDgB2aazr2WcazSoRi7v6DG9dTS9VeOH9uNBzzRSLmXaZE0SGp+279o8RcCUyZfjjw4kLDfx+SvP6g/MXlC4+4Ql3tVMKTO5nnf/TjLh7gd+kylsKykP4Mv3moYha6CEVDsFkmkUQDnaNgC5M6kxqiBXPezZj+YkXfQiNvl1Xey6nDw1W+8riz2+gxZSCowy4WOsVuEO2ta/RQ1ACr1V7cqK/VhniQHSxIrrEmJcKsPZ33H9G4CqMPnVmT0VxPbL+VNPb4o0JSm5CJpagCtoslOvxFirIl5yoH13HL7nbR6k+VcJdb4rw99K7xo7GdIXqLsu6swvlUo7JIjOXq+ULuLU7edks7tkl/bn+pk58rjDeGk/W5zt7+tb319sFkHy609BFReuL1vjQATCGYNq0yVMopJmuBjF+EuHGfnW+F85BWuFom706gWYgAGuPHXGiKAAP7sPuYQtmU23D1HoMVpJoaE075T6loVZrb7YrhAJapXtTh7ZCrQLorvyAytJNlRMQnLJ+7MRbxLUBocnWboqF3QMWw2tu0s/He3cUcheMgZ6RfyGRkg2u/oFqn4FduIBbsyG8Y6SAunIaTrYuNdpYxId9pk6aqAANvx2JP3AaHFvkFo/46Qz6sKJgD7EQqWi6sqmVkuzGtw7uhHQja7xFTIas5JF5F95HLw6P1SAmBi47Ov+eUAjUSyvE5efd3WFTWH6uoAVKb6KcAMrLfbTG+pGG/+Jj7xfj+8sLciZ4K5keBI1zU4Y71GnltNtRQjEa/+/5YNyBpFFRxv9/NFlHE11c62DXwu1aAdUNNxeRW2mAmqA+Wf20B5W8qum03FBPE4OKJxdM1C+oDjtB0ynvO6sAAAAEnFwAPolEhy2hCwhG4AAAeQELiiXTqLmjmoAClA/vCpNDGICWcKpC/vuS9bPbpGWt2USJ8PSOiOgrFX86GMcUZPyyQD/OlDDGdQ8Y+YF1uOt98lDGDxLV6zarLJ7fc231/GBPWi2DQ6XtzBzF0BslwX/d7pEpyvgWlaQhUnfmXzR8zky36O9AMUzbih5xIHsx6as6XAiWT7sCjBWFMBgNemeuW5tg+AmAriB4mbMCNtOjwa93CyFV9mxMgXnPr6cECYXIFm6tL/bXmR3KRBagRCQggBRC+1MlYULUF6AADrILWyxV4E5RQn+V69AAHV5LMjZYHURJWxEZJZ4EnUfLRmmk+ZARdDGTwlXMZgD3KRliVP2ex5xxh31woDMqMb2U2EMAVb6x4dBjBtjiAvCGosrLoELSzhw6NFulqM4E8L7ZqbKk4wjD7vgKhAO0AcIgErUrw92pWoGo6IiFlUY5yGR4V60A/imIpTRh4ydJdGiH4I6REKugJp/TIE+FgTBLCD2iIAujWZBNBy/5gVQmh/8rQxOWuBET1RtSqgBa0diL/lPOhnp+Ml7Yuv8P4XN2cprrxk0xdZG+F4Ax/PU5yrlXEGeRshtgAM3Rnjhn4MkBYq+KzGjFSghSVQm1dzP/vVbW/fW2wEsZR0vIMi0bZL6gTaLFx/zuI7XKdb8evxUmijCL9E0vk9/2G2fEv1gP1NmBAXpjbH9J+PZlGo5EbEzIkJenfM0jr7N4XOQpm0lx2ZfjoFF3LC5S8UOWrsNrLmyJNc8R+exM6xOPKfQoiG/CUkOthgpJzRcW/lycjLo7jSgkmNFkr+tK9IkuoUXV2IMW/dU3m1bK5JN+SPFAjDE31COdpkSgxVl3g15c+qNwnHhXNr9zTQ96Ma+9v26rRjTUWeblu9uGVwvaP0OWR/aw4PaZOpVcGgKt6JDXHO5aTiVq3LB/tA7KTjH3Z3ST4eTxDbdeqZtPXSMzugP2UAEMRzsP8LBeQGQe4PSR/OlNIrDONUc/Zbzuh0S1JcoFj8ZbQjyz/f3vWGXlX4CxodBWyP2eIqKPiAQzZyi168IVibtrnHzSB5HpwPihKV+gyH4fmv7AV3EnJnmwu7Jk+4OEX/RTJPc2ob0yDgs8VIM0l4YmG2dU1f3QJdhOXJJ5rkD+KcZiymUWYIU1kJLvUNjKAYwZQB6vCyK+WKsHOwEd0B74irerSeWBX+J+Y3FNm8iPpy5soX10XOk0at0glPO8VMe9K4fhcczgWkih0uhImKftythbzuwrmRA+graCFPvyDR48D961S2NkDbT0OFjQKts97dDAgF2AjhY9j0j1FeFlz8KqiYtKMCprlAmt9HKMZkszNZuKImmogxj/ZKp0QHeg6PVcPcRdyewfiwcduHRdmY/D9Kd4SZGjnOfdGfyW/b1rMAU/gDzseBzw+f6AgDYQCIDMh+XL7lsOaH5VxO9OYVcsiJu3wByhVSkNiiYdJ/vEzKJ0ULHnpB73lO/DX/YbO1vQzz2f+YbQVPA0fb8ggJ9UJGYypN+cY9KiQEqfhoUARox7RJgK8Gyu7QFmJtyFOK6Hy1CXKkfbguq2pEAMzLSxymjkyyBPJYw9ltXu0NjXEyH11L1KTGVGC2GeH51FVOSClbb3OGh6MPKVA1rhgbCwO3mEODohRG2hin5vEnT8Nhb1Kp91s7hYdbCdi2SUjiKXUnnL3Ye9DcWHZw4RSrdal1Rr2RX6Fc8UPvoXoNuG0RrXyLmEnNGuFODydfWarIziK1b5wVAwgl/KxELPHWxonBhanbPLoH183sHCgyv9cp0eSff9MLwf+b9V8x2sXk0jo8YqRYcyTLuPQzgZCb5ZtXhOk2ltkg2oJFZGiP43Glq8q1wpcbtQZLtg2ISHbegt0jkVwxz1tc02b3OCmCjXtXt66sEjXDMtPfgkzS7Zzw74IVtVS5MYf2LMmkShzfzP2l27ejFBgkQOwdZLshtGsMEGAt4pHv13KsSv94G6eLFHCpJdqECgxnMaHdAfcJmKaN5qmFL6qaExCfaEjNrxDZh1zXEMD++lttOXRHnxhs69w74qbisYhduKOxYrEym5zcR6WEX1Rja+ISfyGw0OXkWVvK+SWcpIgSbFW75ngBe3npZONbMocOxmQavbaWaSL8jFrn8t6UEY4ZkEFFuymwd6fY7b59W8dVYZJXdFDlsp6u3ExL7q51TTHJ19Oqslk6O2EWOZxRcvgfQfv0wlDvnP7sifBlYjUZ7Ofshq3/Ei5eOhX8//usjme9+QUOHbQVRTJJblGu/gx01VSwcxo8mGQGDBT6tLtqUDG/Q6y5Gf5hdjDl2jR14Cx8h8r2fMXDPqjvi6q239D7xx11ltdOV+5SvkXGOGk6PnzqqxEiCrtIHS+/RFstFWoa1N/Did2hQwjJdZpof7P+GW7IQIfq1yeAAAAGO+d9pqWLKI9sAMgtIygie1BvBQLxNPIElz2rlzKXvl62gc5MvHR5AEduTFRaNCbzixe0jNCC8hk9JXtEo2IKnUWuEVBFWmOQBgQr2J8RkkNiCd+hh835oXn3VqWN1yBDt5nTyn6akILlZSlQ3PTpqQLsoDXhqYgFDpK4ISsTpUi9sO4B8ZwkLn2IM2rp7c5cyg/+x+o5mB1Y1YCwpyB1TcCdb2lPIFsIAzQis5wyksDtAailsqkKDPDIdNDf/91aja2GsZiRaJjXzGNeuA0jhC3yrnd/NWPZ9hTSDq3DOoFqr9kWGrYS7aQ4EMRd0dFTF/3k91QvznTpv7v5I6KjAhVWOLRBKBrtO2tU3ZgFGAADMnVHG5t0f27Go0zzDmfX3Gba6pod07ZHpFEjqLjmNS75M9KY72T5cERy7SbxWttrubx4rHFJCDaqqxBDmGQqGNMRVam6StOqKj9BE397tl5CJQ0+BRGwXvSZfcUc2uLriVSNEGjRw9R3OQU58fjhGzWF6u5jOD2pgSorc3zavWPlAvNBJloOkjVtc9OYWHf1R7F25pwG316eq+aZVYzB99eGadvILop5AJRAPHPtvl1z+nIMeN+/u2LFix1QTjQ9XqxDLBpWl6KYIi4nleOBQDB1YzzQBOH5ApxR6nepz4G6sFl42b+DQOpgFwzuQe3vlB+huYNoW6IkNLAMglp1+RaG24sRNCQ/JZWHG2hCa8oZtBmwAdEWYfDkeVV8Jdwd04DNywsxmxCFm1c1LVvionth6AhJ4u9hqJoRTBr8nI4dCZLsrvLFGfqBj3jHwpzzWYp8kOHN1uVCa9ry+aWSmOvP+yZ7xUZErQQShpwt5RiiLyr+Kx+3yErualTfCfMDESq8MpA/aLpO6BohDUPDr9XWtli1/YD6SfjoJyGx4mBJMO4v68MFMVgXipShtwof3MQx7NDYZeHNtSBmlEP+ZH7oZc2ENxlCvQCQThkFui5LJGWxwy/dhHDj1OA4cKT+H6Wp/SajI95VI6drpF63TXJsedatxf8dbjM8b6jTxRvjpGS70OBM395FXDgjiSvLdR7hL6VOT01j7F99vyBvXMFrSEBw9SA8ZVDOCcq7KtEPirxI0xgjO4vSB/L/AdIUlLqldmBlFrlcyM+SWkO6ULARprFA/Hb/SF2MSmYVvsofRzsKLxuawz4fE8XJhNXF/3JfT0RFlVYU1HvVMp/s+HOd4qM1VhO79fg5xEklfkqDGFrm0BlWzx4AMZVQK9zAnscaCAOkWKCvSzz2E8QDqFy3BQp3ecatBOeX/UAMwk3tPbYc3oCrLozWuhMf39YYAmqdm7mIxzHm21j3JtnmlzyOcYe1Uuo+vPCrPs+57EK+pCoB1/ZLZR0TpG0KNBcq4Qn6qa0dQw1SVBP+1rXHPG671N+4HhDZnqY79uNCcU0f/Cj2UH1D8KagjMje50UirAua02/hKYjEEMRpJ/9xj2IgThN423h+ptR6D9RbSIb/vZzkBaZd0IzC4blfMRQ8OiAzQgOGeQNqnROeTWcVegKniBLUFV3NJ1JLb1UdnJR0xdKivUmT/VQipr4OWjTgZCqQyGRW9qNvjhTh1Z0Q+df8vR6AsuzcwSqznag+8wdKKHyDN0KFVXDbC1xD03Ul8y9vNZ3K7vx4omHvSyyHHYqe2o+W5Xe6Hnh4NOPDJMLa0vUbwoGB7sElOAXQRz05dSXMV1hQxuwhBAUUuteMIXICYfD186etsQHoR5PSUfxETKUH/HLlh9zxVSxIhzp0yltYmxIfPl9A4vvQXyvKJ55KFvZJu2oqOttPcgFZ9uyx2+7ISCB02c1AZxzZuAWG2Wv/2Qz7Ky1QwVI+nkc8UemM+2jOgG/Rwa0h4hGftI6MqJGG7jBGlW78v4tE5SoyvPl7m+CPB4/8u+VEDkLtmk8jeAaEgBi58ijetgLHzF7BI8adDQSTwUzvIFjecKGr53u9KG46xw4FJjZxSyFjQDLaY8WiLIP38EAZwGr5+DSXz/bfj3obbUk+ge3Yy7Zc37/A3IJlKNsYxu3dpHLBbAEN0zaDIY/orPumtyoBAA2Bz1RhBlZ9Ha5c96fhsF/kBQr53KCUGa29XvimSPUhAyZTmKoPeC97ykCBF7n+KJoypbBjtrWLL2HzOQxAkP8sEJgKM6pmNveGkW+9/E2uL7/aURi1UjnRVyZsXR5/JVpld9e6qYZm0j2FRnFsEmMuREr91503pilLe1VYrDI/X1ozRyXKxKEJ02ieqR2pLwwZ22nZByLCuJPBtiMlKt7RW4+Eei0CdNWl9D8bKbxBlTUU/Yxh2gReTdRSLs6gd/2l+km7bxUZXaht4+zIJ3wPxVIYQ20ZQ0t0DmrsrkP9g4fSXhMZNfbLLvUw6qspap9lVEWpW97qelBun3nMccoDZ7Lv7YkbrhAUHL+dy71uY1f42Ahh+BFKPgelGtlnlBODaNvlUXeIjCrkaVX07/45sjTGQT9GAz144YHgxFF+AzfYJ8Hg0XFLrH6iul/9fml9Ef70VqVtxn3bZ63vYzJCXWFb05nSv5V26uJa1E1jixNpfXJlxPGScrgHo5khiJ4dGVVZOM2L4bsQHJrKHik7FHb6dEKh1GAZpWCN5bqTAoTJrj7NvhmZ7vLhjFdICRF3kRE6rduQkRJIXVL1tuVb+IwY0GT+y1gL0WFRVan5bQx5zjCEsYi6TTP9CZOq3rcu8Got3thntkCU7BYmSQLI7AAhgCuyNYZSZBXdubq5Lhz2JL3nFscApmfARpsHxrXtZKBMxbUbimb3xf24CVUEhmcSVgTwm7E1uAy0I5ggvhtOYQFnwopqHU4ZVn0rO4S4rV/S4vX7TC8t9a304kGpO+2tM5KqtkZUQf5oNP3sqSjM/MvOuSD3FsVkQY0faT0XH11ZSsg810NR4OpCewM+Jx4yOofta/rcqll7ApF6FpBfwqtBfeJiKlPzFDvttl4DfegQXcFC9FlLK7hr3S3e+7DKspVfgsMiJ3HXbDM9HV4tthx3JVKHX+705Y9gLmFlZn4CIehFhB08LdhPya9ncm6YOpRB4IZksKwpDl/uDzy3peAB0hdje94b1gp8WsOfjpxnoA4erfBa53eZdzRn8lCex2bSx38ZoF98rZGVlcAl8fItscB5dMP4siiu6WGA9yVbViADo4QO+dlg5J0BnweORMz8/IwhBeE5zL4BXZMA+JwD3mBo2RAgBmqngQvm07dLf9D49b41hsq6NmvOTbga2CBtfYbkEdzqy3C3IsTwNxua4s/ajlc58nEPXi1v5DWHRuysiG2h0oBqoMiu6gx3KwxFREKmwPuQdIE0RLZip25YTd1RLj/zwqfzay7kan550MNWXkeaAoFBEISRcdIgtAI1acs1gZpGbCn5GWLcD5M/FKi/DU3HvhbondOsxklbgffDfhic6+Dl6Tja+BDCPpK+Auna2Mf0NW5iYPQ9aj3yJy4K1uEKW/IQ6kdqEOSVM62/vHHw3TYHtAm4c0GOx7hDrI6Ftf8GbFu5TfH+TltoTPzHvY1nhe7ll1LHUehOBJuuxUHT9Z/NkjHd6SkJRa4AbmHqN4VdExAa2+vlPgRvlU1obWfgTJy/4xh6SgQs0G+H8Z3RdePBK80cEnBOa1pisCROF1Y8kfCTWJsgaw7FkQxRMlz5X+tQs2RARNsAZwlt095+7LKKopV/mwi6nM6WGuWOZfQLYdk4+RaNO+qwVF88GE5pz50JyrPHTp9JntaELu/88DdbYyFKfZH3tljuJGOPO8PZmtM9nKEXh9d/C3MbhywmtcaCPEkD2hqF6d2JoZ8i0FZs1FKLNQEpN9uTHh5AJq0tzLV7XHzbYHSLesLIOelGI5ypiRl+VWyMkZnYgF8LAhYaH/qhfaasYVJrexllpcklHKnvdxJe9+Un0wli58DK3SYefCe+ZyLydtfVcaysHKIbEzydBwPJVNGYVRvaJ3t9Ntl98KiBGCwwVyIFBn847On6X+lA2MACtZ+J+1mt6dXgpPU42jlVGsjYAcngmWmyDqCk9PnKgwYowZqA4E9gt9MXh+lpXYxKAwY/YGYhlJYw2WiZtS0uHk6UbrfaHuS1Ad55Pt/re+x2xQfjxz9lHTBAIpPybMVk8jcmeLSuSG4ojZ9aihnY26sHOyhNq0pgfilv27BRoQIO6sC0FLOKLThVSfa7OQu5lU5wF7iy3UuPeiD94IjYIXCYJtWK8P+K8DTm+08SFTOd9lsyIa49Y00AQ4E763ywZi+Ynt0K8qWdz0JGD4sjJEGLA7puvh8qIU8V/0YbwHtYJ6KWK0OWGwADxm/ppjnpgMUxd8BBvso7VKkZdULrkFPqjS+NKx1tlQ3aQQ9HQYN+cU0OU/V9ZWXau4+28LUtr+duFeBsteESFxnNrTFaZ6PgkRjRpxIZcwHon9a0Y+2LRHVlI6N2l8yDi6YpIXVQbHUwTKonHT92DwvHfZMDW+FX2LsqTd9WRx/BZ56G19/5AipeK8SksO2oxcxPP/qwkmGRbOZHxn2ElVmLr9tZIGQz1vjgz6xrzf2+Z4DBSHxRoowpMGnociPUR5Ufle8zuKyVwPVo9Uzw7jfk+l892VXGA20OQ4v7nGznAn9mYGIesSTvRrd5RKJaKys1Em6tbKOwawfOvVeLLD7HUfcAV3nR6grhmXbV1MqdSlYJtOrAvFiyr49nulYV8xiZnxL7gb64Pp9l/jko16/LYVAJ95/1LepEzK95NwJyyhNYaRUm/uXEb8iEhld/vKiURbM9youQSJKiS3QQEMCgKceavzN0XTrFRq1sAbcB8Dmj0LRe3ouVojUnOcD7FXYfnLzGi49x8CFYey9OQHaD7v70ltdZGZNqjL16fc0WwKXA51UmpDUdrj74Z93alfoy7SdBBR3wecigDcha6QBo0eN55yy9kJ6fJn623VOScURIAsjn468VED5/Z6EFUErc7QHHBhTEnZhlXEJBPQBn0+7N/kum3hFLkJAtUI8UebucmSWFXkNoNbCvLsl5FcTsASl9vlVq+KpWWqiYMWJQzGDxQqthz2hRglCKwld6ulS69TRMMyLIztOCLNgyeW4PmcMsRUlLLO9MKE3+gtJvZRKT19ovR0aHXUGTsQCbYHkMx7KN9eAyIMebnNIcfU9VUT4lcGe3dzagDfAcKxo6uGmA7T+PPm7Nhev/KLoMiC36FeYG8qEDDDxJZcXvQu/1Mev1t2vJU3p43f7CS2eWJAbHgIbshvW6Pg0EjqwuWv3wWfx+olWJHopU0yO/qk3BhN/ZJHXWwt6DNzMsFMuq7zAfsAiD1PsiZkbAN/NFULR0xS+f9a2lQvOcPOmIXaY7lKL7bH2SKeTxdS0Rl28VcZPDaMVOjLmFJiScv4RUSsTELpthJKvBbgb/Ojj2fC1/dXQjMD7UlLhKrHRu3mVJCDEP5z60+ecjXjaTMzO4JiaeqfMqGwQroVp2hD/QaIxhtarU2Qm3tRsxWagi4b/rR2GceW2BW5I0tWOuEpRWsGp34Xrhw7QDq7O8lDSOqUQDVUSXhvv+38z619aJYLlBkXe/qbSaJR0EyFkz4teV69yrveSaPlLO3IOzQTr4qFfRu688HSRSxnYBMs7B1jXLT7+gucCxgrZCUhIH8a9XDFcBlftZzG9ku75n9M4CXebjtt518uCJoeZk6eWfAQNp7vyO9CHLNrBdGt8OVS18VYOd8l92NamN5IXwIELx1+4PkceXTTiZ4F/NB2cer1CoxTnI6PWq942Y3vAVCrcFkMJWAJis8SSATcZoATCao8sPqoR+CiREpORw4DMaR7HQhmv6ZXfUfibb21DN0fCoiB92MKlFFcQMGvCs/8D3XQKj9JuTrjFZl42K3U7UmBmXDiTmrj+xSLmazky+c0ajxKv62dlefd12rVOMgk9PIH88gDVbY2Pf3KUi5acG7f2Hqq4YxdrpVF0F538idJGNKn34jSybqB2yzWKvAPdasZH4EMWpdqFDL9fqv+Mu0Wy1PKl2PV/uS4S6C6c7SXe3vvHQPyV6uaZoU9otGYowmTC8Ng17ydh0KtdMCv52zHiyAwjKAAkM9wU3dC6iZsB7vWWfAhhIojEVcfXnhDUfVC+VUTB3/gcJ/++NbA3CyMbWJ6TvKu07paacYxC146fVWxynxC0Aym2GzFs00cCqTWKD2oStPCvSP76PSo4XpM96ULXG5hbyI6SwwuUnaODSqu8K4c3Q7cDnpnOy65RfCM9Ym2DledcgSRa8CO+r6F2BzmHnmAPBLcwZLdUeCfIsVPgLZiKyISq4ijGNtGyW0upHCI2jaWSnnmjCVqIwr23T9mdVdJzYya9eG8+3y/s33jRZC8Tmjr9A0mY9/XH/ET0pqnGWVZo1oHvboyKB252FW9Jns070CpLUoJj9oEc94U8e4RYVBHK1cEDNHM+3MKjyXBDFg1lB+22vOmaq3qXzsiWr6dsMDvYZU2rGtebKHchtXHnZ5N1E7ujUHod9R0rqiuP0bz8saKYoROCpvWgwwiJOaDYjSzFIacUX5CYhXBOsXh8zSNv5VlFXAu43khTMWoD85U3b7yUb2FHQugcuM9HGqm4UkTD0wYxrQGFEyBB9f6Qoj3gXh4v+mTJe1RAUjhOgSMx1gWei2lSCAJMEmH75yqsf+yEmWlaDFStO8E5HoQZR4bNiBBqVRAMXW8iTWtQakP9mjaGz7Z18uWOHbzTCEjNFab8Sxiu3jC9TLjfoRGshaFlA7Sd1nV3yT7SidZEWdtO/9akC/vSjEM8EGryVLiLcN79LT0xBA1eGwk/DcVWQDVyKxkyUR9BK5lS5bjzoO9Bi8IeAe2gppIm7UcUywkA/y+RTW/vwCbQCaEEgUdjLeY6szI99DVLHow9TvfDTzbpE0CAKBFsD9kFvP3o3Za+vBhfR0nyluwqYn+xbhbenbmIX/xoDB8f0vWMNmzqHdTQo3R+iaQUTJyk7FRtf8hqTEB1qMJ+sgNFyQwVeLU2XO5D3gYzw/W7dGLuJVAhQMRoDLPGfz3fN/w+1NGUG0veg45HPsNycqXjCWQ7Swjwcf+s361kwlm2krP3k4cNwG1KUTQ95bzQMo3/FzKQjZfgKvWqqVWbVh/hWhtwbctxxJCpZHpCpnoxxxsP0QHCsriQ/SEW15+nxwI2uy1Hx+X4tAa3MuAY33vJhiMbo4/6thZ6PLyKgBJCsHXd6Ox909/SYs2PRXSE7g+5U6jqv2na4ae3zfMUc+R4iDNTjoArPscKTlznYPygjhgBEUl+2jelT2HetxCXeeDhZztqkB4nx00kBy+BI6vNCd7s06V+ymwztxEnl/gb/yma9IqSvexnV2Xd0kIR+FDNpLJZ4jZHKdy+wfepqPYXqvbWFkLDM6JbPZElQ8ePcw4qSr8s9YxMQ34kDVUUGmXIGyepGHjDaPZR8DQVwnQp/Fb+k8BKAgBA7kydYy4NBmewGGLeP4n3+e4osuV2093A0keaTCeN/PLcP57zbnxFTHxq1ZgYDI9UHcybzulWihtn8rro5/iKs/VCYDXcVfeZwxS9EOd5UHzylCjwtJi6Wx7EZ3TeilKDg2SXRZZm9uhoP2mi0vO0O2fPFECh1VupwJyrT9jFu74FOBqOZrGgQe3MMB8aacXbcvegXr5C9J+1VN734nwySyS8wXLB05ebsMqqBASvZVAYSu2l5el1igbhamKaGJZXbkaLM6VgMm49FcMZxzWU2MFviIWCuFpNFt7O26EWMQTVygehPVdxkqSRhau6xhaKkZ4G1+lIbP/Dnq9SpBJLDOzXOUTbdRVmZPS/hdqz8wrsYY2Lyk1MicGiwD+/ChB8U77KryYb8t9wcq0mcHgxiIAYN12JTAaDZwWSFyDFuf70nAbPgYBpjrlCvk36DVvuxafK2G7lSl5YMgj6XDa9RfYKqpTT9qYDTIwbW/ms3hhwSNvzofApiGePN1D5cqJ5Cdjt0Is5uavXS/fgqDhD4cr7LgNj7Bmj4WjtXYskUJ64luqSbEVCxu/fUpyIAbEwttNxLECVfuxJrYSFEHMSLS9+U9/iUv8iE91GQ7fCklG7Z2fZMwbwgnKSkeZEk7WHQwbBOOF4hlShziWTWfQZBz4Tv/BmkIdFtDMco6PFdDHNUxqGWgLB2sd0HUZzAGkwTHO4mLbarOB8fwsEPzmPXvsexSpEY1b2epuOQwSv/KBgt7Owk1i7hU7J52Rav3iHe76HojQKO91X9k0AD1XVLZrz/ld+RWncZtZJNGxVdc4blgZ7PR3/2uiG4FMsmWwKynUkgE+zZ/1c5v1IxyAihAxGgY6UZmuEj9FsGS7qHefKDmPvxngqL+Cjl3AHoT3fp1itvt0GWK9S1cVRqXshWdIpxlkCQoMFDNDRULQb7f/KYIhMAsBuys2FrVMwwjKTBwuup+CHmn0AUnuSFSntPP4b5TFYIx+P3WCpywsz89aNKOzvXy++b9OG0IGBy3cWsk9r7HXNBKCupqMOeCL7fJteg/Uezn2TM8U0nzYeyvPC8KJly014JIwlp7hHBwUEawWz8YCQrfP8K1Uaq7dkcd0gvEh6yPMQtkLQ/fGohz/Shry04TUIccPVkU9dXa4399f05MVTMjux885VNrn2UP+CMJybdrjE7gn3tXhy7X7AZI0TZXMJq3uslJgb3peZPkguSefuB9YziPzHQnxJuxx3iy5Ij2xr1rqIVXCcLUtePJD0lVFaB6pwgV72ca8NLiapflN1PDSSE9KqKsJu2PistjoTVpOnhfhPTOVhg32/1U46nlSGvobuNeTwefBXgTWWePlSPZXoipy5snjg/jRdxKTLK2NBlHgehF7lE4ohX/UxELtF+dHv7Voc0HbfCjWC0MBUF9feNE4M245S0tZ5NJNabN+KdtNeQRQhrBJCltdicmYdAaU6Or9pWTe2ned2vi2noQdZJM+FzV2qX+5khJxSIQhzOBM5GW/potpDrM8mT6P1WungJaiUvai1wzqRcphRqRSqDSKgOIavanSUcRYKUmjuBWdRwU3J285qGQO0B++8gdwSwVH06lxt9aWC+82o6gS14cT+ityec+HRwWe6RO8hBm/JYX1bUr9IbjvVL84bqtXiqMSZDCIhH7MW6fvEKoUIJiFzKYBHMZ/r0G6zTHxLRC1m+1bO8FjCTcjHxmTXFYVIo21EtO1RQVsOaWo6t2cl1o97NFo06cJiH7QZTXhr8dMpeX4f6fAGP0p032vr1T/4C/AG1XklGUxDuWYwz4LUfOKGuK8I9JfoVs/BeoXx/yx9YRZ/SSKI49sfGM8eSSTmjDreyEDVxYtUsUY4buKMfqb+ezB8KBSeAU0latpvzL6lnVhWgKNVlOZBPvPQ/c02lY5PSY/E35Xa7qNdY//6ThighfZvRD8oAfkCkWlvDs9pjx+JeNHQ1JxrTSrHPcqkvZzPkpMT8pNyshe1+1fSgUHwawYo3gtpImIDARsIuAkhxOQZzFcYB7i8ORMuagy09Y8CtIzuFPGoHZUatEy9+ala4EOMZmUQttjYYD0BrnqhQwbHSdEY+BgvHP1VJfTLd3Hc6PWP2ostk2xWC9WZHm6iwWh3BfdWiAzO1uX5k6Y/zBoETMJVgJtkP20pDCUdbrYIi4q7XW347C+v8ewrtgrzxCyIqssbSqstqiimoRcD1OAP/oD4VCdPJeaMvClt7i+RI1Z1VGo8MVBLXbXWbkng0X3SlLnLKZFlmjoThB7F+vRDxm181mF54AUdmiu1wQAr+JV86AJDUOq8PYQg8qf9mmnEewvSJWc5GkCfIMetBuTjaNNfP5O6M8kjHv9T+pddSEOb/L6cFyON9AbujMz8vDRwmA9+YBK9korL8esFV020NbmkzQTO+Cu96T8ovNEh1Ms7wnV/NknIN34LcTy6OiPmfYK23V54rlvtBH8af/eppj8U+PIh9c1akfJmsfytQ13rBJFjRCsVXuggFM/kb8kL2soRYLwmnV5IN/hYU6F1vUhwBMCWEGyXggJN2WskiYd2cWx22VCmyWY/Jq7E1GAakQfvO6CRmgxzndx0XlCSrSjxVi1StQhV7V1zChS0DZVO10RYDaRUITuwll+BE659OcLQfq9MasLIG3YSTf10dSa9hfx3pplGDt4ilhpzm+xVv6oMCHOHDo0CHwknZa/pGR9CQEuK6NSu82j9pZFmFEn4Omg9xZzei2oI2dua/OUeQIz0w4au1ndbPn2gpCCfnIMzdXxkrolXkiDWCSf1SsJHqY8ecD2GnHe2bPLQQ6HSdA41kehhv8po+EI1/JqyqWftl2JmjxbEgYrZyMExE/7YFY6Wst7yyLkerpmFCWO32HY7spT/SYDPJcmSxkcsiMYacz5sGLZfQ5thOLe5cF5ZT0AdrPfedjyczTxSRlpX0zlRaveb8Cl7Aj+sGzrvXi3yEc0UR3ITFYBCLCvk+fTVwb1xWrBe9oCa810tf/HiR5r7IfDAk58VLzZNJOO0Z9ruIvUjj9b3deZSOneuKzh1NA5dgjngxdTDUIO0mJ+WO38qOkyeIpdIuLiCSNOVz0FWXj7W+Kfyh8nFZOnlyPiXFrNpYR4Ebzuyk72786H506fxtLbRdxQnGIrhSgccdLmZKwBO8/QhVUioGGJIb1e6wUXKo/A4Ph5XJNFGIbIIbZDUHzTYap+RUFXLfYO5s3Ni+ZKLJb1b7zWqo+JJNUFEmGj8Gmk8fB1H8Z2jzG7PBN+mzz+hkOCRTR4GRsThRVoshWO3E0KhaELA4M9MzJCq0OpCEg07t0+WCRc/nLNCFXo+1DsY2qNuFih4oLzgHQ01FAPcmFDx6HXYp74B1vP9YACIyKd4RKbRAEeR+Div8Ra+6LRWnaycE39EHH3NrX3W+aZY2gmi4S/3BPXU60tRNjWq1TG5xB9AbmHG5n2q0YVfu2wD0XX+KTm59snnZOd6qJl4tBnMc/wsAXmPNGjTz1zH2I2AbDsBxEYraQp5bCHCgVcbgDtZIA7IpRVcmWFbLp7Z07Gf62bdqkbgBKcpByObqcoP/PWSgC+bpersaOlo7BUEgg23ly08LDIQ2/lOahfsTQxqjgiSPuF/95H2Bgys7/3Ido5cI4T0ydOsdKOXZjwAAF5/CEwec64Tm7vhiVFra9s7uc4THD9ejrUdnJt494qNU6Fza6ngwbUnsJ1pp32VXJMNZgNuDMdh7ulKRWNhqQ4B3YzuolczXov1Ci6tTd2FRi7TpxEUwG8olrSXwZ2ptUoMc0CJmsKwV2rFZGqtsv5igdNqDe334W0X+XorrPslC6gDfeISZHWpR03OFAPoZIuJ8zHeTXNbSd/vu8Vrs0GZKFgIBw9f+hbo3W++2+LxAWilfPxQwQIDu/NHSbQGwR2FKDjl4s26V3Ynn66FSX4l8ZF6I8yw3a0j+vLvUCnec7D4+QrG7I4brErqtUeYOsNuwv8TKSpVyi8AqV+We79hql9z9vV4VC0dwTRk247Y02olmWAH67+bOYZIavZDWviShKmgI5iwHMcs3hhQ1LSSGsFvdSWl9QhLcS/RyNpukQXUhCLKrgAeqcuTP8BwwPCcy7H96HMDKjV6/2tvsVrLSjLRkPVINYt8jewCLShhcptCI8Ln2XQxVnAZpaWZ8lub31nxjOPXD4WfG8m8FJuaGVHGxu8huutoTuBTI0Z0l3sECmYo6QcwBAMzklu5aSKwuWUHeXSJZBsl6zMI+WuR++H0boRfD/AYl17XWeFr8oNPqAc8CiphGwteoSQBRFITRPdMtzz9zJOFDJqZ8XbJKWk+2k4uu4iiArdVpkcvpnzsp4MJ3usUIl7f1xmr4cMOBagM7aeaPc3ywhtqdUpnX7zugwCZj7pi3IS+cpxwLHhHhJhAFHecIuPQ5c937YyfYObASeFj67kq4O54CMKECMH8j8CEblSPH85GbKizSA9EtI99wBp3jWUcPd9Lz5EDU50GoAY1QPAYP5AbZmTBCbRU3WrvYHo9/vWpR8ggqxfFnGST5NldDCDi3uYqDIpuCfV8r4fle6TJ77wFgDdntabTnbSktMt2NU2yeJjBs4CN8AwigDBwkjW+Laa39c/GH94bM/1pzQht/xp/Ez4MwAL9uvampOhN/o5Yqfto+GU+jhSvpDu/J6UZHoimTRvoVzK6s5o7icCOYYAE+pFN52KRj8HAJagfySXBNLhVc7LlOhNqhxO+b7GG+ow36dwB9CYw82fvTQ5p3TRQpGj8GGeMS3KdpTFMMuHnMlAqA6CyLxrGwkpDPb5Y1NNCGCX3Iu+8iRRbpRNuWMjTnVEhojuymX5GIN+LW9/E2W9V8dFjImq/cB/HXNf0s98RHjxGbYMeo2GUdkk4qcIzAtrWW6iQSrx7ChVnPh2F1XHe3ScdaVMXuC2c1PDoI8S0PeLFOGdk1ntoDolfRWD4nxk1Pi2nC8btbdZKLIxKcw4mRXH1ADDJVtx93wLIVkrrtDGitLOqeeSjm0gqafschIqOFiHp4zyr3pxQYXxmDs7BbMvJLQCSCqYqAGv2pJSnFXBEQjEfwalEBFNfkUqBLY9LdwJHoNeZQVOgt30e7KJqVFrJ45R0oxX9H0BdpIoCWDEhlnZkOh7NU7hr7wZZtVCYAObJtO6ccrhEhFtdZ636y+KyQMO5Q52ZvI4A7B6vdEt8EMJ/iruRSH6oEdJfXnfkTPcXOZ8LEQVEpk96NYdtnX+6S1tY2PxvPqxRYZnx8gUrHpHBddtVBoSfqAXGRVEKT18D81S30IasyWtZB/9g0JNo/VaJaOZATLE8cUgdTUvrhgRVkuYj98HffH/5mUlZW2lTAEBp5y3GRUY0+6mnRPk4sl6ZGUrR+M4lCqzmtSbiICBotGxWSnZRrK0Y1e9OyTmaJM/6EBSx47Bd1XwKu0SLu4crBBm7nYXYURs6r6cGyFFl2VNX5jcfd1UeIjyPcz33VnawCiBlZqdEGs+hf+9p3ZxSI1wvG4eKEAKAmkqsIWDrU4dg9kR2Zq3ad9aoa8/Bw0Qn73hAwZwMfW17AMDq3D4ujJbceufE7Z1cs5FJwWhBGxT2+jD0876w9BPZovC689vNFuwLtkqBVD7mdqKXbLXWBFOO4rbKfnRxmZ79PMCSdK7zwR9j1yQg2cRCZqyE6c/AVKxWo3/VK61VL15MY24tnwWlMbt33z9t1thKuRbZ1Ykphx1WNk4aaloAkWRN/B/BCcKtrfxJioAy2DDX64VEa/FiUdQoRkYo/WsO200D6YM/txECia2BdHMvpNVv26bmAa1b6zrLKrAPsdgvjI7IQf9CyXux2F4N6Y+4XgCa60BjOZgN/WJcU68uvo+tPY/qsVGPBQ+9MfQqe+RSOmptY6QMBOixRXe6DwfLSSfiU1cW+90xjYWyJDcwwBpqosUkbOU3zLA+xCjFXnLGVeDRdjNJJ5Zv8mtpz0arRJ50U4kbg+EkHbpZuLoJC+P3FpK9yy6LeYqbyj+H9Ma3ZXFqjj7ZWlh1g1cbBFO+fSNS/I0oGWrwYSVF6r50Z4XP0xBFwXweT7bWSZ9DBH+ho2rv/zeaX8VqX6zWPtv9K6RD2MP2lSfPptigePUsaKapSl86L/0CKBDnsOLXVWiXuH+uEiQVcBEecaXfQlB4K+4aJJCcRPSVmtsudI4a0DeNcLZTG1Eefk8Tb8A3Qg2X56WHcxFVtn5qUaMdY8NjPDkbTyqUsNNaE20KQv1ufXmg/EejXUL9UDCKuY14Pcb470kjq2iGzeJtABalFpRdnHDdaKyRDVGKZXLFIsKWsd2856XJm9ytTM4aYwjYCOZ/qPlI3CD6HDcIP6aA+1uy3I+ifR4r4I52IXusBi1q7I5YXXNzzh6ZdKBkUOuxT6/gTelbx1EjfqDj+nKe7Nn6Z2dV5/48jVyVDwQ5vv50o/ZKi5IBQmUWbzkgwVdiX9KothaGCkwZEPIKI6huNarpd/Rwd30LwpusFPsGBJLZQY56F1gF3vhNFIP1Z9edsPNz9dHylulhJZhAL+S63ecEo92fDoRmh9gwFxg4hNO9zTjliUdDTRDHolaQCHLGmV43oZ531KiVnq7iiVdmyyqbNqtOMmfXJPJ6Yr0VdqSAzVKMRmm9ul3RtyHvZMQSdKYIG6y8PY5xwPlsCOzQioSF3p5yfwh0+/V/PY7sxORynio3iAs/wKt5/0toebYgzr6h19Edpim0+rBXPZ0IM8h5M94fOKY3XzFzRH/qlKzye1WkEeKMcbKxcs0qtpXT2feMTvlS8zfQT7G8hDu5oRrAoBl0HWA2scYONquQFvFPVmAkUkN6Bu56/DKwZFMCe0yBn99Grl6P6v/t6nhlu/GaT0pdv7IsF5D2nGxv9z/5CH8qRjk289Dt6ID5AgZIcsyHpQBFmesmp7Rnsre7qQ0JYvM45nV5qTtz1JjJjHFnlovOT1Gz/mSkS7hAfaZgz3UlmhudSujq7BpReeztCrj6TZayCGtBtTsdI3ad3TSTh9sMTkG+H8ij/Oaj8WlZXJVaPtVb5i1BhkT9ok6L9pFkWqz5piO+k2A6zW0evxbBVio6PuUVH8F2rMcpdxqsT+bteox5RH0V8TY7Tcthdf49gA87eVJIUIH4L9q2MviaMbTzPFY9/svd/AYuLZ7rrK74V7D47tdRmGU8LwaMBoZmpTqJDIuUT9RxnLtfZckaHb0ARhA41CXwV447j8ndaCgKaXdyvl2N3CrbmezN2CxXuVJmY6nNfsvNl66aht3d9/C1ZaRRmreH5duwc58pVLh5ltvzpYTNIB8eLanKGT4STzPqDe8+dNCT9vDYfF5czLHQ6Czit0pcwTOI20ChKPhtlve4hYFSc/0WGs28dzJKlak3FNshXEM7lOBf8mLi05YDGmnSTeyjYjG81HH5f8RE+jt7HDd8I7I1qkc8AZsnKhpZ7rNttOaSj2lx1yabH+5RZC8P4i/i0JDJ9951M3XqhyT+sdqmFvVQKphqZW2JDmAvZn+CVrN9hSxjNs7+2u5JPK6+/yvZccv8O/kk9oIV2G0PObc5TDM8MDk8RaYOPecbKoYW57VO4ba8tWiIaNHWTzC8SxFmtME5Kl+p37fsbmn/QSUWTHwYpw6/GoNwhUqKziNgn29AQE046I/eIcXl1p9qAvVQOO2Dj88vyM/1uM1+CLUxVq3Azr8O9yzNUEEflJq85+UcaUadeeXFTZQFvbrTks5kcTxOG1Jr4PVbjGkdqLFF5740gWwlJeaH3Re1WQLHpKKS7FC7USdnWNzbS/hOUZzeRWZJ2AwjS+PJtvk8A3fi/y3OyfB9VcYOwYgRt30h56llxo4jC18xmh2YXCNc7iw9cwQZheU4o9gHtzjusLZBUzRUUkviljz6fGi3iKndxCADzij3+Che07hRQpM53Gsx+ecaSGMDFz4nVdyHyuxfw2wYmyWgM+5O+2n7rUJWndtXB/AovpgEmqoHnz84Np3+kJNhs1ZnMKi5sbiW0sapiJn1jLwb28sKzxGDhvoILwi0Rh1sEx+wxMDKIjDIfgPoUIcQhWs/RO3ZeYAjmBgfLEnhuYHNviu4lIYrYgHsCypH4jZRl/eFguO+8cQ/9B2ftZ2ZwVF2jr8aKzNtOmZ4gZqXAIpG809IXLKMwUV/lYgeKJ5Tc0AVF/w25KBuJH2grs5sWR7tp48wNxIS3L7trvJls1PsGHIVeJ8pez4W6m+RsaUgS/6ii/lJxqWX9q80xcfWdsy86ttP5r11dhLdvAYgv8kF3S99w67WZi6E4j7d/prm5aQ+c4o2MEgjtcS3SxYrNhuc+1PeG+2RNh3LOdNiPk2Q9Yh+DrS6k+q6zofNBFn4w4wdJMZ3OaywC9UZ8R7hKi5Rc1o7yLCwi+8Vgv1hr2ptOf6DJlZHZ30/OxGfuQKasJboqEoaQHvAJneEYaTxMUa6c3oRcF3aX1uqrydSs9jDod6CZKNznEy2zGSeSpyXQA0FzO24tejHHfvcHuwEeToQEpAvAeb0ak0alFMKi+KH+vuPa6GPclZ0X7KCrcpJFfUOkjqVg7rVdCl7JpqL5JnoC3cXo/ZSsvSr3W718TbkSOR2jwOnzpnqTkSVvyFHlMLcsVhQogPQJqSM4V5pPUShfo3W0535Z8atp+g6brzsyadybr5apTsudds96k5FWcIUBBvqSRuvkg++SFGdouMTfmBup5/JU96iTT4+pWUs4DidncyrW+evJ2LUOpXQO6fvRbk9Np38VmKTf8xpYwQRvonMjaAD80A1PGGLDuq0FhdxQ2D6Xet7gpNPba1xGX2NqAPNUsnxgOBVFBZi1XsAa+3QmBCT+dM+d1PVFjeOhMCB9t/Une+4HUyoYnDt9erS56kjmXEDOwFoWajU8cCf+ze7ODo5Eic1sYihj5H4qvCrBAifR9FtGjjpkP13NYEhrZepK98tRRIFkXiinwiWvKOLRrEJXCR+a9HYgsLII+cdQkCc9kl0xbPo1z5QVpKTKGrRSUWIibrrBoQfc3Epq6AczxEFe/8U7PtqmFvo0UHs+jR+QrOQhF3u1k0X/E0qT8urFPfqjcli85quyYHQZ8Y0g/TEMMC8S4zJATpK+K6BAEM6g0SOFlCRk8Qrdavx1XAHn8eQtDAjztxh+AbVOgNKnkDZfj0NybjGvx+PW0q0Zrs+5CNM20GAUj4dzbgbCoK0S6fxCW7YGYlMHLEwTYaVWul3pmwqqncbif0quKAd1HskZ/DwBvnCQT/kWqjQ1Q60LSrweyteSNOR+pJtxooY63ievhstuAVT5pP8o8UjFxQjbeGDUJPNZTxOVY59b1nDd/vv7jdQQz+E6hKAQKnXD394B5GuYzXBUizlf3DbmtWRO9PzeoYh2fK9zcUO+CcWCJV/rnCMsU7Hee1NN84keUqENn1J6EcmkQ2mWaGOfA3ndF9JpzGL1nE3/NZS/H33lgGS+46kX7E4vX1mGG3Ceb1d0LO912TZJbHv8I7veMGjr3F8bl3rEh4nPLowCp1d/XxacmyfyJDlnM2TSMtqw1ZYjvUgaoUmwy7ORJN1Q1avvzzB7ac81KwLFBzsIAMuTANemwFHJnMRmGZLE4Bi+WVNIsxrmtyq3q/gnzNs2Gr2zgLxnd2cbh7hLJhUIhqeY6SpJtPdX9YAY9SGGRcEKFNph/VOE+DjzGnWiMpOqIxRjxAjTK//TlzdjlNBc2vOEd0Ufgp21PIesFTQXstHsHk2B4ZYJLoYpPaEHkjtDphjQbsAUO2OdaUVa8vW8UglFH3+KkHc2OYyPKakKREbl9eU1vzoEYQapbrswSRlFzpghIuPii2STeLrUDXj1GuxiQ28SeslcBILXBwVuuGiJpixfVon44c8LddAfpFFSES4qjOE2ZU4et+tRMsjeftzKXYWoDqdbATkykN9wEOhtNOu0zTJv0UeGehjr2kYyIrBdRQV66F7RBeYMo6Cv6W9zio65zw7YwWrgBG/R4fgu+8AykGVAfBQu3xZVQSiy1yoWf7QhJxgpCns4WnaHOxJXl5l8z3wpCBmJ15OKYaZVzjFb+tx78yPQ9R/6dRJw6T3zXl/yR1hcW43/N8Qi1DVTlAQRjCFaULh2iN5ZOblo8DHzyDLrY1J3RGbPDuwepZOf28rGM+BsOgQvj+mhkhjXr80y9eUuUT07K0zVFQgHXj86JY311dO31Li7XbYFI7wOuPeP4XamMdAZXk0qoRh28A5PN1pbNxJGcHZPXoTgTjkzGg4e6x6VGf6Cz6eXELeGIgThJ2yfD68tYpLohkL4Pq+VasBjLoqsEVU7SZOxkbo284duIhMfdE/qVKO7IKR6JlbitjpBKRkLb4SNFvHC+sYLm81Oo2c8PR5zQcbwAD57eqvfIJXiVoIyfzr/V8xnCJ2MMpUg/f4rdtbF03/ATIDpQchoAAgCwhEPQ2oKsnrxBxJZ2cCpjxLIT/UITyBV1CIysB86GTnAyzieRRrcmpIGSuCgDL3i0iL39bT7TGPdnwejAqecnixzOyUT0Xa6rymN2cTJRpEcKEczsev+K6w41dk4x5Mf3TUzEbQ27cHvK6CIntxLbUGXOCygVI7TtAr3dTEGPaFffYT4O9FvGHq3tQYzeppxTuensTNPUiiNOj6+RTyql1DO0NFhwmvj1yvp6T7XG2bEKQS0HDGjeFT5XgshNo3fgs1/8dC8wyFLPY/WnGK4+fxXOC8VrWXH2NjuEb0Gm+BpVpQ2JhXxwJviJ9J+TtZCONzijrmkhrHS1GUc70j/deyemAiAPdR3sxUYHTqwgTjXDmtS+MwOQlZUQ0y4EWBvf/TrQrlr0FPvsRjb4bT9muw4ZQ4paoc79fvQNq8LKo0iGK7GEQy8FVEpRowrD7f6LkHdNSS5l5yrR0KSLi8/8BLCmBp9EjRL0k9qr+lJmX3mtRqGJH9T+2+tEVk/gACLdgfqZAzLPH5s4hmgSF9A4zQG36rDt6qYjtZMO/8Nn0W+5XEbWyNxLRhkmogcV938YZ4L4E9gJL8VJJhTtBX/ap90InXO3zGe5acaxFdZClzyDYU1oMHRiUbOFF9yh33zietaGOKJ9BJ+xw9+M0SBVHFjQNxSlspkwiGQiRi58gFyzhCNfH1j4yiouSPpNQJAjuBjSiJDB0KvlYue1as8AqzSExRE7i+j3SdTvtzqYyXEbpcptI4wbH9KXYkTVSTBNRAXaWqoBd7zvIQ49PSyNuMik9h8A/fsjTZH528mczN0D2G1dkH5DrREW4sKiVvoemN+xafck/qq5Fno905xPD62eDGZsMKDLsALPDlAQdvKall21kPBpU67NUyAvDZIOdDg4AN3uE3yPZk/EvhobCDsem9T7Byd2YDOUu7hbAomjqA3bYtkOGQXN9CTbPFns2hX1cD1od2G84+FFkkykxXmg9u7RSH3uSGMtEBgmRcMM2Bzpv4b473vF2xO+C8jTOuLi1Ax176hGegH8a1CnNCl5XtXLMuB+AGQFrnt4bf3XwIx2ND1GKRwBo8ApxWEwpdSn3eV/ofJXCzm2fd6hyu9DS23vP02Au1lpxnpGEgW5nIdQvVehYvonvRG6hRJ0XG07n2PreEhbl1z6ui/B44WfwP1kv3rak5H6tMqRQXnQ89k7VbHayfkEaR3Cs7RfhabXIaVXZI+1VVxSiGkLxh0mgXGThsXIEjOH5mSJtQ3uJC0tABAMC9xHCU0lYT4WdYy8ssHC6oOxHHB0/2fjOXboBasZnTvXooLaRnmuYQfFIqNAC9cF0D6YQDK4NNBWu42Vc78Jb1axG8bhvaRy8m9FFRlG2fLl6CoplVK5dD7B3YkwtU7mV90UK/RztBZ6lYAA5d15cAP4wtVEFkCMoDN4kmvkmBtQyEBe0QoW6L6nvlCIkGaQHtW68FFQz+jUrTgwpYY/9mCdbz61VnlfQ5vsCkbsJ3rjsoj9OJqO9bDmuV2aNLBkBcRRCB177EE3XbyvV0ljLbetPG7aLQfxnaLAR/ZeuifVe7tvPPmlzJkmsYfpDgwgtxi0iwemjZbQ43bV6E1UzdlVXz2lPRroH4btdykePrYK3R/HZ3fVrMKfE66H/ulB5fboX+SilVkGwgxSLywmjWaSXuacZX6szPVaclj2S1Q29R2c+PKrxUCatYWfTu71WiTfuDt3IUhqJ1T+0mFFa/cg13vjoqu33dO/FQ/H13s7prP40WdHU0mejMwztvxAbio+eGZgH3mMNbciBHdAbHSl4MOSFqMTzz3Tt0+Z+XneQgefRzCiyjNznCIOCTSoeUUUPU/TbrxP3pL5vvYxcbhIsrYaWnvqgPQj/GMsbF/NEfZrThPZJcOO/E0tJ32XxKOwZ1jjq/KI/XPIIo8ds9qyfcC6D5CPR4gflubUSjMlC2DELfwff16NawpcaNEpuqXa9K5e/klOHZwhGFN4NkFIQHtLK2KoN5HmgZkZvBcBmFLgI+w+LrK06VgBNLo7z/aN90PBlqKEdbY5eXAd8ujnZyA1eWk2EO6Odvq3M4ylD0fSSak/EDpFVMKhnZDUR1t/wvXcS9qFTtqkg7h3C6PDDglE/Jv1AriSm1NO0x33DTjwFXKD3Wfpdm2W9GVZPpmpo+RRLKxT5vLnbdG8F8so9DZFj9odJJ2UUmvEjqcZ7P8foQjD7kd5QpTUc6G9g+sLsgWNh/BIpLWRt5OuA3USuEjiA+eTGAtOGa4zr2TxKvNhTp5PTQMfPYyi7ZUoOVqVpYvxOPuyJUYM0tvAoW6omafOIpzlcrZXce4+NfPUfz0XVVXoJeTd7gITin3U1J/8ppMEEMXFge85TjN/g1hAkyqZbIamo4+D7vdKYPbbhWSKS+8XR7/MLgtbdseG8Pz7MfqMGLFpGPm4MwzzjN7Oagh32eSmdrjhT509CVJMOdbK5gUttC0huopsFQ/tFCijs/bmtME1pBQrSNp/tpYu8Z4HXLBWv5QgWA4ez2hQ+W2NaJGYQ09f9UCI6mRJNFat9m6aYqm8sSNa30kM1W3nOq/8ThqjG7qiSUf9dYlbZmJ6h+JHBuN4OC/vgww/Npt5K+l+RsfcTOBGl7giy7AxZtNsRKf8QF9sRZvAlmGZxEHXJyA8eRxohNDaj7nCg1le1rkEAaRQzAqADjL9PkmjOp0F0eQ5sgNLVUTO8qmrjMbZvEmUaCjO30alWjNrOut3MVVM+6dKN+ytdzts0QjAsZlKTl+L9tcnQSI0r7AR11cPH0kRU11dMS0LA5xIfFC4jefKZor7Mr/nGICy/7vU3XuboOVZ3T6tSw9MaCSrFjIUqmt4kG7+OOHDmtKimy/57kXpLRS5HMp54eyDofVb8YjTVSQkYSqMr6uzl96PO8ebJGa2fioPVG8lZk65Hlw9Qu4y6djYqsp3QFHE0c6jQ5fIqQfkSI79HR8P7XjrNjyj1j+jpt+BTYrNEZUUhs8ooqNoKT44cuNnekJa7tSNXBOIW+Bq2gDAWHyX0HmWnfRJ5nbkCDk0oPDOTRyeaEj5Oti2Adv4z+6OflshABP6zCHZtLaBvMdJT7AOgYsStGHF11/uXGbR7SBWgP0AMkG4YgriAqcOhEEb4oKFO74LBRKVdJQNUnEHV0WhKPZtcdcXdcKvF7tRgxC8gI6/JaJyzhM6M4sBdRjZIF0tTadJzLrbQVqb50RDXtKpo5YfT7AG8e6lIgfF2lQqY8VMtqz63jMpJRtgAeCblCfv/ZyY9Bb1kcovEB7BLh82VS9qvveHqW55DcvBqpw46bRE7NABD5NmwZalOMGEeVblS2qHRlJyFu0+UxxsMZ7ouGW3fudZxnjAu/oqaPyJezZgxaIh9e9ePc617Ad15HJBMt4+Wz1KqEknWrobwo1+hcrgxT7W+wFFbxq3dgsHrmDek3pIqSs0eQ2vOKTvlF+oDa3BYHexDSdNBWOodaGDhjJ1zotV4thJh/a80j9NcMVD8YqFqUTAeB1SdgSk1ZRu8oGqYWYPdOGnn4mtdRCQvd4cOLQ34lLKtYIzYx4DQeruIECP8BH1dpMKoWW1A3Ww8cKdsBaMdXptM01YxVB1wbd5mmyv0cOZw8l1b0vN+d1nL1RMRVcnfsiOg1+U+8bW6xuqwFFsPHumuUkb7btgfHaJMfWTH2uAcYKbS6qgYUag69ENVmZ2bP6ntycbO4+GXXjEUd0NEB+IjYXb0lWLGjjpKNISFc+jmakCcaIbe+mSHrEUdoWliNb2GEucUE3v6d5X6ATG3pvI3f2t/8Q9Yp63FDwweVgz+T2zstg/n8ljpTOF2PjeqopQOiR7QTc2sljteMYQcIGZcYyFHiPRHFHWxMdBeiy3s2tWpZ2MKWFJG7JBlSOS9F47LZYGyNLlMjstx9pt6yJAGWDsXofZqybfc2EyJ5ZZlNU9b0CyE0sGrNb8cB4TFb7r6O9B0VXxqP7Qh9Rc9zaj7kzcjFGl4B3oPU/+bASMKQrxHhABZkDKq4OqtKW0ka/s1+nXxOgY3QrIk2tpsRFPOSM2Hf6mzoAOqGFnmj1McdiRINyAzMAxXyCCw+tARuiA1peDFAau/TxTwNcyPBBrL38C9XjTg6OIvZBS+Tm0KImWPLhPBjHaIDITyGytlKBaJ7C/1lvljHk6Et8fUSApawPoRwGZvh2ZeRUSXbBaec39u3Ya3V+Bc0CiQWZydunJXajSG4nZmVnq5o8xmaVW9Z9+y99NV8MYdCu7eyJurQzFrs10Jp3lYicf43dJE2MqNSZ1WEF5DDPwqX3IyKymLs1f7j98hL2XNMPcWSTD6MakRWfiJlm5sfm2xt7Ke4kfoc/m5Ht8zcUIi5zlvxlGB/ZfdnZkH+SMY3ktmiOug9ntYBRbYPXxeI2BseGjLBmLrPvGzD2zGbxI3S+Nxw9hoXreLMZqHSFH7Ygd8AX9qkomo0qRhnVBVy4kNM4eDTgWqVOG/jNYg6EpexkKspqjWWnMf6ZchMInFMr/2nBLMJH1ZVmn35u9GrppZHt54Te/cFZ70Jf6vJpM3zNqxxvs87Ec/KkWteht+l7gWd1P2CMUO38Z6tJMxj8/LbNWF6PN/XlSO7PhiSeosnfrLfzJ/NEwdn9rxL80ZZVy7W7ooLI70n9XL+KWfU9bS6lqpSLQ7NFLo08sKFOV1zFa/wIKwJJW5n/mDNfRlZOroCnNQnS8YcWjSsbOwHklZFxGXwpX8+piBn5gChkRagfcosVJUw+75sq1rzLrPWTbh+iSwaOTdKZ4VQw4CDDXc9rJyN4uuYt5YOuyHiJxodr14np1van33/f4/PUpdDvAIqpTRad//147zvSKRdG/Kw3OU6GsA3J7P9yNd4C6NaKzjDelCjPhm44x/3vaHkzXwYGnEcqJROdJDBWIj2t5cJS3sUUfcuvuXHZCfVh/BqCnUsXNLlDMVUOKXpgyznsQ/DRTznERjXXUX7eo/MsfaT7yOrd5AcBAWmF3GUCq1lDHz4mkAwGPA4+mLhEmnqnRXzTrLFBnsrUqaPoVmYjK6oZVLBP5br6BIQ/9fshi2Tgxop9stQW8B4TNMKg6ozdVPR5VmUo4zyTTPh0BR47YT6IDsHfJ7JfNNCGmuBbqy00csulWo1EZsw9qsGnruiBH2vbpVkPsCAh1sGg4l+Fh1lpDf6S9QW7gtM3Nn9STPS6TX1Rs/IuTjgVMJt1ghM72f773xie+ks+wcpadvOAB7v5m1iCHFwTooiQYP/YdmrjBlzYYFC1X7zfm7VxGscfTR25Ma4aWI94AheKSYEp+SSbXMDkTIPeDh4Kj9TTaUX/alBnb/BaM5d/JqS61bvufh/Z+taabQgujEVgZaMwMgFNAnJpenSyhqL1BjNq5MZ4mxWZ6aVJEpwuhcBtguEy0HlMCsY+BSwMsfW5pTd/egHm5gfby8VfVoxo2y7t5eKvKPWFNtXMy7zng/3+QSaWwAIpoWNgbyozZtff0TC7XGsei3UzOH/cHyPfW9cOefQCdDzsz4I57ppgw07YIo0eJ5C1b0AKho/TRjjEm+953c55xSloyLaHn9K2LbWikeyikRoftCGPUztJ1u7fyXx6466AfDgFTn8q6X8np3cAFdnV00UnTh1Jz7dFNEKv5ouxwUnmARcCs9M0M1cZn/UuZitcTR20YcmipdhTjbx0L/xpOuBywLThqx+hJsoFXaM5q5S0si8TvyIQtRnW6ITo4k2TM+bABAzxFGK4kDKgZLuzwGUKEkuW2tUSPAHoGDV0ValnP5s+gaBZ9z2tPzWkYXj95jZzSu4przYB/P7s7C7//4pcV1FOy77BeDN7tdBRaqEDQiHfgNcB2B3pbxEa0RuVNvLuRInsW9RbPOsUx2cakjYAy1PfreccFBkpB0ccqG5R6vNd9rYvjZ1F2Xrlt2O7aypZrYMD9l7EBL6II3RROqvdDkCVYykXNw3/aCCCEA0NDqjGA65D9Ukuz/W6tPiMHkBvHlj0dIAIq1xV8IL2MWxFptXIonXO6e4UKF2Ml/fFOfktHNaRCMOqzUKHBCqbT4X4B8Q9EKuQsoT4WMGNM4fAsJWloFjbP4nVHLuHD2N9SsaxY2++EzmZzWELRgNGroz7JC+QxBcydgp2+lccvveVfvT6Lj7jYokcExbQyQdFu6q3VatpJ0Rte4nPocpGXRxd09QF00wf9kZfYuiJvU1mRtkFSVjoL1Of8WMiABjiThRKEojb975rBEtbTH/BY/Z8iKHNmGilQy6aLWfE8UwTlutVBkt0xbgFpY3DWds8JztCXVfxPGDGqSCzAB26qX1qfBvE3RRjMJoRKHeEAeAKCtmiO9uDiJ7eJ72xbth0dsolj6sGfjRFpdlPcorhjNSQQsGGxag0dEnJcpILsdNeMOYewwy7UTRG9QZ83n3KPev1YW681vVNW5/QwNt+I8dfuq03Z+KuNfmej2zkBxZaLGE1J9swpzCutsbc8twS+qC2AKSvW9u+Lvd4ayMWMsS9msthG9H7qiuuvG4yP4aX1NuAGNb0Og/VmKcQ6WdVj3lGxZ2S3/vJqPvA5pl8X/Yw0x3rUkWUNT/kDRN+kLozROfuZVChyDceQac45f1wr47aUnWbUBxSKPPXQmmTHYoY1uTeojMKhUbz/O0fpSYhO2/3nCXzecn4v4hFre/dFXuu5WArcPrF3VqS23/Qvu3Cn0EbFvagUgsHgdwwFnNXemOORbLUGDbtm3XzN2/ILWzFY5rQtMru3l3WgSiRK1l92ath31grCnAuUQxi9WjhD/tfjS/dU8D9tr8q4gxwjSCXUugPfowrtNUUn85HE4dzFKgNkdix/vIxkFXfxIFskMKGYk7v4xtZsm0zX4PoBR1v8o2lu/FVvyHYsaeX78H65n9Vvb11XuBIF88wVFQUM0DPaCefcKUnGWdDKwSxhBq24cqGexRqis34yRarZwWR/9ykgiMIpzHeFvXiG+C2VlzG3THjNV4GG1D4Yp/7KCpC9Rk8DxGZ3Za2mIIGU9T5MlXfh3Qto/eOnZ8oPQVMbtAx3LxpHRIyP+z3dLUVEy8LVrDGmRUntvn4aGGHia66berMSUyLBsK5HGx9SaLqeLbD6bbc4JvcbXZxmVoF0/89AQbqYTwRWFLhdcmDnudhyOGx2ecaXzPdKobda7FdW3rizvEuNNpIKtww+DPozNsZNJ4wTVfL9iLxRRdGY8nJx2mXTXCPbBBVd/ePlTtQJxl1rjQSO8UepJf+wWIK2xCg7GsTBpJ4g6dHWqXLQscFwpCnqtGAggbAabcCloHsXiQJ4CdwMf56HvffLr/OVMn+AVrU9ZT0fXBM+KxC/ImgeIwVuL6GbjdCW4TlEC5bFCkEBqX0uickFB20xx7hMPYIxpjbvedSlGXyCRtbpHIIHlmbNRAQoH7tu7mG3xMl5dN7C5dWULOz31HzJLNfVdWETdZxXBr42u6rETZdMhleAxxqxaAeXIZ13umoYE774rTwSHbMA38EogWeiQn700QeQz7SUNFzDtTix8S1lQs/uicxzisc22dlsQzMqQwm83AdwF7pf2cd9g9uHFQWpF++ug7i8kxKreVSsi7w3qRZsaCGyOLu9J6qUn4lOVNK5x2pR08OgUiTcdZ+3kZDT7XfCH5WJH/WZaSQ2kyIsXuMuIkil7EMAnzw6SknG4Z1DYNZ3DgZLJGl/gBY3pAFLLuVtb/Rpw/zyFAIVIJJ45xWay4xbZTG48bh/sCSa8cPHZ64HgTteCB9/stNA3hjRdNdD9uPvJWPtdaRgjra/V5lGRrvTxWUtInAC2ZErYrrqFIIFjQmoujplx2WhaUftJ9HN74p4uO5huNjoGddKyT/ljnCvOyzqAoDwx97chMyjTZTaDcMl2UOgsoqtuofmbDcjvyQewgw2I20DrZUr36jX/iswUWkbqNjsS0FYy5eBExjWd3Vn0ZdpuCm9JD7IAzUZi7KjEqrNAwTovvhNI+Ad77PKQQ/uSnV0IF9x7bVDrVONi8rCN5x4CsBN4cjjZmYaGrMkgqEKZP7y8HIiqAORVyLhNg4ZlMHryTOedBgJW2IcmrjbqZq9XKWKB0e2+26WVmY6/xgLQHkx/cHyrBwNo8fkXJgFIo4g7BIzJVhuLtz8sEuwx1w68+UQagWauoqoF4jdojSgAOuSA9L9c9EGAV2L2+rrm3rRVlZPQVG45HrncCb3JZoezzlDg3N9UAdlcgmKSVVE3O+o6gDOPWvoVXa07wVHWB4VZ4wfYCzk8E9oyyUv9gjz+QQ92T/ZEGPnP2mi7AiWPBsNIxBMLD+cwCOg5QU4426jr/RgkE4bcyfpEZiDuIeos5txIGgoJZK6i5YgWF0VUDr9uBStunodgj9dc3lLWaarCfF29HhcrIZ5WCovPt9RHjALjK8ozENgJsOfDQ93esKfk4lfx+aZiok173Lojx6D1NkGFLD0P3XFS2eiHLfydo3SWuTPoWEQD19jD4I6PibiT8fs75Ra03lQTlclCCMcl84d99hr/tYPswOBpJG79nPhB395EI5WL5ziCQiT36L/OW0urGkHmaAopYedxBv27bqy/Qgl7qL5xoucqZHEkJ2U/w48e06T80qA11ibNxlh/NdvreTPy4hoe9ij/MXtCqON2t/2xJjAB0QwScNsjdecUgeIT56JkDd8PceCjHIexD081G2pHnibINUYTp8kPH9Q25GSDfZ8B+Ii0+k3p1YSvXVJrlK01sKGahIwC9vNw4kRr3GISzZZeeWtix70ZLj+w99LHzeHV8KQ7W7HIM8+IetN1M7OE6t3lOYVvqsaYceDJ2Epqt4Gf7/gx8o17z/cpdfHzXuxa9icQ7I//jvzjtTtDiaWK4xLXZPL/W458zBjRD2JVlBudGps944Kd6lb2d+9qVovsY3z7Af1fFSw6oO/LJb2c7OBXD+8TWuLNLdDWHqd5327CYY5KmPQxyDZXdWrbliMitddPmGaH32iQkfavd0d+++UCsh1Qg2D99+ocZeyrZMrVNeuyFcWHxwwgGNneJvuskV7OoPkAB0R19QW9/08kXu3PcKtGuhxKliXMPcuedg8N6GrC1i8+B1LWTIpilU8yRCo81ZqkqvHGjR1nBXmganlv6o56BBaSRO/uwCJyTy4XJc47OF5ltNLPaLkbLo0mulDVk2EcqX2pKwIWZREn6Nm05n3umQUMl8+r664bOqpUgnIo4Vowiu9z8e8VEAY2+YNlOmFvQ0SFn9prq/XsedJGDgC4A7Ja4lJiLedjABISWAbsTsis1sZ2Uh7BxN5ggrQbAyDrqU7Z711dpJrrFcx56lSjSyqqouSnXyO4USzZfBmZqJmTBYSaJlk/m1g4iwfkSiITGP0vs9NFPMttMp0apy/2u8vR9Qaw3rG42RUYhk+XK7tP3p6o7NuJdxw0Oj2aPp3DBUx+Wcj76YgmWX9ENvhjdacOnCpwWDbx/nDAkSnedeDuRXSo9tXHwOG8fyGURy+6VT4Tb8YWd+bee1C/Pn++/Dz32gkq2iGYWP4rYE6L51B4xLegKt3tJRRmbZmJD3ltrN8vxZxNjNFFUMoM6dTQjW3Ovn9RT6/jIlMEriaOLRMsul1X10jWEbg7crAsem3YZ8C3bi5ubXVdkhOz1zqKKAf1zG4t3gFZiyTBaqEr2ecRNM4zSsmwHUN4+vzZPQc5qaoiRFSHgOzqnFph9C6EMTZHIOYL8OdvV3NuoUsGnYr+8tsJtogWHb/HoUa2sg90ml801tp3S6FbaVsLXJBlxpmDzo5o4HsHVqJ/50XIbhdxz579ODcKmnQLmp3r18GYo2lpQkjy6fLEbA7wR0zVjXOz9jskKwL63ucGt1oe5+VRl3yxiQv4GkdG1/EGwpMpDbLcO5FGZVFqwR8zKlMPoJ5ueHuZLFoLzu+W+HDqe/6J+jv82QoDdh1WTBxSNzLhllpRVh8349InmRhwb4wM7Wku4tPOWgaOkhlJ4kLzK3V+386P/ry2UJQZHOMl370YosYFDfu8tZawAZr0UnlaT9WFog6a8R5Wemrhlf8RALD/hxVRFAMfSKoQE2NdE86Fih2QjrfAKe41xnmjPxA+xq8JcEipVSIyxu5CB6oYTGChrfZy7A6zJOydSx2+znc9O2bXEyR/2ezuDP+ifJuqq0HkCEV2Qs8B+uiOG2Jk9GdwBslUIOYC0H9zoufhL+H3yNPIcncws5+a8iq/ZPIqwgVSj2NSzhIXZDv1KxAmvrbZ16h8u4kk8G5Mvk6TPFwiKYAmVZ8anFv86UzBOcy9HCwr23jtNhBw+D862xYyVU3KNmNThnhb+neTayN8WfMxTM71H7UpA5/XF9ibgKUwbxKwvZyNj9carm66jkDQCB5IcEpstFqbzO0DwhtkmRnPlFWvRaTjq0eXOTAGm+GCNFpCKgBdTAkUDqiAX2cmmgJhLiBp4ocX9frz8Hhqo9d2PxYDZsNROJICHfe+aqBQ798/isUpPOhUcG06HpwI993OwvhIpSJiugXhtybtoGUpwoyOu1dnFLhhlc60mwGKgIMNDz4cjp+ANo86iA8Bn4z+fMxISUyFOuTLSSBqiMjYEv4m5hsC5eKz+GTaEZit5sWUaoX0byEXbi6In064Itd/K8BK/YqNZE1s6mp1MlAOM0n77U2UDNAbWzTAEqTc//wAZTxiHHUCpju55HLIlX8T32lss5P3nsnmiyGg+R8GkSeRpWByKuHCOJoppgjkpM49G9fSF9xA2rq3wELF2sV6lvqMdiT22P8Rqr3JSogMqLc76v5yoRdYaxwdPf2VxF6ME+WOfTef1KGZennMHp6UYZ9hSFNI1A3jWiMF00PD+dK+fw3cO/eDIJ2j6R2P9lF1cqw9ldPKBer+qq5x0zC/u1f7gPHSggraIMEuLnHiLGSPxYAbOLKXscwoYvDIzSVRyJ7soIlr2Tdn0kzW9FCA48F7FMuU0av5oywDbiDNEXQdPN1G4vB3WGv58DL8tzqjc2m1V007k+eIT8Z7V4ei/9BvkeYHHGiVRKj1vn36mVm8+poIqqZ8NOZpFDa8P23odRNumYvoH2scuncrX3rwDkCZHEcWyNfCtJzvTN6fjIiP8ifdmq//dfKAzzvSgV5uJ4hrCRunEbNL4VMRqYrHt3hVwTgZ82fXyzy7Lt1jBBgdjFp2NaBocT/0RKcvNoCT6+G6Yjz/VIRos9PK/QhwxYOwmsMEPCphTDoZlWVAviepnlGbUdL2lZZmNbbk6qn6Y5kreYkBbtvB7yhBlM8UNVLTgJmozwx9IQUbiogRpDkr6XsUKBrGgbjszz+h5dvrxZrigA/ESHjWufrtPV0LLN9To46BW0vpZPrJ3fObcbKPxhmnt7ZYhUtOcpxzGKlwbr1TP1dRN3ysf1NChwYEfMKoVXS9CtoNNazbqL9bW5H8XWcALT2W48jFNOrGN7BPunmbX4v1zsztOr2s6qN0JE2xxqOKwz13J40ZKNYMtzYNpkxRsizFKn8nMS5nYHTebD0UVqg4VuDRdnag/spIy/Oj867VL/Gq9+Cq9DGxh5xmYBy8VQ9S2nbL1SVNzsVWvseqCwb/6q68/PqPK+H17RQq9W278nUhINPSNn7KJAnDYhJcNDOY2/VYRqt0k44xQHHNzFUHjZCVt12Hcyk/B2z6OtJBh9xbZfJakOZPV/fepL8yUcBvBIL+TMsCI1PO0kagntFMKNqpwpPLnyYfUAXiiWa5+iWCo+OR4GIKzp0ImH/LEb8m2zXdMOY1bpiFeyCyD+50qrjvyHOno1+51kIzGhUBVr1gJ0OBGaJ3HUt7twsiFltgwRuW+qfpgZVDemEYMRzx8AMW5sPb2i2esTMPWMPXUe5Z/ySCa5s+p6MjPQK0OtKnOesGQEt02GU133Jj5P9tAnNdrNSbmHGGKtRlHi/hhWmexw16tOwIn9CS0r1IZ2TSAG+KTu44ZGzc/9gqkdKkUlKDPD0NS+Rt0JvTqU1TJ+My7WDMNSzYqLT51oEg4fmlgODxxkaW1nf1IJpacRAVwgo8QSqEP3dEVcWPG/IFjalKtm2lQs58OzDrhY5jAoY+O0bKXI5eUWNGRiw51oO6cOtWWBkOiPpKZg48NDbCXzhl9SOeRJZMYEkRcIYUWfZ/9I3kQgbyiz4cdaTaTpGOxUEEJ/Huc2XVGKboK+spxGyZJVASPqNUWqACzrSTTUKkwKVIzFnX9k5hKsBDNNTn3vjChJfJ850ycaL8MvvacsELYRdyZLbWDpSf0qbwomBZktrDosBTylGUQuBNE3AJpB/g6TiNguRHkrQ7PRjcCxCMQRFUGbyMkr/7FeqeIvZEURbpfZNI1XgOYqk1vLkqZQm1vHdYv1Gf8u221Nik0+YOyrXzmgRfzRC4HZSpcDM/YyTtCWdBOcLrluXFR1aEZZH3S1SSMvUhWxx7Rcx72aNV254br5Oo2vHGczv6RQmiMkBEW9cSSfgFfnlsWwlGlOJBdZ9mxpYPUQ6GS4rnWGaz3fdO9kspB8P8guEA+ttwqUOxcZe0LL2DnB+vYuLv5rH+0H7SlsQIWRz7jDvudYRVWjN4dxrT813Qc3zMp2M+xu0rA7OpJrr5uPvqbLJ1NCyDYoW2hoz5uhKEGNyj+i0QD+eJBQWoEB0RlTSNiNKvmwO81+oR44Nz1dTlqxrFw+KPAIcJUEYIp1uxdQSxfPF1XGUSnWICJ6Ni42i1lrddiuIfbFhuAhVU0XXrRVtHb1evqfFc7BqKsKqn1Q7qO0Cw224JsHSb3w4E0Uq21ghfTSm5noJAgv2XMeoUjJMN5hA+9r7w2WeAWC5HAFlKyapjSBsaMWUNnBidotI0Sib4wDoXcSTnuytd+c0ZzBpqztYss+WJPuWUlcQYit1DQnM5o4CkZSL4TdrpFnhFKi1V7+RoB7qUM4YzDDYiNCsGzH5wGJzeC7DCLOB8kqwVELEijHXZFFDr5FhE5DrxlYnVP5TjUog4trhTvWzeBsPNK/z8YFjp097wUje6cGsjb5t1Cw6fHqlvxlWPwacvW7N9djJ2lP6MRl5orADdOWXr1XAYyS3sFr30fPwZRRAJAyKGC8yw7HvgbXpMBiHrJais8qrIri0tEdl2Gon835uhIQhnwYsqcBcCB4/Tb9MQVfxb1cU59WYhppv+sg24ScVTAWSldudh0A3lMcTyhICOvIB0/8KOkpH7INDhm3aUKan/S4LhfiEXRXDdTe8fdH9CuTBl7gAVAgfKgKAtwq16aEAk4sL1LaEgp1/OOlstQPZL7BQQlD5nKoICSdcjoQL59c8C7pvGo+CSUTVYvXgo98NIzXo09+GoxtYOJCLuqu9qOqWr/aPSkdrpqvNA06uLIzOEu6b001PAmRiYzNTvN/ck8Ig+krWSXDLmXcoGGxA0N1OET6IQRL/LQ1UooPsTg+NJTWI865PX21mKNXxI2n2lCWSaY2YZQ+ssn0dbkJUuGic/8HMgbgx5kOrSEJrJNfTj4sfzpnccV3Solv1uk2Qc8ObFy/IT1bqiQ3aySGbPD3KEtOVTdQ8hO6czJp1odXCy3mmKMtpTTtS38xKZ/ewpab4S9JXDJSA9+B0QJenzpApMCz+8RTMmAz9IoXmhHHXckg/OPghEOiB0HZIhXc7t4oBApoA/B8G9VHksqT0EEtNKGfkGhMDu5fXKBZpRpaYX8lKCa1UJkaSGt/TxEzUosxJXcAVMdy2cEqypFbW7SE7GMbFkE3hdhBwUEw/DDkowe9lrE4hGjJbUbNAAQrHji2Uc7n1bLhfDIOm+TVtPoDjdZLH3+FTTC9ZFnx8wPXBuBG37DPVgwd1gH1o4/xSWbGv2YcnbtNKEkhONt6TQm5br8c+h9fsxQL/UR+DsqxWIyxbC6qnOtZ3Q8bR3s6oxlRTVXcPOxf3fMWeYd3w8tljfDPs9lJHA7ZPytCsN53doeq44gvvcHSxuMuIwRkG8In23ZsGg+7+gjE3C34Gyua7MpgA9yPDBzNO3uJduNCogM3nW0apUvsW+4CzNhzUDa78jVwqMeNp7FbHMCzLACMHMj4M+z552JFNVeSxb1HZww6xGAm6NB2rMZvC96sXLPbHlcjwOX4vmQV8N+bNkBREVS3zvSGGcKnPpq9GXrwnZXb13VUsKNp4mdpPl66cHbObFo5QJP6+g1P756hMJd24zm7tMN2rCyeF+0XMWdN0GGJSfvWYhyfY3eBgSGV/h5ss4k6BJoRJ5v9aRW1AORk9hKucdRuLAM8TAGqBKwXzUXZEpC2PlTgs9YG77AuDV65CyT9JVEbZTvCEUxIuf7It2vMVt43RZCUPYK+f36PA1JBils6b4V2JuCfBVqXcAOAS7YQ0KFJqPt4nJxXm/tgq9bJUmcReO9ODf+a3PPVZcDfn2xGorY/NLeOv4rV69TynE80OlKuVRoT51dFrVH8lNn6xOop3kituwmFGJGSANjHvJQmVXhAwZlUNi6qpd++fa8IpTLEDvqkPW2zTT9Yljatkzad/FZyhf4kz40CmO336xpQoQO/Sq2cF2+UvnkaxMYajggztTR5MDmvgzCrcMk7q3oGf4+540QxdGmba50dPeXl9HVfMJiICz1o2jQ42nPiaJI01DzVMcDt2gqbbykfhb3fykRRpkVTr3mSqJosaAMdwwE+zNgcoIVE8YVHAWllRvlOnznsus2FOg0GaMnxzdz6ralMaEucC59Zr0eXlNMkAPltSpPRhdJH+SlZ+M5UDWpyzdSfZHt6DuG4jVyUs2wxbAC+oGBlY8QkOj8NAZTzWds2A2plI39ARyESqOMUVGfK5qMZSbfsGZ6BphFQN0nAefWVaerygLx0KpswWGOG8uxYa7XZ0coZ0K5gJ2n0MB+SMwcYRN6oE+HpOwYS3dK6XWCBj35QHhbSy8F3ZVdlO5MktIIRtqV9JYTqTuVfCattAp4rSVeeFgpDJXNi6hOM86W2lZo6g/rKQ8rHzzQHNJYJTgaSbyH+3ehyXAcTE+KA3MdddfVBJKihMDZvl66E1mMywWpKvr6HVjr+Nwy65DfFm2H/oZNrKV+DIaErGE+EyA6577dI2MmJd/TzVXiZOjhRQKzvV0s0i5wJKJJqRxxItiZJzsh0/5smET2iyK1DJ4p1s1EomsDEBs+jpI/wgpFffyZR/ASwV35GVVR7Egl2mo8HQIBvdwOB5WD8xFUOqeZ/U93R/ArzK9QEgGqlEZ92xU/G6k69c2NWaRMtt+5gS/BcIMQjfK5wsVVag8celeGlDtJv95B5UyDSZuyoPIYhwd2uFrrJbi8eJnFrucLGAyQ/w3wk3lwAXT0QBVVR1AZ+PJzTFmzJDdMnXr3F7eHV7Wc5ngxmOyovQzbueQAJD3OMi02vqHGQ69fax71lWIyQlOeaO3/xL9HzD576hN04ZGJ5s4H96Fc46YeuFjKHRbntTgdrN/K62HC8M0AYWNzPw5tQWnZxFQS28JNMS61K5snLCumUxAzYBPi+x/sNjHXjCsIyMbXkdFMvMQfriknr3rN/ZDN/HgU+cECdD7kXUoG1LdI9GcZat25QknGQoeuoVlMPRXW5WY6Mdf/MeRZOJJYXXIonBX16dlZsZung3D1UIMNvhSwEOKw8Jgxxo/s2F6R0owp/MrY45xd7ap6j0CcveuXnrb1Qbfs8CfjXjVeJyLMP0MT6JojB3nZHd2NRpWO2C2MUiwsAp54pXpSxLV4FXKsJrhjqGSlOXGhw6wf2bOJssFfvRp9Hl3NrrdslsmnaWOwUT/j3euqEspJvjVrYAz/zFXcK04+R8xKlfpeNAeTjiRiZdb27yPniD63pVbFOpuKhCERnhEeWIreDB6BGtPKshl0Fk8Lqp75g949KLb52/ow16jPcKdtmXNuKxgIIaX3GWAXExxPie2EZEy/lN2WWvDfKmdbWCY+ai7SJKiNNAuT4uS+tYGoU7qQb8bBJPlz70IOmncIqOvwvLvuT03ff2TEN/swpCjz0gUnZK47XAVVHMbpfPSivM4ZrCPGN/wwjpfDsjhVR3t+mZiojvbftYClxH9Bufeg7SFEFp36Vn3TwIemq2HWEtaqAgWZJCCCUU6Fgtdyk+Wzvizj0ar4GAneLdyR4T0+Yd3ujfqLdpmn+RhwUaU9MUYkeCgLv5H5Jgtrx3jVdoaCEF3S+cYUZH7Vna4Ak4rhLzp1YJWc4DJEJDnkwZ+e6i12kNBkIObLiv4FGEf13Yom35D4k6SWjexK2Ng1DPBssEiQKhxYsUaKZRQeN1Ju2cepLFOpjLkNnRf3Ra55RBaNA31dUbe1dU9m6f7JtrYQll+25lUOBykRfj7SowWLJZq998cfAMpt+rG1tCTj4UYcVqjJsD/hn8eq2yVvDQETks6IA2G2L9XMbMg97XGFGVNJabXNwYsibyatjnhqYppFZ5xldc+e8b2fR+wf1gnt5dnCEsf0NhlEnuo/tn3x9g8ZDeuozEoBrtZOPlRtUKB1L0fqM53STv3Ziv6SL7ZlNM9fsW0rW2p9vwArrJyYNbFiuQ3SxbFQbY2Qu+aD7lOodtOXcmuoGYNA2GsA7VJ+ZDq/rfRyBgeRD6TEJl0BRH9mkAVu4ad8lhhoo9LZnSk+mhbVeFQnvKERkN492FRhQ9uptUl/OgXiniWw1/CJUA2B/ZtdtF0IQCNJUhWjkDSKkE3+xsmuNk4k/tG9mtN+Z4cJfqJS/YTSVG4XbWmvTdvkr17ux5l/cLd2/S/BXiW2nN8MFyA48NRlNCIU/aDKce7zQEqBv6iCS4pxRll7XtLtb5JyRSsG30bovykM/R0HMtxWev19gvehxHNHLsPXyi6kBY/3X8Ngp0ef9kaeY6f6w30HS7BhKyom4Lym8wVIbshkxJ+Wgf4GanDSbA1sPX5JA0Zg43LLtQuTgFVsWYI2vCsVJNEtCl7ZyHF/EKSDl4GkJ6I7Boed6WB6i8wW+WdjpWuQoG7mhGRFxdW2UlaLw/skk+uczbLLO0gDs77YB3mg37KfE94yCPDnWMQbfcEbBQn7miw6rWgSC4vGS6RuSF7fVE9OP3KBn/6nbnvq9GzbYa40beRRbmZ+Zlx25wFfECBCz1JEw14BLWJGLwWu5dgHLun+5dIsm0Iy79A1HjmCov40v0LI7B1t9eXIqUuL1IRGn2aCUuNv+Qb60RoVSwsPPLY01lj8U/32yy2xX6TwLkCYj2LfDuKIhfLpnWeClOZNI976Ly/VLaK6NsXdQ81PYhQTMfKpLcPios8Oz9SQrngq7+jGI+sJnXYVqyheL0Xg0Zq496XG+5NrZ6QcTVX7F1j4Nszr50cdeOA8gwUIJ9UPyndf8yyo1XfwMi2uxyYYb3G/TYReV3Ma0F+mGtM16mD1S9PX6ZpKfcCJAKlcPE850ZqldbuYhJ5WuK3Od29U0WNQAGNnBbTX7oV/HHY9rNT4rheQSmjUewEHibh8Pt5eVi8bVDVc/x72u1QyVl5YWxegb1DYgrk04mOB2KT1/uQPHeXLgnf1fbs0cykfh554SbTIFBEjxQLd39crNW5hUXXQzXPazQ7khJL7k6YZ7RDIK3P21+1yBK2KAjotGtfoFeikIdmVe0GrbJRwXqFiXH3sZHaRNtAholxLKXqZXVYXuq9dHq7XXYkeW47tTTUyD5WN8ZYNtRG/TIZ7zf48gbK2vpNDEfFmDO3eBeYXpl59f9tDqEs7EsWNbd5/VgCxGRazBAMC6Splp/yyiMXLyGBCYo0WXbXHsrqKbibOTAc0a5YJv0fM+RkKcA5KenGLEebnTKM9w/Bq9TC/LXVGrAFPhl7d06hhPHT00PLWDcVlnv/f3D5aK+XZPkGdOcUA0WSN3ihhWBgh1JPw/x63I2O3mTM19rMMcj1vDwnOY/sIvj4iTLwsw3MTVlkFkwrqrVYcaDctZuLQWcmlc6E2yDjUOsy+pU+seAZrBTqR2uxijwS3q4lFOoLddJBBU4MOKj/aly5e2HFCe//WsBE7kiWp8YJ55ZwothqZXvIN8XrABsMT5YMo3E+F1cJC+EZCWEmjlZ/bUVB8f8fBtgLa3+L0nIMdDC0RiczBWh0zWjpEmsW+EpAgQ+Ih9pn7QkeqV9pM3TUnNd8hyba9D93aWrzTSN1T9kBHKXXWbi3vtcd/Dvcw5qVLqSyx00zw/byYwNtJchYyC/c0lton2VvK3fss30dgh6r+EglGUQ+evdpg5vFik1aqUY+PzTPlSfxfwEThf2w+VHaF800OqbwyOVyGLi20c5IAaBKzuXQrVY5V3Jf2Xn2IJFUi04Q6rKrpr5cCvg3rIgyb1OpLLUBnsIkAi0LYi/vHlbLReO9klNnVQ4AyvEqtFMDdTaucYb28Clwo7DuNxo0oOrUESgZ+cI/ayq5zTIfFbbVJEkQOt6Zn7g5/t2ChG0JT/GYxXJiuepWthFJ9hq/qkDJhXL76s232VMvRcIs/SFO7qPNZLSKhzNt3YUFSqwE1Zhcs0a11N8lz72ir6W9XlWNGO5SxJ8v9AqS75K/VR/0AKu7QicV/d+TF/r9CCwi1cOADWyLFz0lzMvxpbBu4U+3XP25EpTehfBStizDOlK/umC6vMWCHVeAyC8WFw4eMEwpMgBdzFd5SFj63CBe9UkF9yra8qlXko/O7TLffAAhjoRky3y5N3PP1fpVk1nRh8kt6BYOLNDDNLvc+2qre6dAAJtOS3a/MQqqZ6fFEPWXh46m04Xhoa0cFAidM+gKUUQhFTEEz57uTMEkvJ3LENKW9gzEJEVTpkpNq0pAlpm1dhXRAULA3hmxuL1G4kn3nE20q8T6vv92xgDHFTLed7P/CrquXupuA7ofStNxOl4L4vRLlptXf6hG9bX/5KZ4fYkThKtPh9KJvoaY/YEOhgepZF3WyzZlyplAuIcdyGFz/stUFOZ3LoDd3suHn9vNWB8/uii2xRJkTcrA4wfD31+tJ5TmxNMKzDEh++jju9BjEx/jAD0pClLjBhQuRXeIBVIJywB67PuQRga5dj1rdoJNP87tJmhbP0CkggdsiKbFFJCNhd21a9pP0VjBQyIfNg9C7crgKH9M8GMhhnbGdKy5gw3j2k3GU34/URMA71J8abAJYzdU5pWJ9lTNhdc+oefzC2AbooHSvYTvINqkddNMhCwAo3JZhiQgAblVjRqoLXqBWdIfAnbnrnxmVuiWUPzGgodbnQ0kkw3zX3QAPLsPYFCDvTfmXLpJsQgziJk1nqOH1NmMPdy65V6UKYgbckCLnFklA7M1C7qFHoNx3xnCTmbPhXZAtzBBabACFrqO+fP1oKAO171jPhH+PUlX0md2eGUCvLfpt1zA8TedqPLyYYz+5Aqs48rvhZOWb0W2miGgjw7KYP/p7i6y0gVhHPjr1P0LiEeyjngEeSY1cE5m1pfbB0vCf/xuww7QkZs0LGiajgXwbM3NewSxrMovO4jPYnxliJo2THz4L0LwmdrC2g29zgNP+JneaIA715hd9GEWMLwotE8uib0fhkBK9TAWAYrW3VwHAs1D8t+HNPRsoWdNLafxUREYw8o1c72KNKmOZvqs0rcAWpKU6QqWa52Sx9U3EUnUv/qOQkb8GvxScNIl6G7PYImME8clUKFfHEEkrw9NcVBUzgYKG2BKxAk0xwiska/aRZi6OBCpjATVXh0S/1f73W3IqAe6jyXOXEj6JqOkLslzQrtToYt/RtK8u58YDR6pYtBFntHDTFTBZ327wA7OMihlZQTpvOLIdckv/pBPn2OV6ytZEo/WyJN1eytMvfdDuTr+g0944TGkth3J7Q/K62aZUTOp7AxCwK5tuBOTZ4k7qqz7YsUNy6231vDAG80p5A7vpqXlZay1x8T9ekpXxynS1x4fudT+d4jpPS3SdBt18QEz44XmVMkrrSmSomD5A2hK5nHSm9ikA0v+5mXe7PYdGvIRthOt70C3IE8dAkay8wpby6ILLoydUs3BY23iswJaw4AAN5ZpI01wvchzGoy1KHiikOLY5TDsS0+UYPxnL2/xKogtVWDkj0AkGLSV+VLTew0hGRYSfZm87pSsC29sAcYVx5vbTXaPBSg5Wi5InmvpVmf5+LzEf0LfMwSW+wPButXjuvPwmspInoy0+HQPCJRfcEn9sAhOw4RTeSxQ+paVqvCWRuWe3rG8SpDZVC+2KPrv+TZTgrLRDPuyNsD66fR8axxsp+CFuzZLnkUAXZybsqrolu7+9E0zbTovfaAhrPgvK/HI+z0LLuGiiavTpLWPZbVnk+OVhlqRJJaeAhjlpw09QBM69CTCyfgRz9aoixWQ+l0tyF+tAyN+ZDNchUBr4LMcWi6Zd8korJwm5ruzgfYyHeogHZgKTOVtG5oTs8IgDqga6yviiN5MtzphT9o3UFvalXmi53UVbxiYrkQJLfkL2tcA5xq8kCpsx7SPJh/5IUfHonalJoYg9ncJcpNMZhuMoY+Zg4StVup6werLRZT3jS7e4dYrhRNaos/TeDQKcbHV8al0mt7rERyc2owcVXVetH9eqwBiYQ205eqHpdsDYxeHWxq0ui6k3jEBwWHLqLXBFe1SlwjwjTxrDw5vbJjPMIw6FOoGmgXZrNUlUSbMIQByaJjXgj5Yu4IvLgybrQCCI/J62VL8TtBtHlXL0aE09/gCa744/KSJm5mfkHapxJiU39ll0TgZ4dizgL/yNYFVf3TYL9+sNTqmOOz7wK80lecjwga8TVMvRH3DY6vwdwjOQO3Tt3G4l/hmREt3nPf+o05kgVp7BMRD5I4hu9MXsPD2TJoahm5UvFzsgUow9HrJZm9z4SH5r/aRN0QkglVaiLs/Lqo6+1pPnvZWZKk5ypy3dTvEYA52sElHURRZe62fuiiuIRfFHZ+YvcLsEW9iaN194b16Mb5EGC142xQk7zIyY5GIFzmurmSL2EvFIm5dVvNg+RuGYLD9x035sprrza0HPlDwXJxliIOsD/lWZa7IroyXYS86Wiou7AALVdv2oQD2ivLw9JrLK4t5aG8y4BxY8B+Y6FZx1MwmTMgaYw45PiWkLYDSHg/1gBAtOteBl3ycA4O/TmOy4xrHxBEnvixNJe8MH6uYxSgCSTUGWA/+efOsUWoSkpvVaMovvBaKhQU8+NBic00yjANm6khvc6r8liL5NVvUniHYVOxk2xerJdpjUJTQ/H+RluxGMvia1u1UIAYzGYOTLdfik8QM1pX45z6XMbIPX6DM3ZjsXLrfYZIKLPiEsPk3X9eMxxdcOo39R2Ly4EYZNsqW+oPthGTBsczIdRuijc9wX4uDgUFY4XGE/sOTIbyMKd3KNhjlxD5szF43XMRQGWQFyfYD6Tr+x9qip5g3VLCmhlUXTSb5Pskr9ag2ciK4dA0YrwlXVzlV7ZS3ambntwQ6XdmSjlpHWWiFPhbuVGGVdFHMWaAlh6sJD0DfQvkSXqyl7p4987Qcyy+z+Zdi3f6pv1nlkLJ8NKFmyI8Xvhw1aXZokI8YDdWpcVYaqjccchv6vzFtvZ6Qi0AGu5bTV/mnx/m7C+lQFqnDLoroblHMILCDw0E3silCeq8SbLSevC38P5/83hhgynMgFjYv5jSA+gvg89VTDIJdJuiYtoQion7jTeOTZ6NwGV4SNlS7q5/REDbY9UAtzxxu+6FOZ/TxjtBC2B4Rpo/FSqUth+PUGvQD9uK+CKe2Rg9bZ9mZJ0gqyGDf3y/5sJtVUEbMyEnpWY3uAx2RmIGyew0fa4Hs2dKGt2QHSU2QtTI/rR+LW8XDeLPXPuO7mdj8uPxUdkBSwxgibqkaiD9BvJLMb31duhKcNGJ9foMQN96Z3a7tjf0D4YNHQTQfPhwpy0ocdSoYoQcNUNHe1TB8RBu2laaVyompEsFXOPK/ZkfpB0u9J2pu0OVvbOUaLPh3bINmYVNPIdc1sjFi8k8/opy/N0k5srIKKVRXOn39v0c/9sm7HBzva1TyzLOijW1TSjIiSPvB7r6+EiO4AByo1QSjh8wbhYcUwJFjH90qQ0vpo2ypbM1o+Sh+N1EqzYWkyPRJBjHCo9KUle2CrfIFLGXYHA9m30jJOdw+MBD1lbcv7t58rptOMNnE6HBxvF1h3eQArq2pjIxzsIC6gTO9/dqdlxZwYwKSYHo7l7nc/3qHKOZJPze6wxTre3woFD2ek56QmW89PIWTI7WQBlpRbYCVRObEilK5CxA50l/bEjAnJ8Of/esEPrIvoRJ2vrm/FOa1qJRaMNxm6UQRbxtJTrr0OKk9hvFqd0nxoJQFIdyOW/xe7GrCQLMDoit24eJCsUFxH8P4Ipa2o2iYcaqHCbQu+TlHr9UTzlb40yCZmBoZNjfpevJqbJXtk5727Ezuqn4LBZFiQhfEG9AzPASrAxjYlfDEOzZOevr79Tqf5Yw6VDOpRn3g0JCU9U22/kddUa5/RHGNKvh+/2A6eicja2wFvNK8on5Y1uOZIPCA8zb80QiKSjesk2t3rlTyN2258jrOCRGh5hlODbZTvsgv31kTL8xneleqK4nIwp90nleNVO7TESJ4EOVZ1XnajMNAjl4Pz6T/uzYQeNgjq+0TH53Ng2HerbNAKyF47VLiQqxfT3MeiX9WMducHxKjauIcRdaLP5aScc8MAIdPIgl2ns8Zj/4Z7oFpI83ZeHxCkYyF2emwNRvWWl06jp33mikIoLTcnmdu7E0X5HX/JV279jZoApMR4GkGgFCrO9S/eAWmqzKhfcDdehqqyoR36byYu0W0g4kK+ABs2ToQRiVrxpHu0FR9QyDKrqSazZFgdNKJlOgXe59PoRG7zwi7ExUtE+/5v3k6b2YPSvukoC4PMqCptZfL7kDEJo2oesSL6gi4Vc7/XyeNvxLXNmrLOdmtGPXDSLnKEjx0tsk+vQYrFjlv45vet7U4xJQ1kHDTHUgorio+GKsV14MIT1BpqOZKRbM/CAT2sxLC2yE80WFyfNTCzC9eJnXbUjXKsONJ1+0u7JYBjWCGkl1ExaXsRvsuGCUwru7fGW5YUPb4ZvHPa2++R7V4s4vRkWDEqBXH1Vj4rNzfgabjSkKlq8nfaunU+tkEk7lwxEQk0k5vcJMo7bHQLuyL7KELZHkWUoFgtQxcFFDk6w2cU67FWmL2S+fEnO9Cwym4454y72uHnF7x0xB9/GbCr6ocRz5pOIrrRCCLTWoIp3jkTq4+oiQTHUgKdeo1l9zmWyn7vkam9urBPzYC7N/89DM8cSr2v0Xk9AQrejosWmHBvJegM6rHiYf4I4rNzibY+nVsf7tVvFlATrvZGyz/5ycXl4pQj97NNzt4yNoJ+CLLNgO1wSg6+BLsUySM9/5SM9Ina4ox1raK9vSGn1mdFewjSaSzFSRphVBYhBKnepfRaxUxKWXsBUXF5L9u4hSot2emaEb3RtS31MUWxYvNQRst2gkaei0xoZAblfRZtrpfYeE/tHqscgl6Iaz4wh0RVSM1Cp+2McDAZPmVb8Pi8Fh7mxONPhthBRHnf3TkXPV2bfN1SrqAlm4nzc5MKQDCCo3SCq0lmcNNIxasXrxrmPKmION2ES6GYUvncRRW7wpprQK/fOyvfGjRAco6xKe9NcfPF+qk96a4RKopUXARrUzyb5doxXEPWRv1NqRECiJjp0aL8uLqTqKeIPICWq577SkXkZQnjzkkvA/uFWh6GdJX8CIK3ab0eWnckBfstufdE/kQYhf5L5ZIEnu6UzoKsHPJ3sEiQ2gqcZ6rJrtNz30nKBhj2s+Oe7WHA9fPV6t3Ru3/YOhGhu/KKsjqRPO74J1yOIsnmJNVOZGvIRjnbbExISqQQGDJfBvA8/d3Oqz+B5vnTkUX3VlnieN7+CaDh/h5bcpKn47FnUpEoU+K6lCo4DfIQ9ngsM/a3ROGXQvLz+PB9ZOu3ToDEUfHn+Q7BCJrYF7cJTZw5KK37InGueAlyFaHvP/7KDsIHXQlcqV/QSBHuWrO+rza1Oe9DZ7JDNjjUduEDmYGyc5Sudi7BjmbigVsCSeM1VqkcPdvA9+gAZdldhakhqPRXrnoxwBb6PeVCF6n4luevMkizncmQClf8HbNSzrXJyyP4vp8BbWmcVosepCi13nEQvSW8U2EhXemAT7ewYj1FuFaiXLppTiVVfo3Uzz90o57BaWOEzzZ/jhZnXflkJOHtTq9Qv1MpODY2xIT+mZ0le1SN11VzJDJuZPv8ayYNPoSNuA3PXJQcQdu6SiuauG8gEBD+Y5q0jipdlKfprUi9TN2ALb+LsJOeX4RkPCqEvX40UcSg2hu3umRBfauaFPt1I4ohJw9O4lzplKAWoFko+PLWG4SWShwGAx6dbutxgu2Sexyds4EZG8lMQdq4pEGdASHg9kP1xiC7OgHm/s1fQCk4nBkDllQdERbg11HEWQIAzm/wXrQ00GnEPUFLdE1Oeti4k3o27flzDvkd/ny3yupQQwJX4gfWZZ8ZomIh4y3LFBuDco8oy4hwXe9qbNYPMOujtA5vAx/qMeewlZLtYZEi5lTX8jWmBn56JRA0vqiM2iydF8ofqw4hu1v1wXGX8Q1NkwSv+kwBt/3qOI+AJ2xc7mftNIG1f/w/qoxyKnDmROTWcECriJY//RSEkcwywjGdsRvH+86FW5u1buGTKfYWzYFLt6iEbb7u2lzqzSxveIDNtF/xfNNqrsayteGxed013CYTwK+jLzAcGwywTwbrI5bowncxhZcWrczmSs7YILBu5X0Y1Qns2lyWEk9Txg8M9bqBcRn0PFbSd34N1As+gCysXRXr4qXe8PO0mh8ub5I4lx9BHZQuYUDhkyiHJRqGBg7wrkv5vPAsRtAwtxkFmGwN6qe3gl6Jrf4zgoPcprZAK6yz78RkwH0qUrarSLjx8XcITrazx4t7O84pWpMOOGunoLXfMIA7TPwjDJLqsKUe9Du1kB8rnC8eniwjmsKVFAhwUE00u9VtXuGYEvLFoGt0SJB5Q3tjmK0nMeTTtsS29YYmgbEmhLHZCt95MVbFEbUUjNDaN5cZmZPYjIad+t8X5G6+mhjDWO092sE2KylpMBFoxI/xMOJqrrGxcUI6TSXOZMYUGDOQvlH0d7IKE2Vfc7FTh2GwqETeY6k4teXUCNagM3Tb7VQu04QrpmCeLzmMLtzAikmq8Y1zYIQa9RsDSpIKJfAn+BnB07ibI3ejJBKBjMtrPi6Ob+j0lD87cWuFffQFD6yjICQ6402IUbpbkNDq9NOVwb8PW0acp4cASZBrxHBhLY5rIO5pfspC4I6luiazAr55NWBlXW4exM/ks4IdBBubgt9XvkmREEHGUhcDvdq5Ep7bvqU9iw2UIze78pV0ANl2L1kqPbS5DRLNrD/OLPsp/nt51hikR5r0bCGH54WXbrFDlfFfpOCINjqagvxcjVqjx7IZDlbyz1NETQpTHIIlKFisYHmOYvhTUVqyt0ZdAstlNtZfrEermknhGIa1enThvYAYo4B+6ygUMKGrVUT+wxVVrviR4yty8mFGpCNdbvKUwBWx30bH2scANDkr2y8YZJHZekc0zLyOBa3MZlqhHfg+15tOk/3c5X6DSBsK0hiKDQv98fyfPYxDmyypHB4lv9/aDv8ucu1NMzvlM0P9IpzBnogCg24c2EzcYDoaEKcbXVP/6CXyX99i3SiatnBZoF348aEkKXtBvxRa/f+OagDOjEQMQFz3Gk+CtX3IIlejR+zaoFD7p2exm4ZecTTmszkV0C5nNJNhoQra9xDVKSSfef/OkyqmsQlgga4h3hix7/ivd0RrrcUYxH7oOAECv7eyQQfjeDrG6eFLmQWb/4XXKvnlyZ5X0O0EQMfl3BVKtyJN96t/OH9oJC6Ns1QyzuEtN/pOL1gRjZNdDv3lelOd5FcdDzbnZHivF4E2m1baRU9Nw9pAB1S5x/saS2Li3DguF7QCIvwbnlZT5Gw78Z/V+akuFqmk8jim6JAczvDJEqvaH7cXCyDo4jbqcfdTvHNM5fk0CDslHIGZOqjNLBiMBB435TtP/JN22An//540sflyb1Ffb/YoZlzw+kEdxrJvEVsHejItWXXtYAnmzT7vrHE/IvDtr2+mNobCecD7hpJNSijc5y+DJn8pX2kDZzZRgQ8l0U1lFav1reDqkrseYtwJuKq9BzerBAo7f6AHVhc0My9HYoUdvKZe2VkU6DYLaPlKiDsZXSrHAkLuIhtZ/dx9qL6E2PkiyB8q5y9M1Cmz4vAIHHmj1AqZHCMBU2MjcwLBxiKTiVRe+JreSI2LohvLvEvNxApvJoxLzl2dr+RtpINUi4YpihaHsx0++chDiWF4s1Qai2joght/vRzmWkWpQd6KsrFAu5X1K7L6yK7vgbXUG5NH1kI9kdQ2y7wXrsTi0S555QrrhONs7yjFTOBqTdFdYBgetcKYwZCb+UvVlP9ByjQXF62StuwS3JOyc0ooIstRF0xmFD545NQR0XjE8v7N52pWG/zatj6TlcSwjAKEKDSQx/WY9+DmyB9giPfHYBCE6vJQlrxqNFYbrcTFuK08qtKetYVrR/Tz1D4lDMeBSVZFlWMjMMVYHNZS8y9ykQ31DaQFZTPs3SZ+rRjTu+5G9FdrwMfPJTPQmoGO3y2nK68NcwHlOnEsqCtNSeaIx9q2j1zsr6OuvE3p7wiPoepPQaS2bYeDh9Y7HgbQxoPt7ED1gVhnfVVi5av1kXqcP+BsExsDJE8CWnpEFpnDPvGRtsk08tdqmVAtSUPhDu9T8d8rDok0B/PQ1pACM1H9YspRwyYBr7qSU1FA258XNK3Jc6S0xwKrueFwMvgSyiLqJr3d+w9GZiwzzS7D9TBTAuVchAqQZpU0G9tybUolV4A5Tt1cZmhQV8BRoolRB5Isexeual9RW7MLAErebNB/ba6hn76urZUkfmSISDXwwxs3TCbXkJdhi1dVFNDnbnW4gaefOSgSYZ5GFKC0EVkBBf49W8myKtuuJo9vKHaZp6CVGYjePkFYMoK7lUAP0cIrMaaLcc07bobX8hlbwfE5w+uFXLcXJjCu9n306UWu2uViuIRFKzXXizxx7AcxtSTvdElaedeBAAtwiuVE2sF0Eg/6mqYtC+lhwBu3AdV0z12022x0H+cKoymMFifEs9QNdfCXynBeGliQ9IN4BGpcCsdotpYsfA1mf83qV79M5HH/EbDlquTTClVnk51CYCtXcSdXiT3qL/aUaCVr156fvtJhPvTIGV5rKxBVHuNwSqHO7VF9Ba1KuG/8nN90bwsd2XWTG8vuiVvlwYJPTr5rhc2/Y1EYz/rkCfX/smaOuDKeANRPHy/jfRm4h7G3dZza/sHFxe9yWxbsCrXNv+xEhE9C4SBS5Q4m6cKFBg3AhLq8uImJQTKhCLviaFMiP476u9DoXvOMoYEVfDkaTTQiYixntOh865MHBTVq4JV22MZoGgjTK5m4vL6FEAwNzzqZyQgcOLb1CShAMTZb3saRaWLOC3u4/+Oakc/wgPt2sAJyLYxWh06MYK9La/Qfnzw0SdlHXYW6yGrFvJZytTvo6CjDqyWYbe1B/aYiAMEk6GwBG/e193qrkhVE/cWyPueUN5Eunzxs6eiTpQ2XNmMlKy8SxkQZH7zS8DNrjnfkp2BiFwR1pnGxgYhkJahHrQmzj7F9ru7w1PoOQP2/DnmhIUQ0YMJ0xBEBBdNaNoJp8fi88RHbCZqznamxnU5TAGtWyjNSNMoz2DV6UUROVohzmsu9LLGyNJAOF9BhH7bK+0/XDdwgEsM+AOFnfkUIPNmMlHJtVAow6u3hoTSZtkky7nR6hZZLupT6/A1GoRYUCX+bqb5g4pqcrwHrAn08maUUUQIk8GmB/nk3zx/VxNegJ5MAmVqIXEethPh9orO593aEv1QQPNypJc4MB2fqTIQTKtzQB+oA/OguxzZfbhpE0tqbk0HCtLFgbjZxPYW5162FHTVm8ik3tZPGWGWDmh0Hf4mc1d5BzimJO0Zqbew7HLFER2N9HYL8PRC18qAu4HUge7U2VRaw8FxdFOcqqX6xAqHnUlkokIhv8E4B4XbewadpgZkKYkq/y/xVplpDXCXgrj9loAnbZlji6Ffb7+bnBYqqMSHjdeVw9VclDHnljW+eGAWwnVqCLl5VWUHAhSeOQ1HayRuU8306H/ZXRnmeuioBoRCnMIvBIid2r1ofwLbYvSzhgD91b7pr7S6IUt1cyzno3oyNtIELNuK2DVIdqHpcQzq69AEHIkBO8d923Pf/511i8P+g8Ebt7Mo2EFtRGpTrOJED13CLNzU4e+pBz2vhsfJjMvueyjynZ9ujBBoWLdCv10if6hDV7c319o0QPjdlQNk/IFvUy8uloRsFMTGV548pe1WzYC1KqWfDhmYd0n0mzKOXGBxVkSLjXEGpRnsHofu0sxi5DUaqGkOrOB9vk+bALzLfc5yvPbOShkx8hhBSeDhBTDKDuNhOeKrA4/BSyVgZ4JgSXMP+frtNGnd/R2zFIjUS1GJLO4uexKc2ZfEleohjFUoNjjcjlBqgTA//n0TUETOLLS1SQGZridSoO7LvE8as6Tqz2DVvBT/+Cit7f5ljBAaswvD38kMlJCR/42tvLCJi2eLjno+Y+EV1gpoaWFqmxMqxhqFW6m/BC+4utu3LiX+Ji2cvFstkDMbXxwZYDOzN0eEzlLwo/I1mfDrqMNlQHLspVHOBJCYcZJZ8eldfu3RlFrplBrrokU6vAPCl58Hrgb2uzFfmE0mWRYsKO/aOqIip4ciYZ+geYn0Sx9CSmFX87raBCX0c0LXjQfa5KK/LIFfTmOu3bpLZka4lXY4FI8qN2kGLfHObERpTVvLJND4Wum7F+F+AxUbgx7Oj0ZAIcLW/bwYNAmehNL3xuwrHlZrJMsur32MqKnVwUo4igAXEL8SXrBQQvBx9Uubtj2hxd4Rmouph3lMSfZMsv+C/YQMBelyqfl0w+W8z6l0+pVimUKb9JcD85Z/2BHe/fVhXvqSOzW5Z9ChjLD+E8iubUTnWkF7HAc5532ePZhrcUzfLtfdxjylS/dTom9/y+E9BvRgIJKFD6Mrj2no1TIIr6lsWdWwk1jJD0D6hL5LIllINWxsa6f1WO2cvKDE0uNzChiGpfNCZTTS09Oq+Kp/BP9nKWJ1Ixx1J2f5pUwtyLLg8QmztSIPr0lPVpQBNmDjJn/0CJr9pArMVmgJPEimnUcCLbDho8odpopy4nbcN31plvBJ/VL+DyQOymAAS1HJMl5N0zGRrbcGixqcmKYBdhOBqtrnneCjfKHsoHRkW4JkBizi6EjsRholPfjfkp0f4Hz/MLq5Ywoo4CTgq2DxMFU1ZH2KpX/Zw09pw6LckuQeEkSChLhU3D9EeqnMZEvxlzVWrvF0LqjXcLO94IPx42Hk7XBdHp2dhfK/ocWSI9zkKFula/vUTu8+A/vJyUuXr7IvotlKt24LLqzx2alBoLUEuc+IUPtUskqCYhm7BeK4xGsGKxj7gwe3CCmUUKxpzhsygM7eq35wz0bCGEKae78gsgZfPxHWNtIT8icwkyNGif46znv1p+aYaXAlVHcm2GMMrFhZNJFaQFSGkVPabwk0ATV+EfvRntuTBUFlrHvpHh8BQZUumJ5S+h1gVZRxvwv08v5sKr47fRVe25oDKzgm85IfwitskcMyKsfcBA4D1p1f2ArY2DxlF7tpEp1Vmhab9JYbKZqc9rfV9LP2m+94zK3AGD3PQNWOHWPO3s3J/3l6bPHegfEwIkPv4jNC/CEfzfcNJzgD8FPgzwzGgL9hVAK1J7gtJb0+zxFXj6387Pjaad25FRe9j8zEy8DWfNO3jt9rEx8sgbeVr1tK/hFh3K6RhztAZxv2xVL+0HNbQltGE5DgyIRv7XP6+QO/0kwWUYD7go8oF9D52VxFv4CKCJe+pCI9p0m2OlTX2FiE6MiNkhkfNJ7NIj3OHektF0nA4p10A15NFUGubK/cGhLDTEU4qg3VfvFWQzWLNCquFs5FSFuwkvX0rq6TM+bPf8bcGFVozrbLREng83AAttOy9e4tawpm4U6j2kS8u126jWQLtbRkrO/5txnsAA/OZ11f6f97DvLGAKsf4vo0V2hleG1liturRClFT2z4RGO/TSU1/5Psq+pmyP288sz18JxIIYkIvt9olej5xQbBQeHIaMbvRU4Tnl+5b9vsvkYobLbSQykOhOmcMMPp5rVhnYMzCg1AqY2XYscimH4G8cAddiZ0yRG7BY+1Smx9jRn6q+hWju3Q4s6baNWl6r0hlsXxydvLJh0sIoUfc+OHU3YIdAYrzIN1k2uTzbqw6K2uWqbnjBdyGctssWOP+jAMmQvldw6hiTzEa+6LbxUg+QqId/a6PhkvI3EgkOMuF/PiEn3A7s3nD6u6nQ9R7JVhD7prdDTBaONGMI6bqN3zeTOR4f4bC9KobQIzVI74fbtRqbvJGJgbEcvgjnBoFsvIAPfYoYxVbaXXW75GCKwieKDN8vMqrqI6ZJsOM0rONjiumRyyHKibxSMU06yG5gz5Tg+BSg3vW2WFiSbV4DIMHJTQr2IazgmHfjNZQx9LVhDJqUnHUme2WRwyZ2TC7RXk3mMUt2dT7fZEz86PN1KQ66fzTiGXHB76MgQBpC4KbyO6ikBTxyZLSaSTudK3TdwMzCNx1jTEwgBddTA5UlLwYMaQPVQFarfcAuY2l8/Ol63dVNKdR4bMgYpUxLriRutb1IykfdUK8quECXd1wI4hYB9NGBouYjRIgR2pfsPAQM2UqpyvL26+xo4sQvn1z6a8jQtJp7LF9vjl43Eto67LAAKIeID+nDAlBV5IoCvHwfUPyz/HUOvCYzooUFgrLCrR1uzwmLg5J/4nFKtMlMgdKUE0+l1RSj2T+B7aO1msJm8JlFDgS5c7Bx3FTXPWsLSApbC4gkaTq0SX+VhTGVUEmI9TXIwOvWHtPeDYNJp6xxECV8GblDTaUj1MVel8On9NXzGZ1QNfrQWabHVvhuQvy6AmMiOidCXxacowxiWhRqltAz7L2eUN3QI13cRNm36WF0jsgMgXMwu76VwImTxDGp4t4C08qbG8zGaU7OVlxAUUX22JPOmDa+3yYnJRtfSe6Bad78fyrOo7oy2ELGmcDcb5l1FIfZHYXInefH/lU7kKfIciTA2ffyUDmy2JKozNMaQEBe035qBXUxCy24dcqhl/qUmAJoacWdkFNkmXNCtnLm7n6FmNfeLa2Ars/HWOk+jQHxbnw4lSAbqO66n9lPcf56qGVg5UDdV5Itw82MklfQtUMTyufDtZnL3p8TV7NOMS1Pm0/ZefDZFo+wVrApWgd+jxdj6aHtx0jke+X5KxIr9SIsPa5r6kA7AUG5pqtZ1Uaxant3sN6OJ6PJW5LnGGtXnTfxxO5J83P/uNuaZsx3jRaRC2ED/CPtXeU/UBzOxth++rAOJ2EAqpQcAht9GUBeOVccL5uZPeLvTw5h+Otz6pvduN438qqfu/mU26vixxquuNloG60qGoY6NIByrC516F0EnoAvFrf2KTqElc98qF6nPaNbr87Wh2kx1y98hhRBVUTCxoVen9EGbHeiVMMM9feMI46mgxQ3lvsROYe1Bl49OWjaPmxWnZcuVLtt8cXl1iTSVUuYJBsx9xURxU2wFfgtUqB8dz2IU7S3PRVuZxRL7cSMfo4JYM4bD5Ite3GUo7qO8geAZm/GSZh1FpCoWQckxRLpDekkqbskRJIkbcoZXEGJ61SWOBl4NWJB+8IxuNM/yGUmu0y6wbRO4n/+mUt+OEOtmSpr8U2Mpl8a8Gll5bvqhCimcT8i5QJKhjOeDS+P8oYwkRSsRegopn0XpwJJuo5bYvKUzioAZBTZWGWUAe5XtrcLricVVYRk9l+S3FFh4qDGo1wYr+atZVKNwCcjtIr5Ljt4II9tOylMpliDv2Orvvo7OWABUfTqmQwIxwHN0P/EX6IQkcVRp/dVJJaZmRehDFDMIA/Ru4kz2QqdWb8t5jDos+LRdJlD2Oa93qZ3w1ksS4ZZsRxCE796cwIXtzfY06I5SwdNFiivIcOjo7fnUPnCyBJCDnDhVpeM1BZ+jQUevb+ZicCtsDQlZ6E/Jba82bov5uT1wX7L194zMDxjeGffzAA5cdnbo1vM33mSD3/RBJ5HUHfwVdiC7+/l0woqdSnmeQF1s2IsGKOXPVL1o32qIKNnpTrNuIg33l7NZjKhleAiqRnk0Hrt0wG4qadGQOemIwYkjEEdC+lOLXzDy1w3FC5CeQ7czFzqzspQZ9m7bFLlkCMYMXcjlMvy2YzA5ZGk/Dz8XuRVjgm1HqBj7ytplDLKWfF9gd0z/8rp+cDbMvXv+j8e0M48MzHQp96hLZ1j7Z0jo8xFVTTqV0kGLfW53ojbVO+R2jVEW+eTt1UimFQmiuo1Jy7ujGl3xPmJ3HHZLw+7ZsnP5BMi+iAV4MVzfVWFYaUwvp0DRpWyWRVsV6lvsdskY9NkW+zn21mmhbVzWprZubmYAZ6GkhsmgaVxJiysgDnmibqbWB4XdYQ5jmCcFWUlb08bcv218L33on6fk9A58ED40THrJZMqoWPZ4b6bOc4cWe1Xz1PgOFUeBk5NYU94FEAikz9yU9OLgASHEJdqGcfQB5wI3v8d1MOQCMxQLMA0Up/7+n72zHjWXgQhSRR2H5bF/sM/g/zpMgcPCUWRnyY4M5SEdh0+gS92mxfHct0nfcKBFqOd039oKT0V2JeXS1yj4Whhp04PuJMgo40yd7vx2cz919HrhYQOSCc78DT1v1Bxk9E5YL8evtbguZ6pIfb2zHnFg0Phb5IioGbW2gFzgV2KANdFUzwN5NeacflllvtWcEJItiyxhB8XLhIyEDorfaG3SJHxpHONbO1xSyfOk5ONh6Q4MVqfeneI5gNwLlLX8FPK6isTIDTLcYh0xQlSWlFUMa+XjCpMVXsT9ZgTFUuYywihxZ80ONtPklkOwqjHMZKPSlZCB6s7zMMd5WnI04g9X5q7OSrS8j9AYK7O9ECl3L9aiB3hz6YUT8qF4huy+wuca1X/VEPBv/Gsdc7jGHqiExq1Is0NPoi3MWT33A/PesagvoI0kXptYuQ47e1TOuee2KNB12Yv31QtVDat6lJQWLmP99aF287jj2x5b7D/FKFBDDD8rrJrZbAFL/AADuiS/OANx/GmOOO0oEkYn4Y0yexUvAAA2RqVOJX5k3/Kv5GkSU2y/HhQpJro9xHz7+MyPEqyOOP0OrlXZZMHI4K+rDIs1E2LOWmm5C3yhh8q6mBYEMUQEJDahJ2bDU4WEorDE6S4l82QC5UdEU0VOnhctvQTTbs+4rc8Bg+szfcAWQrZJ6HyVbBETlzgiBD8VYeQ8U2ojppONOHVhKsvGxbIeJmOJTc9RMRGVjVqge2DeGjJo0GIVUQ39QLAnSgFEoKi04q5bC5nUJKdbVUx+cotpYOE6rvJcKo1ybExRUdVPUNYJ114cns6k6qlEJ1kt11tplHXIvpby2Ub3sO3ehbYh4P2JC8lC5bj3u/VpX6j1iHniLtA9688Jl6dPmULhipL7BW1yrFaHWZbpp8X78p8VM4ek7pyshtNMdc/MegWz7/QJ9xkz0BiyoxAGGiDrnBDTXl1fp5yCUR3L83GzGqyCF6zKzlApjAy24eIxeG0/bAWOUyjs9LCJYnLHqUNJ6QzjYBUcaiV/O2FCWsS5PYqccwu5RLl8Utk22doML2hD+EuQtHA6hY3gmnG23Hu3l7Ad1uvzBdQi5zGzIvqAwkVVZSuNMmprzWZKABde7QGonJJmJ/SWFwc4G4N/TqWdQoP4TRvfMDqBvPKtOTJR56nl/eBwGBdx/yQvlTQF1r6//1SUHX0Bc/rvSj23dcXLi2dpwwq+RIXhgdCRF29QwENrGuLZpxTSwJjlK9f7U1qVTzBjT4Of+Cwzynw6pDxnytyZEALYoqZ/rdXhHTF+Q6haUS3ue1wQxIZ+uR2CtKmSFHMfVQ5vDUYt3k65cKgzZcubZI3cwAuGA0Tugl20AhWW4sezVGgrm90DDbl4nfgDfc4/RZgUu7cXOqyzKMxt1tjRNR7L1RBf4G84vSSDW8PDAwxhwMjCqBXjH30LMCVgw+3GGXsfc/FQ9Yefuf8LSvgRTxh1JNFfNb4yr/XOnN2pUh0rDnGGHJgr6dM8/hUkkaAExjGBXP5WOzM6KDkJTymGyDHJBlLVj2GEwZ8vYIpbPXgHC+Yv7g/y5qB2A3QJm36mfwa0lIhu5r6SGzmvaN9HNG2UGoWKes2EYYTwy5Qex7CS/2oji24VSQS5/9Hpnr926UQibAhIAlhlbks+YYjY4qprUdVUGMo3NSjGShoVUSyslBgGM1wwm7/uzWzGy5pOMA9kcySZYHCp4hGBiF27qT5yBW59JfsB3vW5AFx+xuuLns2M0khkqz0DdbAGebzdgs9CkgOql8gfvrvuxVE3m2N04mvZftgga2PDmtKrat5AA3wA/ogNabHK8GIHoW1UWNJht5ujpK92EmHiqyMSVPyV/P6Jprv8u8eh+lMa36x0abSSKTjJQxtokQ53WMmGH/xaC0a5EjypqKjlNXQ3tkGFugssTlaAsqRxrFi5S4JjvNulsjiHnp2KFIWqlpcqdlgs4bmtJjUCvG88koB78ALHVXCLGXOx60Rfcjaxdz/ceXJnpBWTKFOO9SbJzgTfgrHJ8PpF/jW807lH+8sod+gRB8cncvOBhXkm3CBqBSuPnDRK3VlTcZLQBJgGzf83UY5X3fTWejtqPfrDMkWGx+bjO/L+5sI0v8l7pFa1y57JSpAjlNbVPxET9BlrBQX8ACFqWcdAzOzq9BgXn/3gBm3P3Z3aecwXSg5R4wgrijJNhHBTbEhMGo2Lfzud7sq7aZKBZT9SiBNXU0L5MrNVjWQAaeWGRL9emUO1JZNCCuRgdlILtFGBRzSg69KNBntb+aM5hJ7WW8+xP3puGLehUUKMUP8N8IKH9vLLkI1jAmIstdtdYv8a41BFe9fI+jX1Zi3z8Y3CPV+dRldZa67zYVey2crUHowKALtw8JtsPyWgr4oQhsO55uIbwJPMjOsRfCJG3GFr1LZzR7iw23PX1dYSu80vyOzyYczn+txZVr3tngBLbLoe7OV5Z/cOZdFpMZr+exG2Rm+fRbeI2zCJvyCl3MQFgGla+Z7uuuZje+1ZvBH17goJllS5TQZt4OM+RbscF7sogVtfWpjzSbJ/RQ+Qtp35OGMEGMGOoMw+Kln5rlgyOKoXV0pTKY5dQA7sTj+GEIftYs9jMk9WcvHT2kZ7cw2KT/mTTFA73og7xbjYoIOlYWRJAUmP503b4/ddtS5ecTwoXdLRBX8m9l93CKDzO1aSXcW85vbIbqmVFdS7CtS88QGQQHuRbinVUfRvxFTJUSGj98ISD/uFPgOVtXpF0MvJwQtukEoCYM10XDwFV03CrQKjxnsNGreBL7vAr5ycBYeuZ/07nfp8x3B2dEAvaIHGUO/igqZBfkBTU452kZF+xU5qnFR/heHVY7nNnl+WqZwGW9SZ8AQCwSuKyxePbO/qg8IHhTZ4J4YDaYzOzeNz4mcnUSaLUrPTWN7uaL/cq/UZkSsvcDPEagWwh7xKGUpSNjKEUzXKfZUxEcsSbbwUfSB1acgflJEeMZG3yxzlP05XHyhO0U+5DF+T97d9fkG0h2p3fgNXCR2uSZxAZd+ZGF/dkK4e6Dz0LY5/9quctJjOjylsAhlTdciDVjiqw0zd8qF2omA26NeR+ufIQUsFVGqf0xxhtCu0WK3Ohk4xHXWX+C8NmKEu1vL3NgblsARcaCSdjOl94Zuaurp1kIMRLC5WOETHMGtODvf+v4MWmuyoLLSJrKw9GN8acK0fjsbBpdqSDSwyIm9qggvzgD08w5R8aacNc6z0wgxvwKqLa37ddT+zpuNWwmFjMA778bkop6u3+o7WUVdzZQvVmmMBAeI7uv911TRaJ8sx4qWi1toyZMryhI8FpHI783mOPSBwo9SiWO0/n47OtiS944mIZIhyKdmYa7TKZNMwGlWSI8n3Da/nC2wMrO021MXdWRizOzDCinDm67XAJdSuMgnkBwfGQOaAnOnhXLPbDjwA/TeOOD9LaJlCSNvcmDHUdEHuIZiJtZhDfVFqqbqOjKiVb9iRPwvfLvX7eVh/d9RT42luigEBKdhCafro4nJ96f0hiyTAtJQVU9uIW6pdzcwtI6XR4touMfWyHPVTLMuq89mKbRgCdK8kVx9sbqd5eODE+imH5V0B3jDX32xlXrM28Ml4/URHl4RUeWphuX0+i5IxFrqc8JBnUjJHBLmuNDJQbKcD1CtFcZOr1LkSg9X3IrR77TGUbXp7IbiMnXPeiribqY4zWnajcEf9+WzrVsKsASIv1AkpLnZSewqH6+jfM3H45aOyngIvuy2Dr1KDeoGMcAwywZWvG++emh2ICRXOC55FE/00u2rPNVu0oLa2aolsWo4sqx94656N86rnaYsTuzYY9PuuKY69pSdGBHzhM74mU8Q5K/IPUammKAGvx6xqdLulkcACjWYWwuq6biiXGyj+UmwG+EySr2z1k25d4nsdQpZH8Znlt/QGUxHl76yLPqkDR5N4nrmH3pInLioC1Mw/E7C+wuHWhJ8Yp1ZL2apBD0ehsncpasApvQxC+iD/4ew2F7x148/lIHzuFQ8BCZUBzRmdRTlIliK/eQdUyP1Q5kfsjtRpTW2NXLXv2fkhIN+alff46V8loxEpKVNP+8LPtR8j09OJzzH13rT8EmtS9bkqMIb0X5mafcp7fnEkCjWwUvCI4DSEJ7mbHnluqwJ1DjPIIJ4Fd/QV+PMVuI9S4d8RTvBzZWPdCyERwqTxa59m726bkuQd2e64zconhvqPEo5UgKb2mQJZse1VpWu5KOZ0hHqxfdkdyCx3RwOD8ahvFeHStg4OtPxCbltvCsnlcF+r4JZXoCQNsaLT3AeFPdU3obZEWL4I1jcpPuT6f8vH3ZrPZKdRQtN8g8PlafuXAbLeQ/4ynBAvCiF+MlzMmzERTfixFrvsMIX595TF7ntcBkWOLnM9OyvZTMRWYJaKLP7Sl7Pw5uzGrQGpMMRo04MMFd2k/9jAQ6Chvic43Iedd6Ob0RZzJuNfVQd103Dwwx09Ugh66BCjBUHFmjqSViSMyBZo7rg+9DGWa1Pyb/EKKqGmeky/amW2GxSqJ2h9wg3GAyeAO199puyu/c9zvmeLHb3Wrav8+FeXGrb0ErPmFTP+fpR5Xx9nwJiJ63BiI4MzaXoek4dx4LMDhVcIvadWdwsWNu/7L1l1oi+47Sig7SRH46tBhV22EsosZ8H6Q+VRwktpfHzdRZvWo2UcnjGLwny1NrDcWKvolojjKaidN5fwvSKhqS5QS/nOKe2yuGeQqdKJxQIY2NOL8QIdwtE4xLXxwpC6Gs/NbBVWrMh1d8R6kL+7q90MIZtAOEoiNt5Rjpd3uKUDXQoPTVo9Xmp0W5mDO/od/BL31cUDAOKaukug8dvuK1M5j77nRoITpl9lJe40LNRKhdZdEvlSF6Zc0t6YA/jpg15m1GYVdX56DrEX5YoM8InasmChUqRfQc+fI8jnc3wKSrCKCe5UtsYekYNyA9GJF9e8q1avkG7+UMvVHnTpyZCVi7u5GlIFUX2v+efoKaCfoKuo2OXQn7oN3deuoXAwyXuIo2P4QAcGqCgJwyZbOwz5uZvBb0Zi7db9P21nUmZoJRDsOkmlJHin/cMAyLzCG4j3WMl+H6+CbIB3tGF4ZMo7cwqaeZvOA1ftcUQUC1TE4rCJWpjuGXEDFqEgYsCAMHOF4NSf/2b8Es+BiQnaljm71ATpwLAqPR6mofixBaptwXnN9m0d1NktTLPPwPeslxcVqN+IqTVLgOiIDCTa3pMji1Iokw0I/ZAjaUa4M5SOD90j0tEU9MlWXBVVJL2xeMIQXEcG/ce6LIG5UeQxODr19PxgCtI7VUDbqPQB6cj3/9Xf9zHNcCSz9zZt4jCmqIMhdIqrqyGSVYt5mia/6PaJMRQmZ9+uyrrbn1shy/vn/PxJRvlE6jwjqzQSiVg0oyxsKsmFARrkQvw+4k7iYb7zj9u9fVq/OKBp82sPlLtjDDQetu9c7mvv+idJTJLEmEsiNnQqg4s2AhI8l5jEk7nNFXuKGMm/67gVZtsjFnSG/fAaZxZPlZgXdSlEWs3DSyE9U4KpHXwz09EXrXBoqjpfH/MP2d5IvGavGURfGlY2iIihc6sRVipgOzCRqtdyZ2c1hVM+ts2eU+jY8dx2JaLUHDxGmqibZ0vrGl15HeQwsE7YmQxHKVvWBle6G8OkuPOeRNb+TrssEmbwbcRch7TqK5cBghaFAele6x+94yBOMueE92SN7cg3gEQpKeu/dC7isUKrUMJeZFXdTUghU0IERFO9429D0zm8HtAFF4ibvoHqtuxiXmSqXMQ61JERBJgwbAMcT9GIk8Iy8NNG0br6K9qP2SQSktJyuqxV1lBXDLlM2fg4MyRZUcYzzGEf/TAcQs1cb4GaLTudjP+YzIJLZ4Q9IiY9nJWH89UtogxGIkRQNgZwRHFLkCeuJQMwNorm/+RpTrXwrTxIktL2T4nJsgSo+kylqfVr+tn3ioE9dXKVxcBg/6yIgH/h6uAY6VuZHOKzjtUlAOiERnZOyj9o8uLfqOfbZYiW+BQkkOfzf6bWEAkDm//1/QLvKsTYLCXg/PnCrcW8z5okvZi+3c+ru8jLc8vujvPRiAx111OBhMQBqSeiAJ86oCrA8dlE18GpSk6dMaKD7y8KXiF/Dszl38A4/JdjvYIVmlLvk25zUbOUZou92OiHAsY/1Z0mSJiGhF1CTm/tKG88lZec2lK8pbu9/EnG8suONY0zSOL3LSEZ9nQYBsJ14ARrcP6og6SdAwabTYYMYCB7feHY90TTpZq1ZYENtJKXrq3OV/+iRN1EELFRINDdbUzujq7/UjXDV26IRLPGeWX9GdI948nY7LX2SPZp/oOzY7FhXceXUUzl8J388EEjxMmKJ2VsCA1KBKKqvsDqNFDmRNvxpc1wySBPdUy6wWYLBLBHtUl/CR5Nm2ww2xU8ZM3T1a9JdP+pZmF4tlPam5nNzEFjoAMjct9NkYFGLXQ5ZvtXMsQ5UF2dVX8KML6I1AobJEL3iAgJFhFMyROd42MeBxS3mxN3QBRPAgYnz4HnwBjBdJ5ZFqN7mCYA3Yyy3aACyJkgCOcu6ZHSDLTFwrVbg5mZl+gZ1/zwxRal5jn0ecuGicDoJZyZAb5d89S03w5RFfcC+zjUGEicD3bfZDpjcUOdTYYcRfoeUvI4NLHGY4D/Q0N0X8sLmDvhhVykAWImpaqSSdBH99hDRjRqSHETXhQI/fDBsAbLSc6H8f/bl5g5wPH6aR0MOCftU0d9FcNnVQCl73oTkf+PS0+6l/lkputPDxXakNnzCP69D57dFs1YeXXrxYx4cq9pXQVr1oEJOVn4ETxPM7Yh2kAGarrvxOY9Lkh1XnysxH2ZppVR4ccnMxInAxppiO8uvaLvjuyzEz8sBhCC7Q12Y5udLxQN79a/WbsuUvz3KkyDw+wJypfbaX9oBFxZ3Vj8WFAhqqleSd+g4QmuYzSg8URweih8jvIh0kp+MvrIFUjQG8+DU3XTBQvaWVOUoqTee/Z1dAGVXk0GJ3uVK771X1c+fgx5eSsg4szVOVpdOojxKd/Q8CyRO5Ytx/qhlI3hAwV1fZNW9bpypa+qVy0xMLV30p0wwB0N7nkL68HcYIiEMcGo+QViNIXencyxahZyAWV8KUBaCOQrgsLB63zlrSK7HFNhJLr+H6MxM9JVgaURep8gThLuxTl5Tt7H15ztYY5gKpDNSZ8YnjDUIxPVA/Ka7cW8+F1g11EGclFawNTlijOyOU/AzbmoCiCijNXYqK4EE/f61G+mmWCrx4Bw8HOSjr1t6GkLqPEq0JZ4Medz/dnuJ8lhRTJo95/EORMCpb3vtS5DdrVPm39xZ6dn21Dw0FecxF4G2sUWjy1J+SuEeaSrqkAzXKEeVa5Sxi/T7AQ+o6y12bAP8xbyWkAtCDowFkRzF4RmT5pN52KAGtsvM0IH6ilWm9/PK3l5dPRiDRHxFJo+t0jClSHbgMjP94fSZH8xtHvH4R5ApMBFpZ3eHcDrRyEhnFGwp6kNuTjxio8M4cKdciioeSeQ+oXBWUFRsg45nKuIXln1AVM+e+sA6l2lEL3kZUHobbz/0V9pDFahBgOi9MbCcruYHhPRec6kremPBVZNNT8++gRy2mpgqUBcJpyCF6WFZulAreBJtIXxAFQIGVuRsgfx5C5JXFO/CDaZybt1hoRivnmv/I92UijphMTDOpaVCB/EOrb+kcABBkzFodlywnPNAYmrOcntFNr9ZXeXr9D8mYBffw6vU2f5SK9oitdBv8v2/q8N/DVmtruYTb2B1Wn4OxTqDQdXeyqoUm3xqQFF0cHiCaRLamYbEj1KOvwN8CYatCriyRqr3xvym54xt443gKY5kZCrQdb4zAb9Lh4R/pEPQGoiFPV0n6/z9gxWFfWy7/Hny9kIYPHH+1HFTOACTxvAo4KinFDiSQiFDtNmhUwJRFEUsSE5kAyD3KMaK+YXhezH9BNbMNaB1vnD6nSr4AAAA==");
  background-size:cover;background-position:center 42%;background-repeat:no-repeat}
.hero::before{content:"";position:absolute;inset:0;pointer-events:none;
  background:linear-gradient(180deg,rgba(5,12,24,.34) 0%,rgba(5,12,24,.52) 42%,rgba(7,16,31,.93) 100%)}
[data-theme="light"] .hero::before{
  background:linear-gradient(180deg,rgba(244,250,255,.42) 0%,rgba(238,246,253,.72) 42%,rgba(237,242,249,.96) 100%)}
.stars{display:none}
.brand-row{margin-top:10px}
.brand .from{text-shadow:0 2px 12px rgba(0,0,0,.75)}
[data-theme="light"] .brand .from{text-shadow:0 1px 8px rgba(255,255,255,.85)}
.brand .slogan{text-shadow:0 1px 6px rgba(0,0,0,.6)}
[data-theme="light"] .brand .slogan{text-shadow:0 1px 6px rgba(255,255,255,.8)}

/* ===== شاشة القسم ===== */
.screen{position:fixed;inset:0;z-index:50;background:var(--bg);display:flex;flex-direction:column;
  transform:translateX(-100%);transition:transform .28s cubic-bezier(.3,.8,.3,1);max-width:480px;margin:0 auto}
.screen.open{transform:translateX(0)}
.screen-head{padding:14px 14px 12px;background:var(--surface);border-bottom:1px solid var(--line);
  display:flex;align-items:center;gap:10px;flex-shrink:0}
.screen-head .back{width:38px;height:38px;border-radius:12px;border:1px solid var(--line);
  background:var(--surface-2);color:var(--text);font-size:17px;cursor:pointer;flex-shrink:0}
.screen-head h2{margin:0;font-family:'Cairo',sans-serif;font-size:17px;font-weight:700;flex:1}
.screen-head .count{font-size:11px;color:var(--muted);font-weight:600}
.screen-search{padding:10px 14px 0;flex-shrink:0}
.screen-search input{width:100%;padding:11px 14px;border-radius:13px;border:1px solid var(--line);
  background:var(--surface);color:var(--text);font-family:inherit;font-size:14px;outline:none}
.screen-body{flex:1;overflow-y:auto;padding:12px 14px 28px;-webkit-overflow-scrolling:touch}
.biz{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:13px;margin-bottom:10px;
  display:flex;gap:12px;box-shadow:var(--shadow);position:relative}
.biz.featured{border-color:var(--gold)}
.biz .tag{position:absolute;top:-8px;left:12px;background:linear-gradient(180deg,#FBC55E,#E29614);
  color:#3A2200;font-size:10px;font-weight:700;padding:2px 9px;border-radius:8px}
.biz .thumb{width:60px;height:60px;border-radius:13px;flex-shrink:0;object-fit:cover;
  background:var(--surface-2);display:grid;place-items:center;font-size:24px}
.biz .info{flex:1;min-width:0}
.biz .info h3{margin:0 0 3px;font-size:15px;font-family:'Cairo',sans-serif;font-weight:700}
.biz .info p{margin:0 0 3px;font-size:12px;color:var(--muted);line-height:1.5}
.biz .acts{display:flex;gap:7px;margin-top:8px;flex-wrap:wrap}
.biz .acts a{font-size:11.5px;font-weight:700;text-decoration:none;padding:7px 12px;border-radius:10px;
  border:1px solid var(--line);color:var(--text);background:var(--surface-2)}
.biz .acts a.call{background:linear-gradient(180deg,#FBC55E,#E29614);color:#3A2200;border-color:transparent}
.biz .acts a.wa{background:#1EA55A;color:#fff;border-color:transparent}
.state{text-align:center;padding:44px 20px;color:var(--muted);font-size:13.5px;line-height:1.9}
.state b{display:block;color:var(--text);font-size:15px;margin-bottom:6px;font-family:'Cairo',sans-serif}
.spin{width:26px;height:26px;border:3px solid var(--line);border-top-color:var(--gold);
  border-radius:50%;margin:0 auto 14px;animation:sp .8s linear infinite}
@keyframes sp{to{transform:rotate(360deg)}}

/* ===== شريط المحافظات ===== */
.govbar{display:flex;gap:7px;overflow-x:auto;padding:10px 14px 4px;scrollbar-width:none;flex-shrink:0}
.govbar::-webkit-scrollbar{display:none}
.govbar button{flex-shrink:0;border:1px solid var(--line);background:var(--surface);color:var(--muted);
  padding:7px 14px;border-radius:20px;font-family:inherit;font-size:12.5px;font-weight:700;cursor:pointer}
.govbar button.on{background:linear-gradient(180deg,#FBC55E,#E29614);color:#3A2200;border-color:transparent}

/* ===== قائمة المزيد ===== */
.menu{padding:10px 14px 30px}
.menu h3{margin:18px 4px 9px;font-size:12px;font-weight:700;color:var(--muted);letter-spacing:.3px}
.menu h3:first-child{margin-top:6px}
.mrow{display:flex;align-items:center;gap:13px;width:100%;text-align:right;cursor:pointer;
  background:var(--surface);border:1px solid var(--line);border-radius:15px;padding:14px 15px;
  margin-bottom:8px;color:var(--text);font-family:inherit;font-size:14.5px;font-weight:600;
  text-decoration:none;transition:border-color .18s}
.mrow:hover{border-color:var(--gold)}
.mrow .mi{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;
  background:var(--surface-2);font-size:16px;flex-shrink:0}
.mrow .mt{flex:1;min-width:0}
.mrow .mt small{display:block;font-size:11.5px;color:var(--muted);font-weight:500;margin-top:2px}
.mrow .arrow{color:var(--muted);font-size:15px}
.mrow .val{font-size:12.5px;color:var(--gold);font-weight:700}
.about{background:var(--surface);border:1px solid var(--line);border-radius:15px;padding:16px;
  font-size:13px;line-height:1.9;color:var(--muted);margin-top:6px}
.about b{color:var(--text)}

/* ===== شبكة المحافظات ===== */
.govgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:9px;padding:14px}
.govgrid button{border:1px solid var(--line);background:var(--surface);color:var(--text);
  border-radius:14px;padding:15px 10px;font-family:'Cairo',sans-serif;font-size:14.5px;
  font-weight:700;cursor:pointer}
.govgrid button.on{border-color:var(--gold);color:var(--gold)}
.govgrid button.all{grid-column:1/-1;background:var(--surface-2)}

/* ===== نموذج أضف محلك ===== */
.jform{padding:16px 14px 30px}
.jform .lead{color:var(--muted);font-size:13.5px;line-height:1.9;margin:0 0 14px}
.jform label{display:block;font-size:12.5px;font-weight:700;margin:0 0 6px;color:var(--muted)}
.jform input,.jform select,.jform textarea{width:100%;padding:13px 14px;border-radius:13px;
  border:1px solid var(--line);background:var(--surface);color:var(--text);
  font-family:inherit;font-size:14.5px;outline:none;margin-bottom:13px}
.jform input:focus,.jform select:focus,.jform textarea:focus{border-color:var(--gold)}
.jform textarea{min-height:84px;resize:vertical}
.jform button{width:100%;padding:15px;border:0;border-radius:13px;cursor:pointer;
  font-family:'Cairo',sans-serif;font-weight:700;font-size:15.5px;color:#3A2200;
  background:linear-gradient(180deg,#FBC55E,#E29614)}
.jform button:disabled{opacity:.6}
.jperks{list-style:none;margin:0 0 16px;padding:0;display:grid;gap:9px}
.jperks li{display:flex;gap:9px;font-size:13.5px;line-height:1.6}
.jperks li::before{content:"✓";color:var(--gold);font-weight:900}
[data-theme="dark"] #results,[data-theme="dark"] #results *,[data-theme="dark"] .results,[data-theme="dark"] .results *,[data-theme="dark"] [class*="result"],[data-theme="dark"] [class*="result"] *,[data-theme="dark"] .zf-res,[data-theme="dark"] .zf-res *{color:#fff !important;opacity:1 !important;font-weight:700 !important}
[data-theme="light"] #results,[data-theme="light"] #results *,[data-theme="light"] .results,[data-theme="light"] .results *,[data-theme="light"] [class*="result"],[data-theme="light"] [class*="result"] *,[data-theme="light"] .zf-res,[data-theme="light"] .zf-res *{color:#000 !important;opacity:1 !important;font-weight:700 !important}
/* ===== إطار الموقع على الحاسبة ===== */
body{background:#060B14}
[data-theme="light"] body{background:#DCE6F2}
.page-bg{position:fixed;inset:0;z-index:-2;background-size:cover;background-position:center;
  filter:blur(26px) saturate(1.1);transform:scale(1.12);opacity:.45}
.page-bg::after{content:"";position:absolute;inset:0;background:rgba(4,9,18,.66)}
[data-theme="light"] .page-bg::after{background:rgba(226,238,250,.72)}
.app{background:var(--bg);min-height:100vh}
@media (min-width:900px){
  .app{margin:26px auto 26px;border-radius:26px;overflow:hidden;min-height:auto;
    box-shadow:0 40px 90px rgba(0,0,0,.6),0 0 0 1px var(--line)}
  .tabbar{position:sticky;bottom:0;border-radius:0 0 26px 26px;margin:0}
  body{padding-bottom:0}
  .screen{border-radius:26px;top:26px;bottom:26px;overflow:hidden}
  .site-side{position:fixed;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;
    gap:22px;width:280px;color:#EAF1FC;pointer-events:none;z-index:1}
  .site-side.right{right:max(24px,calc(50% - 500px))}
  .site-side h1{margin:0;font-family:'Cairo',sans-serif;font-size:40px;line-height:1.2;font-weight:900}
  .site-side h1 em{font-style:normal;display:block;
    background:linear-gradient(180deg,#FFE9A8,#F5B93F 45%,#C7841A);
    -webkit-background-clip:text;background-clip:text;color:transparent}
  .site-side p{margin:0;font-size:15px;line-height:1.9;color:#A8BBD8}
  .site-side .stat{display:flex;gap:22px;margin-top:4px}
  .site-side .stat b{display:block;font-family:'Cairo',sans-serif;font-size:24px;color:#F2A93B}
  .site-side .stat span{font-size:12.5px;color:#8FA1BF}
  [data-theme="light"] .site-side{color:#12202F}

  [data-theme="light"] .site-side p{color:#4A6280}
  [data-theme="light"] .site-side .stat span{color:#5D7288}
}
@media (max-width:899px){ .site-side{display:none} }

/* ===== نموذج أضف محلك ===== */
.jform{padding:16px 14px 30px}
.jform .lead{color:var(--muted);font-size:13.5px;line-height:1.9;margin:0 0 16px}
.jform label{display:block;font-size:12.5px;font-weight:700;margin:0 0 6px;color:var(--muted)}
.jform input,.jform select,.jform textarea{width:100%;padding:13px 14px;border-radius:13px;
  border:1px solid var(--line);background:var(--surface);color:var(--text);
  font-family:inherit;font-size:14.5px;outline:none;margin-bottom:13px}
.jform input:focus,.jform select:focus,.jform textarea:focus{border-color:var(--gold)}
.jform textarea{min-height:86px;resize:vertical}
.jform button{width:100%;padding:15px;border:0;border-radius:13px;cursor:pointer;
  font-family:'Cairo',sans-serif;font-weight:700;font-size:15.5px;color:#3A2200;
  background:linear-gradient(180deg,#FBC55E,#E29614)}
.jform button:disabled{opacity:.6}
.jperks{list-style:none;margin:0 0 18px;padding:0;display:grid;gap:9px}
.jperks li{display:flex;gap:9px;font-size:13.5px;line-height:1.6}
.jperks li::before{content:"✓";color:var(--gold);font-weight:900}

/* ===== إعلانات المحافظات ===== */
.citygrid{display:grid;grid-template-columns:repeat(2,1fr);gap:9px;padding:2px 0 8px}
.citycard{position:relative;border:1px solid var(--line);background:var(--surface);color:var(--text);
  border-radius:16px;padding:15px 12px;cursor:pointer;font-family:inherit;text-align:right;
  display:flex;align-items:center;gap:10px;transition:border-color .18s,transform .15s}
.citycard:hover{border-color:var(--gold)}
.citycard:active{transform:scale(.97)}
.citycard .pin{width:32px;height:32px;border-radius:11px;flex-shrink:0;display:grid;place-items:center;
  background:linear-gradient(160deg,#37D2CE,#0E8C93);font-size:15px}
.citycard .cn{font-family:'Cairo',sans-serif;font-weight:700;font-size:14.5px;line-height:1.3}
.citycard .cc{font-size:10.5px;color:var(--muted);margin-top:2px}
.citycard.all{grid-column:1/-1;border-color:var(--gold)}
.citycard.all .pin{background:linear-gradient(160deg,#FBC55E,#D2840F)}
.sechead{font-size:12.5px;color:var(--muted);font-weight:700;margin:4px 4px 10px}
.adcard{position:relative;border-radius:18px;padding:16px;margin-bottom:10px;overflow:hidden;
  background:linear-gradient(150deg,#1D8C90,#0B5254);border:1px solid rgba(255,255,255,.14);
  box-shadow:0 10px 22px rgba(0,0,0,.3)}
.adcard::before{content:"";position:absolute;inset:0 0 55% 0;
  background:linear-gradient(180deg,rgba(255,255,255,.16),transparent)}
.adcard.hot{background:linear-gradient(150deg,#E0972A,#9A5305)}
.adcard h3{position:relative;margin:0 0 5px;font-family:'Cairo',sans-serif;font-size:16px;color:#fff}
.adcard p{position:relative;margin:0;font-size:13px;color:rgba(255,255,255,.85);line-height:1.7}
.adcard .meta{position:relative;display:flex;align-items:center;gap:8px;margin-top:12px;flex-wrap:wrap}
.adcard .chip{background:rgba(0,0,0,.28);color:#fff;font-size:11px;font-weight:700;
  padding:5px 11px;border-radius:9px}
.adcard .cta{background:#fff;color:#20303F;font-size:12.5px;font-weight:700;text-decoration:none;
  padding:8px 15px;border-radius:11px}

/* ===== مسار التصفح ===== */
.crumb{display:flex;align-items:center;gap:7px;flex-wrap:wrap;margin-bottom:14px;font-size:12.5px}
.crumb button{border:1px solid var(--line);background:var(--surface);color:var(--muted);
  padding:7px 13px;border-radius:11px;font-family:inherit;font-size:12.5px;font-weight:700;cursor:pointer}
.crumb button:hover{border-color:var(--gold);color:var(--text)}
.crumb .sep{color:var(--muted)}
.crumb .now{color:var(--gold);font-weight:700}
.citycard .pin.d{background:linear-gradient(160deg,#7B8CF0,#2E3C9E)}

/* ===== الحساب ===== */
.acct{padding:18px 14px 30px;text-align:center}
.acct .ava{width:82px;height:82px;border-radius:50%;margin:0 auto 12px;object-fit:cover;
  background:var(--surface-2);border:2px solid var(--gold);display:grid;place-items:center;font-size:32px}
.acct h3{margin:0 0 3px;font-family:'Cairo',sans-serif;font-size:19px}
.acct .em{color:var(--muted);font-size:13px;margin-bottom:18px;word-break:break-all}
.gbtn{display:flex;align-items:center;justify-content:center;gap:11px;width:100%;padding:15px;
  border-radius:14px;border:1px solid var(--line);background:#fff;color:#1F1F1F;cursor:pointer;
  font-family:'Cairo',sans-serif;font-weight:700;font-size:15.5px}
.gbtn svg{width:20px;height:20px;flex-shrink:0}
.signout{width:100%;padding:14px;border-radius:13px;border:1px solid var(--line);
  background:var(--surface);color:#E4635B;font-family:inherit;font-weight:700;font-size:14.5px;
  cursor:pointer;margin-top:8px}
.acct .why{color:var(--muted);font-size:13px;line-height:1.9;margin:16px 4px 20px;text-align:right}
.acct .why b{color:var(--text);display:block;margin-bottom:8px;font-family:'Cairo',sans-serif;font-size:15px}
.acct .why li{margin-bottom:6px}
.acct ul{margin:0;padding-inline-start:18px}

/* ===== زر المفضلة على البطاقة ===== */
.biz{padding-inline-end:44px}
.fav{position:absolute;top:12px;inset-inline-end:12px;width:32px;height:32px;border-radius:11px;
  border:1px solid var(--line);background:var(--surface-2);color:var(--muted);cursor:pointer;
  font-size:15px;line-height:1;display:grid;place-items:center;padding:0}
.fav.on{color:#E4635B;border-color:#E4635B}
/* قلب المفضلة للسوق والإعلانات — نفس شكل .fav */
.zshare{position:absolute;top:58px;inset-inline-end:12px;width:38px;height:38px;border-radius:12px;
  display:grid;place-items:center;font-size:15px;cursor:pointer;z-index:3;
  background:rgba(20,40,70,.55);border:1px solid rgba(255,255,255,.14);backdrop-filter:blur(4px)}
.zshare:active{transform:scale(.9)}
.mfav{position:absolute;top:12px;inset-inline-end:12px;width:38px;height:38px;border-radius:12px;
  border:1px solid rgba(255,255,255,.18);background:rgba(10,20,40,.65);color:#fff;cursor:pointer;
  font-size:18px;line-height:1;display:grid;place-items:center;padding:0;z-index:10;backdrop-filter:blur(4px)}
.mfav.on{color:#E4635B;border-color:#E4635B}
.adcard{position:relative}

/* ===== شاشة موقعي ===== */
.loc{padding:16px 14px 30px}
.locmap{position:relative;background:var(--surface);border:1px solid var(--line);
  border-radius:20px;padding:14px;margin-bottom:16px;overflow:hidden}
.locmap svg{width:100%;height:auto;display:block;max-height:44vh}
.pin-me{animation:pulse 1.8s ease-in-out infinite;transform-origin:center}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.35}}
.locinfo{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:16px;
  margin-bottom:12px}
.locinfo .big{font-family:'Cairo',sans-serif;font-size:21px;font-weight:900;color:var(--gold);
  margin-bottom:4px}
.locinfo .sub{font-size:13.5px;color:var(--muted);line-height:1.8}
.locinfo .co{font-size:11.5px;color:var(--muted);margin-top:9px;direction:ltr;text-align:right;
  font-family:ui-monospace,monospace}
.locbtn{width:100%;padding:15px;border:0;border-radius:13px;cursor:pointer;margin-bottom:9px;
  font-family:'Cairo',sans-serif;font-weight:700;font-size:15px;
  background:linear-gradient(180deg,#FBC55E,#E29614);color:#3A2200}
.locbtn.ghost{background:var(--surface);border:1px solid var(--line);color:var(--text)}

/* ===== بطاقة التوصيل بالصفحة الرئيسية ===== */
.delcard{margin:14px 12px 0;padding:15px 16px;border-radius:20px;position:relative;overflow:hidden;
  display:flex;align-items:center;gap:13px;cursor:pointer;width:calc(100% - 24px);
  border:1px solid rgba(255,255,255,.14);text-align:right;font-family:inherit;
  background:linear-gradient(135deg,#0E7C6B,#0A4C58 60%,#123A6B);
  box-shadow:0 10px 24px rgba(0,0,0,.3)}
.delcard::before{content:"";position:absolute;inset:0 0 60% 0;
  background:linear-gradient(180deg,rgba(255,255,255,.16),transparent)}
.delcard .di{width:48px;height:48px;border-radius:15px;flex-shrink:0;display:grid;place-items:center;
  background:rgba(255,255,255,.14);font-size:24px;position:relative}
.delcard .dt{flex:1;position:relative;min-width:0}
.delcard .dt b{display:block;font-family:'Cairo',sans-serif;font-size:16px;color:#fff;margin-bottom:3px}
.delcard .dt span{font-size:11.5px;color:rgba(255,255,255,.8);line-height:1.6}
.delcard .go{position:relative;background:#fff;color:#0B4A44;border-radius:11px;padding:9px 14px;
  font-size:12.5px;font-weight:700;white-space:nowrap}

/* ===== شاشة التوصيل ===== */
.tabs{display:flex;gap:8px;padding:12px 14px 0;flex-shrink:0}
.tabs button{flex:1;padding:11px;border-radius:12px;border:1px solid var(--line);
  background:var(--surface);color:var(--muted);font-family:'Cairo',sans-serif;font-weight:700;
  font-size:13.5px;cursor:pointer}
.tabs button.on{background:linear-gradient(180deg,#FBC55E,#E29614);color:#3A2200;border-color:transparent}
.dpane{padding:14px}
.dpane[hidden]{display:none}
.trip{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:15px;margin-bottom:12px}
.trip h4{margin:0 0 11px;font-family:'Cairo',sans-serif;font-size:14px;color:var(--gold)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.dpane label{display:block;font-size:12px;font-weight:700;margin:0 0 5px;color:var(--muted)}
.dpane select,.dpane input,.dpane textarea{width:100%;padding:12px 13px;border-radius:12px;
  border:1px solid var(--line);background:var(--surface-2);color:var(--text);
  font-family:inherit;font-size:14px;outline:none;margin-bottom:11px}
.dpane select:focus,.dpane input:focus,.dpane textarea:focus{border-color:var(--gold)}
.dpane textarea{min-height:70px;resize:vertical}
.dist{background:var(--surface-2);border:1px dashed var(--line);border-radius:14px;padding:13px;
  text-align:center;margin-bottom:12px;font-size:13px;color:var(--muted);line-height:1.8}
.dist b{display:block;color:var(--gold);font-family:'Cairo',sans-serif;font-size:20px;margin-bottom:2px}
.dsend{width:100%;padding:15px;border:0;border-radius:13px;cursor:pointer;
  font-family:'Cairo',sans-serif;font-weight:700;font-size:15.5px;color:#3A2200;
  background:linear-gradient(180deg,#FBC55E,#E29614)}
.dsend:disabled{opacity:.6}
.cour{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:14px;
  margin-bottom:10px;position:relative}
.cour.featured{border-color:var(--gold)}
.cour h3{margin:0 0 4px;font-family:'Cairo',sans-serif;font-size:15.5px}
.cour p{margin:0 0 4px;font-size:12.5px;color:var(--muted);line-height:1.6}
.cour .badges{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}
.cour .b{font-size:10.5px;font-weight:700;padding:4px 10px;border-radius:8px;
  background:var(--surface-2);color:var(--muted);border:1px solid var(--line)}
.cour .b.ok{color:#2BB673;border-color:rgba(43,182,115,.4)}

/* ===== لوحة صاحب المحل ===== */
.shop{padding:14px}
.shopcard{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:16px;
  margin-bottom:11px;position:relative}
.shopcard.live{border-color:#2BB673}
.shopcard.wait{border-color:#E0972A}
.shopcard h3{margin:0 0 4px;font-family:'Cairo',sans-serif;font-size:16.5px}
.shopcard .where{font-size:12.5px;color:var(--muted);margin-bottom:10px}
.badge{display:inline-block;font-size:10.5px;font-weight:700;padding:4px 10px;border-radius:8px;
  border:1px solid var(--line);color:var(--muted);background:var(--surface-2)}
.badge.ok{color:#2BB673;border-color:rgba(43,182,115,.45)}
.badge.wait{color:#E0972A;border-color:rgba(224,151,42,.45)}
.badge.gold{background:linear-gradient(180deg,#FBC55E,#E29614);color:#3A2200;border-color:transparent}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:13px 0}
.stat{background:var(--surface-2);border:1px solid var(--line);border-radius:13px;padding:11px 6px;
  text-align:center}
.stat b{display:block;font-family:'Cairo',sans-serif;font-size:20px;color:var(--gold);line-height:1.2}
.stat span{font-size:10.5px;color:var(--muted)}
.rowbtns{display:flex;gap:8px;flex-wrap:wrap}
.rowbtns button,.rowbtns a{flex:1;min-width:110px;padding:11px;border-radius:12px;cursor:pointer;
  font-family:inherit;font-weight:700;font-size:13px;text-align:center;text-decoration:none;
  border:1px solid var(--line);background:var(--surface-2);color:var(--text)}
.rowbtns .prim{background:linear-gradient(180deg,#FBC55E,#E29614);color:#3A2200;border-color:transparent}
.subline{background:var(--surface-2);border:1px dashed var(--line);border-radius:13px;padding:12px;
  font-size:12.5px;color:var(--muted);line-height:1.8;margin-bottom:12px}
.subline b{color:var(--gold);font-family:'Cairo',sans-serif}

/* ===== صف الخدمات: توصيل + تكسي ===== */
.svcrow{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:14px 12px 0}
.svc{position:relative;overflow:hidden;border-radius:14px;padding:8px 11px;cursor:pointer;
  border:1px solid rgba(255,255,255,.14);text-align:right;font-family:inherit;
  display:grid;grid-template-columns:auto 1fr;align-items:center;gap:9px;box-shadow:0 6px 14px rgba(0,0,0,.24)}
.svc .si{grid-row:1/3}
.svc b{align-self:end}
.svc span{align-self:start}
.svc::before{content:"";position:absolute;inset:0 0 60% 0;
  background:linear-gradient(180deg,rgba(255,255,255,.17),transparent)}
.svc.del{background:linear-gradient(140deg,#0E7C6B,#0A4257)}
.svc.taxi{background:linear-gradient(140deg,#E0A32A,#8A4E06)}
.svc .si{width:32px;height:32px;border-radius:10px;display:grid;place-items:center;position:relative;
  background:rgba(255,255,255,.16);font-size:16px}
.svc b{position:relative;font-family:'Cairo',sans-serif;font-size:12.5px;color:#fff;display:block}
.svc span{position:relative;font-size:9.5px;color:rgba(255,255,255,.8);line-height:1.35}
.usehere{width:100%;padding:11px;border-radius:12px;cursor:pointer;margin-bottom:11px;
  border:1px dashed var(--line);background:var(--surface-2);color:var(--gold);
  font-family:inherit;font-weight:700;font-size:13px}

/* ===== صندوق السعر ===== */
.price{background:linear-gradient(150deg,#13543F,#0B3B4D);border:1px solid rgba(255,255,255,.14);
  border-radius:18px;padding:16px;margin-bottom:12px;position:relative;overflow:hidden}
.price::before{content:"";position:absolute;inset:0 0 60% 0;
  background:linear-gradient(180deg,rgba(255,255,255,.14),transparent)}
.price .lbl{position:relative;font-size:12px;color:rgba(255,255,255,.75);margin-bottom:3px}
.price .amt{position:relative;font-family:'Cairo',sans-serif;font-size:30px;font-weight:900;color:#FFD98A;
  line-height:1.15;margin-bottom:8px}
.price .amt small{font-size:14px;font-weight:700;color:rgba(255,255,255,.8)}
.price .brk{position:relative;font-size:11.5px;color:rgba(255,255,255,.78);line-height:1.85}
.price .brk span{display:block}
.price .warn{position:relative;margin-top:9px;font-size:11px;color:rgba(255,255,255,.6);
  border-top:1px solid rgba(255,255,255,.14);padding-top:8px}

/* ===== لوحة الأسعار ===== */
.rates{padding:14px}
.rateblk{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:15px;
  margin-bottom:12px}
.rateblk h4{margin:0 0 12px;font-family:'Cairo',sans-serif;font-size:14.5px;color:var(--gold)}
.rateblk .two{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.rateblk label{display:block;font-size:11.5px;font-weight:700;margin:0 0 5px;color:var(--muted)}
.rateblk input{width:100%;padding:12px;border-radius:12px;border:1px solid var(--line);
  background:var(--surface-2);color:var(--text);font-family:inherit;font-size:14px;
  outline:none;margin-bottom:10px;direction:ltr;text-align:center}
.rateblk input:focus{border-color:var(--gold)}

/* ===== رفع الصور ===== */
.upl{margin-bottom:10px}
.uplbtn{display:block;width:100%;padding:13px;border:1px dashed var(--line);border-radius:13px;
  background:var(--surface-2);color:var(--muted);font-family:inherit;font-size:13.5px;font-weight:700;
  text-align:center;cursor:pointer;transition:.15s}
.uplbtn:hover{border-color:var(--gold);color:var(--gold)}
.uplbox{position:relative;margin-top:9px}
.uplbox:empty{display:none}
/* شبكة صور متعددة داخل النموذج */
.uplgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:9px}
.uplgrid:empty{display:none}
.uplcell{position:relative;aspect-ratio:1/1}
.uplcell img{width:100%;height:100%;object-fit:cover;border-radius:11px;border:1px solid var(--line);display:block}
.uplcell .uplx{width:24px;height:24px;font-size:12px;top:5px;inset-inline-end:5px}
/* معرض الصور داخل كارت الإعلان */
.mkgal{display:flex;gap:7px;overflow-x:auto;margin:8px 0 4px;padding-bottom:3px;
  scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch}
.mkgal img{height:150px;min-width:62%;object-fit:cover;border-radius:12px;
  border:1px solid var(--line);scroll-snap-align:start;flex:0 0 auto;cursor:pointer}
.mkgal.one img{min-width:100%}
/* عارض الصورة بالحجم الكامل */
.zfLB{position:fixed;inset:0;z-index:9999;background:rgba(4,7,14,.94);display:none;
  place-items:center;padding:20px}
.zfLB.open{display:grid}
.zfLB img{max-width:100%;max-height:86vh;border-radius:14px;display:block}
.zfLB button{position:absolute;top:18px;inset-inline-end:18px;width:40px;height:40px;border-radius:13px;
  border:0;background:rgba(255,255,255,.14);color:#fff;font-size:18px;cursor:pointer}
.uplbox img{width:100%;max-height:210px;object-fit:cover;border-radius:13px;border:1px solid var(--line);display:block}
.uplx{position:absolute;top:8px;inset-inline-end:8px;width:30px;height:30px;border-radius:10px;
  border:0;background:rgba(8,12,22,.82);color:#fff;font-size:14px;cursor:pointer;line-height:1;
  display:grid;place-items:center;padding:0}
.uplmsg{font-size:11.5px;color:var(--muted);margin-top:6px;min-height:14px}
.uplmsg.bad{color:#F2777A}

/* ===== ضع إعلانك هنا + محافظتي ===== */
.plans{padding:14px}
.plan{background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:15px;margin-bottom:12px}
.plan.sel{border-color:var(--gold);box-shadow:0 0 0 1px var(--gold) inset}
.plan h4{margin:0 0 4px;font-family:'Cairo',sans-serif;font-size:15.5px;color:var(--gold)}
.plan p{margin:0 0 10px;font-size:12.5px;color:var(--muted);line-height:1.6}
.mgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin-top:10px}
.mgrid button{padding:10px 4px;border-radius:12px;border:1px solid var(--line);background:var(--surface-2);
  color:var(--text);font-family:inherit;font-size:12.5px;font-weight:700;cursor:pointer;line-height:1.3}
.mgrid button.on{border-color:var(--gold);color:var(--gold);background:rgba(251,197,94,.10)}
.mgrid button:disabled{opacity:.35;cursor:default}
.ptot{margin-top:12px;background:var(--surface-2);border:1px dashed var(--line);border-radius:14px;
  padding:13px;text-align:center}
.ptot .amt{font-family:'Cairo',sans-serif;font-size:23px;font-weight:800;color:var(--gold);direction:ltr}
.ptot .amt small{font-size:12px;color:var(--muted);font-weight:400}
.ptot .sub{font-size:11.5px;color:var(--muted);margin-top:3px}
.govhead{padding:14px 14px 0}
.govnow{display:flex;align-items:center;gap:10px;background:var(--surface);border:1px solid var(--line);
  border-radius:16px;padding:13px 14px;margin-bottom:10px}
.govnow .gv{flex:1;min-width:0}
.govnow .gv b{display:block;font-family:'Cairo',sans-serif;font-size:16px;color:var(--gold)}
.govnow .gv span{font-size:11.5px;color:var(--muted)}
.govnow button{padding:9px 13px;border-radius:11px;border:1px solid var(--line);background:var(--surface-2);
  color:var(--text);font-family:inherit;font-size:12px;font-weight:700;cursor:pointer;white-space:nowrap}
.govnow button:hover{border-color:var(--gold);color:var(--gold)}
.locbig{width:100%;padding:14px;border:0;border-radius:14px;cursor:pointer;margin-bottom:12px;
  font-family:'Cairo',sans-serif;font-size:14.5px;font-weight:700;color:#2A1B00;
  background:linear-gradient(160deg,#FBC55E,#D2840F)}
.qchips{display:flex;gap:7px;overflow-x:auto;padding:2px 14px 12px;scrollbar-width:none}
.qchips::-webkit-scrollbar{display:none}
.qchips button{flex:0 0 auto;padding:9px 14px;border-radius:999px;border:1px solid var(--line);
  background:var(--surface-2);color:var(--muted);font-family:inherit;font-size:12.5px;font-weight:700;cursor:pointer}
.qchips button.on{border-color:var(--gold);color:var(--gold);background:rgba(251,197,94,.10)}
.seclbl{padding:0 14px 8px;font-size:12px;font-weight:800;color:var(--muted);font-family:'Cairo',sans-serif}

/* ===== السوق ===== */
.mkbar{display:flex;gap:8px;padding:12px 14px 8px;align-items:center}
.mkseg{display:flex;flex:1;background:var(--surface-2);border:1px solid var(--line);border-radius:13px;padding:3px;gap:3px}
.mkseg button{flex:1;padding:10px;border:0;border-radius:10px;background:transparent;color:var(--muted);
  font-family:'Cairo',sans-serif;font-weight:700;font-size:13.5px;cursor:pointer}
.mkseg button.on{background:linear-gradient(160deg,#FBC55E,#D2840F);color:#2A1B00}
.mkadd{flex:0 0 auto;padding:11px 14px;border:0;border-radius:13px;cursor:pointer;
  font-family:'Cairo',sans-serif;font-weight:800;font-size:13.5px;color:#2A1B00;
  background:linear-gradient(160deg,#FBC55E,#D2840F);white-space:nowrap}
.mkitem{position:relative;background:var(--surface);border:1px solid var(--line);border-radius:16px;
  padding:13px 14px;margin-bottom:10px}
.mkitem h3{margin:0 0 4px;font-family:'Cairo',sans-serif;font-size:15px}
.mkitem .mkp{color:var(--gold);font-weight:800;font-size:14px;margin:0 0 6px;direction:ltr;text-align:right}
.mkitem p{margin:0 0 6px;font-size:12.5px;color:var(--muted);line-height:1.6}
.mkitem .mkmeta{font-size:11.5px;color:var(--muted);margin-bottom:8px}
.mkitem .kind{position:absolute;top:12px;inset-inline-start:12px;font-size:10.5px;font-weight:800;
  padding:3px 9px;border-radius:999px}
.mkitem .kind.sell{background:rgba(64,190,120,.16);color:#5FD79A}
.mkitem .kind.buy{background:rgba(123,140,240,.18);color:#9AA8F5}
.mkform{padding:14px}
.mkform label{display:block;font-size:12px;font-weight:700;margin:0 0 5px;color:var(--muted)}
.mkform input,.mkform select,.mkform textarea{width:100%;padding:12px;border-radius:12px;
  border:1px solid var(--line);background:var(--surface-2);color:var(--text);font-family:inherit;
  font-size:14px;outline:none;margin-bottom:11px}
.mkform textarea{min-height:88px;resize:vertical}
.mkform input:focus,.mkform select:focus,.mkform textarea:focus{border-color:var(--gold)}
.hint{font-size:11.5px;color:var(--muted);margin:-6px 0 12px}

/* ===== تفاوض على إعلان السوق ===== */
.mkhint{flex:1;font-size:12px;color:var(--muted);line-height:1.5}
.vseg{display:flex;gap:8px;margin:2px 0 4px}
.vseg button{flex:1;padding:13px 10px;border-radius:13px;border:1.5px solid var(--line);
  background:var(--surface-2);color:var(--text);font-family:'Cairo',sans-serif;
  font-size:14px;font-weight:800;cursor:pointer;transition:all .15s ease}
.vseg button.on{background:linear-gradient(180deg,#FBC55E,#E29614);color:#3A2200;border-color:transparent;
  box-shadow:0 4px 12px rgba(226,150,20,.4)}
.vseg button:active{transform:scale(.96)}
.chatbtn{padding:9px 13px;border-radius:11px;border:1px solid var(--line);background:var(--surface-2);
  color:var(--muted);font-family:inherit;font-size:12.5px;font-weight:700;cursor:pointer}
.chatbtn:hover{border-color:var(--gold);color:var(--gold)}
.thread{display:none;margin-top:11px;border-top:1px dashed var(--line);padding-top:11px}
.thread.open{display:block}
.msg{background:var(--surface-2);border-radius:12px;padding:9px 11px;margin-bottom:7px}
.msg b{display:block;font-size:11.5px;color:var(--gold);font-family:'Cairo',sans-serif}
.msg span{font-size:13px;line-height:1.6;white-space:pre-wrap}
.msg i{display:block;font-size:10.5px;color:var(--muted);margin-top:3px;font-style:normal}
.chatform{display:flex;gap:6px;margin-top:8px}
.chatform input{flex:1;min-width:0;padding:11px;border-radius:11px;border:1px solid var(--line);
  background:var(--surface-2);color:var(--text);font-family:inherit;font-size:13px;outline:none}
.chatform input:focus{border-color:var(--gold)}
.chatform input.nm{flex:0 0 96px}
.chatform button{flex:0 0 auto;padding:11px 15px;border:0;border-radius:11px;cursor:pointer;
  font-family:'Cairo',sans-serif;font-weight:800;font-size:13px;color:#2A1B00;
  background:linear-gradient(160deg,#FBC55E,#D2840F)}
.thread .empty{font-size:12px;color:var(--muted);padding:4px 2px 8px}

/* ===== الإشعارات ===== */
.notifs{padding:12px 14px 28px}
.nrow{display:flex;gap:11px;width:100%;text-align:start;align-items:flex-start;
  background:var(--surface);border:1px solid var(--line);border-radius:15px;
  padding:12px 13px;margin-bottom:9px;cursor:pointer;font-family:inherit;color:var(--text)}
.nrow.new{border-color:rgba(251,197,94,.45);background:rgba(251,197,94,.06)}
.nrow:hover{border-color:var(--gold)}
.nrow .ni{flex:0 0 auto;font-size:20px;line-height:1.2}
.nrow .nt{flex:1;min-width:0}
.nrow .nt b{display:block;font-family:'Cairo',sans-serif;font-size:13.5px;margin-bottom:2px}
.nrow .nt small{display:block;font-size:12.5px;color:var(--muted);line-height:1.6;
  overflow:hidden;text-overflow:ellipsis;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical}
.nrow .nt i{display:block;font-size:10.5px;color:var(--muted);margin-top:4px;font-style:normal}

/* ===== زر المشاركة على البطاقة ===== */
.biz{padding-inline-end:44px}
.shr{position:absolute;top:52px;inset-inline-end:12px;width:32px;height:32px;border-radius:11px;
  border:1px solid var(--line);background:var(--surface-2);color:var(--muted);cursor:pointer;
  font-size:14px;line-height:1;display:grid;place-items:center;padding:0}
.shr:hover{color:var(--gold);border-color:var(--gold)}

/* ===== بطاقة التوصيل عريضة ===== */
.svcrow{grid-template-columns:1fr !important}
.svc.del{min-height:auto}
.svc .si{width:46px;height:46px;font-size:23px}
.svc b{font-size:17px}
.svc span{font-size:12px}

/* ===== لوحة المدير ===== */
.adm{padding:14px}
.adm .login{max-width:420px;margin:30px auto;text-align:center}
.adm .login .lk{font-size:44px;margin-bottom:10px}
.adm .login h3{margin:0 0 6px;font-family:'Cairo',sans-serif;font-size:19px}
.adm .login p{color:var(--muted);font-size:13px;margin:0 0 20px;line-height:1.8}
.adm input,.adm select,.adm textarea{width:100%;padding:13px 14px;border-radius:13px;
  border:1px solid var(--line);background:var(--surface);color:var(--text);
  font-family:inherit;font-size:14.5px;outline:none;margin-bottom:11px}
.adm input:focus,.adm select:focus,.adm textarea:focus{border-color:var(--gold)}
.adm textarea{min-height:70px;resize:vertical}
.adm label{display:block;font-size:12px;font-weight:700;margin:0 0 5px;color:var(--muted);text-align:right}
.admbtn{width:100%;padding:15px;border:0;border-radius:13px;cursor:pointer;
  font-family:'Cairo',sans-serif;font-weight:700;font-size:15.5px;color:#3A2200;
  background:linear-gradient(180deg,#FBC55E,#E29614)}
.admbtn:disabled{opacity:.6}
.admbtn.ghost{background:var(--surface);border:1px solid var(--line);color:var(--text)}
.admbtn.danger{background:var(--surface);border:1px solid rgba(228,99,91,.5);color:#E4635B}
.admtabs{display:flex;gap:7px;overflow-x:auto;padding:0 0 12px;scrollbar-width:none}
.admtabs::-webkit-scrollbar{display:none}
.admtabs button{flex-shrink:0;padding:10px 15px;border-radius:12px;border:1px solid var(--line);
  background:var(--surface);color:var(--muted);font-family:'Cairo',sans-serif;font-weight:700;
  font-size:13px;cursor:pointer}
.admtabs button.on{background:linear-gradient(180deg,#FBC55E,#E29614);color:#3A2200;border-color:transparent}
.arow{background:var(--surface);border:1px solid var(--line);border-radius:15px;padding:13px 14px;
  margin-bottom:9px;display:flex;align-items:center;gap:11px}
.arow.off{opacity:.55}
.arow .ai{flex:1;min-width:0}
.arow .ai b{display:block;font-family:'Cairo',sans-serif;font-size:14.5px;margin-bottom:3px}
.arow .ai small{display:block;font-size:11.5px;color:var(--muted);line-height:1.6}
.arow .ax{display:flex;gap:6px;flex-shrink:0}
.arow .ax button{width:34px;height:34px;border-radius:10px;border:1px solid var(--line);
  background:var(--surface-2);color:var(--muted);cursor:pointer;font-size:14px;padding:0}
.arow .ax button:hover{border-color:var(--gold);color:var(--gold)}
.arow .tag2{font-size:10px;font-weight:700;padding:3px 8px;border-radius:7px;
  background:linear-gradient(180deg,#FBC55E,#E29614);color:#3A2200}
.admhead{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;gap:10px}
.admhead h4{margin:0;font-family:'Cairo',sans-serif;font-size:15px;color:var(--gold)}
.admhead button{padding:9px 15px;border-radius:11px;border:0;cursor:pointer;
  font-family:'Cairo',sans-serif;font-weight:700;font-size:13px;color:#3A2200;
  background:linear-gradient(180deg,#FBC55E,#E29614)}
.two2{display:grid;grid-template-columns:1fr 1fr;gap:9px}
.chk{display:flex;align-items:center;gap:9px;margin-bottom:12px;font-size:13.5px;font-weight:600}
.chk input{width:auto;margin:0}

/* ===== شريط الأقضية ===== */
.distbar{display:none;gap:7px;overflow-x:auto;padding:2px 14px 6px;scrollbar-width:none;flex-shrink:0}
.distbar::-webkit-scrollbar{display:none}
.distbar.show{display:flex}
.distbar button{flex-shrink:0;border:1px solid var(--line);background:var(--surface-2);color:var(--muted);
  padding:6px 13px;border-radius:18px;font-family:inherit;font-size:12px;font-weight:700;cursor:pointer}
.distbar button.on{background:var(--surface);color:var(--gold);border-color:var(--gold)}

/* ===== أرقام الطوارئ ===== */
.sosgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px;padding:2px 0 6px}
.soscard{position:relative;overflow:hidden;border-radius:18px;padding:16px 13px;cursor:pointer;
  border:1px solid rgba(255,255,255,.16);text-decoration:none;display:block;text-align:center;
  box-shadow:0 8px 20px rgba(0,0,0,.3)}
.soscard::before{content:"";position:absolute;inset:0 0 55% 0;
  background:linear-gradient(180deg,rgba(255,255,255,.18),transparent)}
.soscard.a{background:linear-gradient(150deg,#D93A3A,#8A1414);grid-column:1/-1}
.soscard.b{background:linear-gradient(150deg,#2E6FD6,#12356F)}
.soscard.c{background:linear-gradient(150deg,#E0742A,#8A3806)}
.soscard.d{background:linear-gradient(150deg,#1F9E6E,#0A5238)}
.soscard .si2{position:relative;font-size:26px;line-height:1;margin-bottom:7px}
.soscard .num{position:relative;font-family:'Cairo',sans-serif;font-size:34px;font-weight:900;
  color:#fff;line-height:1.05;letter-spacing:1px;direction:ltr}
.soscard.a .num{font-size:42px}
.soscard .nm{position:relative;font-size:12.5px;color:rgba(255,255,255,.9);font-weight:700;margin-top:4px}
.soscard .tp{position:relative;font-size:10.5px;color:rgba(255,255,255,.7);margin-top:6px}
.soshead{font-size:12.5px;color:var(--muted);font-weight:700;margin:16px 4px 10px}
.sosnote{background:var(--surface);border:1px dashed var(--line);border-radius:14px;padding:12px;
  font-size:12px;color:var(--muted);line-height:1.8;margin-top:12px}

.tile.c16{background:linear-gradient(150deg,#F2B23C,#8A5106)}
.tile.c16 .tt,.tile.c16 .ts{color:#fff}
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="i1" viewBox="0 0 64 64"><defs><linearGradient id="b1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#F7CE86"/><stop offset="100%" stop-color="#D9932F"/></linearGradient><linearGradient id="b2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#EFB65F"/><stop offset="100%" stop-color="#B96F1C"/></linearGradient>
<linearGradient id="b3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#8C4A22"/><stop offset="100%" stop-color="#4E2410"/></linearGradient><linearGradient id="b4" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFD24A"/><stop offset="100%" stop-color="#E8A317"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<path d="M10,30 C10,15 54,15 54,30 Z" fill="url(#b1)"/>
<path d="M10,30 C10,17 54,17 54,30" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1.4"/>
<ellipse cx="24" cy="23" rx="2.6" ry="1.5" fill="#FFF3DC"/><ellipse cx="36" cy="21" rx="2.6" ry="1.5" fill="#FFF3DC"/>
<ellipse cx="44" cy="26" rx="2.4" ry="1.4" fill="#FFF3DC"/>
<path d="M8,31 h48 v3 q-6,4 -12,1 q-6,4 -12,1 q-6,4 -12,1 q-6,3 -12,-2 Z" fill="#5FBF4A"/>
<path d="M22,33 l10,7 l10,-7 l8,4 l-8,5 l-10,-4 l-10,4 l-8,-5 Z" fill="url(#b4)" opacity=".95"/>
<rect x="9" y="38" width="46" height="9" rx="4.5" fill="url(#b3)"/>
<path d="M9,42 h46" stroke="#000" stroke-opacity=".18" stroke-width="1"/>
<path d="M10,47 h44 q0,7 -22,7 q-22,0 -22,-7 Z" fill="url(#b2)"/></symbol><symbol id="i2" viewBox="0 0 64 64"><defs><linearGradient id="h1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#B98BF0"/><stop offset="100%" stop-color="#6A32BE"/></linearGradient><linearGradient id="h2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#D7E1F2"/></linearGradient>
<linearGradient id="h3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#8E63D6"/><stop offset="100%" stop-color="#4A1F94"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<rect x="6" y="18" width="7" height="34" rx="3" fill="url(#h3)"/>
<rect x="51" y="34" width="7" height="18" rx="3" fill="url(#h3)"/>
<rect x="8" y="32" width="48" height="11" rx="4" fill="url(#h2)"/>
<path d="M26,32 h30 v7 q0,4 -4,4 h-26 Z" fill="url(#h1)"/>
<rect x="14" y="26" width="15" height="8" rx="4" fill="#FFFFFF"/>
<rect x="14" y="26" width="15" height="4" rx="2" fill="#EEF3FB"/>
<rect x="8" y="43" width="48" height="4" rx="2" fill="#5B3A9E" opacity=".55"/>
<rect x="11" y="47" width="5" height="6" rx="2" fill="#3C2270"/><rect x="48" y="47" width="5" height="6" rx="2" fill="#3C2270"/></symbol><symbol id="i3" viewBox="0 0 64 64"><defs><linearGradient id="p1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#8DF0B6"/><stop offset="100%" stop-color="#128F49"/></linearGradient><linearGradient id="p2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFFFFF"/><stop offset="100%" stop-color="#D3E6DA"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<g transform="rotate(-38 32 32)">
  <rect x="10" y="24" width="22" height="17" rx="8.5" fill="url(#p2)"/>
  <rect x="32" y="24" width="22" height="17" rx="8.5" fill="url(#p1)"/>
  <rect x="10" y="26" width="20" height="4" rx="2" fill="#fff" opacity=".8"/>
  <rect x="34" y="26" width="18" height="4" rx="2" fill="#fff" opacity=".35"/>
  <rect x="30" y="24" width="4" height="17" fill="#000" opacity=".10"/>
</g>
<circle cx="47" cy="47" r="10" fill="#12A85A"/><circle cx="47" cy="45.6" r="10" fill="#1FC86D"/>
<path d="M45.2,40.6h3.6v3.6h3.6v3.6h-3.6v3.6h-3.6v-3.6h-3.6v-3.6h3.6z" fill="#fff"/></symbol><symbol id="i4" viewBox="0 0 64 64"><defs><linearGradient id="m1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#EAF3FF"/><stop offset="100%" stop-color="#B9CFE9"/></linearGradient><linearGradient id="m2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#A9C2E0"/><stop offset="100%" stop-color="#6E8CB4"/></linearGradient>
<linearGradient id="m3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#5FA8F0"/><stop offset="100%" stop-color="#1D5FB0"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<path d="M14,20 h26 l10,6 v28 h-36 Z" fill="url(#m1)"/>
<path d="M40,20 l10,6 v28 l-10,-4 Z" fill="url(#m2)"/>
<rect x="12" y="50" width="40" height="4" rx="2" fill="#8FA9C9"/>
<path d="M29.6,10 h4.8 v4.4 h4.4 v4.8 h-4.4 v4.4 h-4.8 v-4.4 h-4.4 v-4.8 h4.4 z" fill="#E4322B"/>
<path d="M29.6,10 h4.8 v4.4 h4.4 v2 h-13.6 v-2 h4.4 z" fill="#FF6D63"/>
<g fill="url(#m3)">
  <rect x="18" y="27" width="7" height="7" rx="1.4"/><rect x="29" y="27" width="7" height="7" rx="1.4"/>
  <rect x="18" y="37" width="7" height="7" rx="1.4"/><rect x="29" y="37" width="7" height="7" rx="1.4"/>
</g>
<rect x="22" y="46" width="11" height="8" rx="1.5" fill="#4E7BB0"/></symbol><symbol id="i5" viewBox="0 0 64 64"><defs><linearGradient id="e1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#2E5AA8"/><stop offset="100%" stop-color="#122E5E"/></linearGradient><linearGradient id="e2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#1D3E7E"/><stop offset="100%" stop-color="#0A1B3E"/></linearGradient>
<linearGradient id="e3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFD86B"/><stop offset="100%" stop-color="#D79A12"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<path d="M20,36 h24 v10 q-12,7 -24,0 Z" fill="url(#e2)"/>
<path d="M32,14 L58,26 L32,38 L6,26 Z" fill="url(#e1)"/>
<path d="M32,14 L58,26 L32,32 Z" fill="#fff" opacity=".14"/>
<path d="M6,26 L32,38 L32,32 Z" fill="#000" opacity=".16"/>
<path d="M53,29 v11" stroke="url(#e3)" stroke-width="2.2" stroke-linecap="round"/>
<circle cx="53" cy="43" r="4" fill="url(#e3)"/></symbol><symbol id="i6" viewBox="0 0 64 64"><defs><linearGradient id="w1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#F8AE4E"/><stop offset="100%" stop-color="#C96A0B"/></linearGradient><linearGradient id="w2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFC978"/><stop offset="100%" stop-color="#E08A22"/></linearGradient>
<linearGradient id="w3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#7A3D06"/><stop offset="100%" stop-color="#4A2203"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<path d="M24,20 q0-5 5-5 h6 q5,0 5,5 v5 h-4 v-4 q0-2 -2-2 h-4 q-2,0 -2,2 v4 h-4 Z" fill="url(#w3)"/>
<rect x="7" y="24" width="50" height="28" rx="6" fill="url(#w1)"/>
<rect x="7" y="24" width="50" height="9" rx="6" fill="url(#w2)"/>
<rect x="7" y="34" width="50" height="4" fill="#000" opacity=".14"/>
<rect x="26" y="32" width="12" height="8" rx="2" fill="#FFE0A8"/>
<rect x="29" y="35" width="6" height="2.5" rx="1.2" fill="#B06C10"/></symbol><symbol id="i7" viewBox="0 0 64 64"><defs><linearGradient id="r1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#3BD6D2"/><stop offset="100%" stop-color="#0E8B8C"/></linearGradient><linearGradient id="r2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#F2FBFB"/><stop offset="100%" stop-color="#C8E7E7"/></linearGradient>
<linearGradient id="r3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#12A3A0"/><stop offset="100%" stop-color="#06696B"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<path d="M32,12 L58,32 h-8 L32,19 L14,32 h-8 Z" fill="url(#r1)"/>
<path d="M14,30 h28 v24 h-28 Z" fill="url(#r2)"/>
<path d="M42,30 l8,-4 v24 l-8,4 Z" fill="url(#r3)"/>
<rect x="19" y="36" width="9" height="8" rx="1.5" fill="#0E8B8C" opacity=".85"/>
<rect x="31" y="42" width="8" height="12" rx="1.5" fill="#0B6B6D"/>
<circle cx="33" cy="48" r="1" fill="#FFD86B"/></symbol><symbol id="i8" viewBox="0 0 64 64"><defs><linearGradient id="s1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFC172"/><stop offset="100%" stop-color="#DE7C16"/></linearGradient><linearGradient id="s2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFD79A"/><stop offset="100%" stop-color="#E9962F"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<path d="M6,16 h6 l3,6" stroke="#8A4A06" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M14,22 h42 l-6,20 h-30 Z" fill="url(#s1)"/>
<path d="M14,22 h42 l-1.6,5.4 h-38.6 Z" fill="url(#s2)"/>
<g stroke="#8A4A06" stroke-opacity=".35" stroke-width="1.4">
  <path d="M24,27 l2,12"/><path d="M34,27 l0,12"/><path d="M44,27 l-2,12"/>
</g>
<path d="M20,42 h30" stroke="#8A4A06" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="24" cy="50" r="4.6" fill="#5A3006"/><circle cx="24" cy="49" r="2" fill="#C98B3A"/>
<circle cx="46" cy="50" r="4.6" fill="#5A3006"/><circle cx="46" cy="49" r="2" fill="#C98B3A"/></symbol><symbol id="i9" viewBox="0 0 64 64"><defs><linearGradient id="t1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#F2F6FA"/><stop offset="100%" stop-color="#93A4B8"/></linearGradient><linearGradient id="t2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#C9D6E4"/><stop offset="100%" stop-color="#6B7C90"/></linearGradient>
<linearGradient id="t3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFB74A"/><stop offset="100%" stop-color="#C4700D"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<g transform="rotate(38 32 32)">
  <rect x="29" y="12" width="7" height="26" fill="url(#t2)"/>
  <path d="M27,10 h4 v6 h3 v-6 h4 v9 q0,4 -5.5,4 q-5.5,0 -5.5,-4 Z" fill="url(#t1)"/>
  <rect x="27.5" y="36" width="10" height="18" rx="4" fill="url(#t3)"/>
</g>
<g transform="rotate(-38 32 32)">
  <rect x="28.5" y="30" width="7" height="24" rx="3" fill="url(#t3)"/>
  <rect x="30" y="14" width="4" height="17" fill="url(#t1)"/>
  <path d="M28,10 h8 l-1,5 h-6 Z" fill="#B9C7D6"/>
</g></symbol><symbol id="i10" viewBox="0 0 64 64"><defs><linearGradient id="v1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#3FBE74"/><stop offset="100%" stop-color="#0B5B2C"/></linearGradient><linearGradient id="v2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#6FE39C"/><stop offset="100%" stop-color="#1E8F52"/></linearGradient>
<linearGradient id="v3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#BFE9FF"/><stop offset="100%" stop-color="#78B6DE"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<path d="M30,26 L52,14" stroke="#9AA7B5" stroke-width="4" stroke-linecap="round"/>
<path d="M52,14 v8" stroke="#7C8A98" stroke-width="2"/>
<path d="M48,22 h8 v5 h-8 Z" fill="#5F6C7A"/>
<path d="M6,32 h20 l5,-9 h10 l4,9 h3 v12 h-42 Z" fill="url(#v1)"/>
<path d="M6,32 h20 l5,-9 h10 l4,9 h3 v3 h-42 Z" fill="url(#v2)"/>
<path d="M27,25 h8 l3,7 h-14 Z" fill="url(#v3)"/>
<rect x="4" y="30" width="10" height="14" rx="3" fill="#0B5B2C"/>
<circle cx="17" cy="46" r="6" fill="#20262E"/><circle cx="17" cy="46" r="2.4" fill="#98A6B4"/>
<circle cx="41" cy="46" r="6" fill="#20262E"/><circle cx="41" cy="46" r="2.4" fill="#98A6B4"/></symbol><symbol id="i11" viewBox="0 0 64 64"><defs><linearGradient id="a1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#6EDD5F"/><stop offset="100%" stop-color="#1E7A2A"/></linearGradient><linearGradient id="a2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#9CF08C"/><stop offset="100%" stop-color="#3FA544"/></linearGradient>
<linearGradient id="a3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#BFE9FF"/><stop offset="100%" stop-color="#79B7DF"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<rect x="22" y="14" width="16" height="14" rx="3" fill="url(#a3)"/>
<rect x="20" y="26" width="24" height="12" rx="3" fill="url(#a1)"/>
<rect x="20" y="26" width="24" height="4" rx="2" fill="url(#a2)"/>
<rect x="44" y="30" width="12" height="8" rx="2" fill="url(#a1)"/>
<rect x="17" y="16" width="4" height="12" rx="2" fill="#3B3F44"/>
<circle cx="42" cy="42" r="12" fill="#22272D"/><circle cx="42" cy="42" r="6" fill="#B7C2CE"/>
<circle cx="42" cy="42" r="2.4" fill="#5C6874"/>
<circle cx="17" cy="45" r="8" fill="#22272D"/><circle cx="17" cy="45" r="3.6" fill="#B7C2CE"/></symbol><symbol id="i12" viewBox="0 0 64 64"><defs><linearGradient id="q1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FF7A6E"/><stop offset="100%" stop-color="#B01008"/></linearGradient><linearGradient id="q2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFB3AA"/><stop offset="100%" stop-color="#E4322B"/></linearGradient>
<radialGradient id="q3" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#FF6B5E" stop-opacity=".75"/>
<stop offset="100%" stop-color="#FF6B5E" stop-opacity="0"/></radialGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<circle cx="32" cy="30" r="26" fill="url(#q3)"/>
<path d="M16,40 q0,-18 16,-18 q16,0 16,18 Z" fill="url(#q1)"/>
<path d="M20,38 q1,-13 12,-14 q-6,4 -6,14 Z" fill="#fff" opacity=".38"/>
<rect x="12" y="40" width="40" height="7" rx="3.5" fill="#2C333B"/>
<rect x="12" y="40" width="40" height="3" rx="1.5" fill="#4A545F"/>
<rect x="16" y="47" width="32" height="4" rx="2" fill="#1C2229"/>
<g stroke="#FFD86B" stroke-width="2.6" stroke-linecap="round">
  <path d="M8,18 l-4,-4"/><path d="M56,18 l4,-4"/><path d="M32,10 v-5"/>
</g></symbol><symbol id="i13" viewBox="0 0 64 64"><defs><linearGradient id="f1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#F2A03A"/><stop offset="100%" stop-color="#9A4A05"/></linearGradient><linearGradient id="f2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFC46B"/><stop offset="100%" stop-color="#D0770F"/></linearGradient>
<linearGradient id="f3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#BFE9FF"/><stop offset="100%" stop-color="#6FA8D6"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<path d="M40,26 h6 q4,0 4,4 v14 q0,4 4,4 q3,0 3,-4 v-14" stroke="#9AA7B5" stroke-width="3.4" fill="none" stroke-linecap="round"/>
<circle cx="57" cy="24" r="3.4" fill="#7C8A98"/>
<rect x="10" y="14" width="30" height="40" rx="5" fill="url(#f1)"/>
<rect x="10" y="14" width="30" height="12" rx="5" fill="url(#f2)"/>
<rect x="15" y="20" width="20" height="13" rx="2.5" fill="url(#f3)"/>
<rect x="17" y="24" width="12" height="2.4" rx="1.2" fill="#3C6A93" opacity=".8"/>
<rect x="17" y="28" width="8" height="2.4" rx="1.2" fill="#3C6A93" opacity=".55"/>
<rect x="15" y="38" width="20" height="6" rx="3" fill="#7A3B04"/>
<rect x="8" y="52" width="34" height="5" rx="2.5" fill="#5E2D03"/></symbol><symbol id="i14" viewBox="0 0 64 64"><defs><linearGradient id="d1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#B98BF0"/><stop offset="100%" stop-color="#4E1F9E"/></linearGradient><linearGradient id="d2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#E7DBFB"/><stop offset="100%" stop-color="#9A78D6"/></linearGradient>
<linearGradient id="d3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#F2F6FA"/><stop offset="100%" stop-color="#8E9CAF"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<rect x="20" y="29" width="24" height="7" rx="3" fill="url(#d3)"/>
<rect x="12" y="22" width="10" height="21" rx="4" fill="url(#d1)"/>
<rect x="42" y="22" width="10" height="21" rx="4" fill="url(#d1)"/>
<rect x="6" y="26" width="8" height="13" rx="3.5" fill="url(#d2)"/>
<rect x="50" y="26" width="8" height="13" rx="3.5" fill="url(#d2)"/>
<rect x="14" y="24" width="3" height="17" rx="1.5" fill="#fff" opacity=".35"/>
<rect x="44" y="24" width="3" height="17" rx="1.5" fill="#fff" opacity=".35"/></symbol><symbol id="i16" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="s1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFE38A"/><stop offset="100%" stop-color="#F0A81E"/></linearGradient>
    <linearGradient id="s2" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#5FA8FF"/><stop offset="100%" stop-color="#12406E"/></linearGradient>
    <linearGradient id="s3" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8FC6FF"/><stop offset="100%" stop-color="#2B6FB8"/></linearGradient>
  </defs>
  <circle cx="44" cy="17" r="8" fill="url(#s1)"/>
  <g stroke="url(#s1)" stroke-width="2.4" stroke-linecap="round">
    <path d="M44 3v4M44 27v4M30 17h4M54 17h4M34.5 7.5l2.8 2.8M50.7 23.7l2.8 2.8M53.5 7.5l-2.8 2.8M37.3 23.7l-2.8 2.8"/>
  </g>
  <path d="M13 46h34l-5-20H18z" fill="url(#s2)"/>
  <path d="M13 46h34l-5-20H18z" fill="none" stroke="#0A2E52" stroke-width="1.4" stroke-linejoin="round"/>
  <g stroke="#9FD0FF" stroke-width="1.2" opacity=".75">
    <path d="M19.6 26 15.4 46M25.8 26 23.2 46M32 26v20M38.2 26l2.6 20"/>
    <path d="M16.7 32.5h27.9M15.5 39.5h30.3"/>
  </g>
  <rect x="27.5" y="46" width="5" height="10" rx="1.6" fill="#3B4A5F"/>
  <rect x="20" y="55" width="20" height="4" rx="2" fill="#2A3547"/>
</symbol>
<symbol id="i17" viewBox="0 0 64 64"><defs><linearGradient id="car1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#F4F8FF"/><stop offset="100%" stop-color="#9FB6D4"/></linearGradient><linearGradient id="car2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#7FB0FF"/><stop offset="100%" stop-color="#1C4FA8"/></linearGradient></defs><ellipse cx="32" cy="53" rx="21" ry="3.2" fill="#000" opacity=".26"/><path d="M12,42 q-3,0 -3,-3 v-5 q0,-3 3,-4 l4,-1 6,-8 q1.5,-2 4,-2 h12 q2.5,0 4,2 l6,8 4,1 q3,1 3,4 v5 q0,3 -3,3 z" fill="url(#car2)"/><path d="M23,22 h8 v9 h-14 z" fill="url(#car1)"/><path d="M33,22 h8 l6,9 h-14 z" fill="url(#car1)"/><rect x="10" y="35" width="7" height="3" rx="1.5" fill="#FFD86B"/><rect x="47" y="35" width="7" height="3" rx="1.5" fill="#FF8A7A"/><circle cx="20" cy="43" r="6.5" fill="#20262E"/><circle cx="20" cy="43" r="2.8" fill="#B7C2CE"/><circle cx="44" cy="43" r="6.5" fill="#20262E"/><circle cx="44" cy="43" r="2.8" fill="#B7C2CE"/></symbol><symbol id="i15" viewBox="0 0 64 64"><defs><linearGradient id="n1" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#5CE6E0"/><stop offset="100%" stop-color="#0B8A90"/></linearGradient><linearGradient id="n2" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#9DF3EE"/><stop offset="100%" stop-color="#1FB3B0"/></linearGradient>
<linearGradient id="n3" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFD86B"/><stop offset="100%" stop-color="#D79A12"/></linearGradient></defs><ellipse cx="32" cy="57" rx="19" ry="3.4" fill="#000" opacity=".26"/>
<path d="M50,14 L22,26 v12 L50,50 Z" fill="url(#n1)"/>
<path d="M50,14 L22,26 l28,6 Z" fill="#fff" opacity=".22"/>
<path d="M10,26 h12 v12 h-12 q-4,0 -4,-4 v-4 q0,-4 4,-4 Z" fill="url(#n2)"/>
<rect x="14" y="38" width="8" height="14" rx="3" fill="url(#n3)"/>
<g stroke="#FFD86B" stroke-width="2.6" fill="none" stroke-linecap="round">
  <path d="M54,24 q5,8 0,16"/><path d="M59,19 q9,13 0,26" opacity=".6"/>
</g></symbol></svg>
<div class="page-bg" id="pageBg"></div>
<aside class="site-side right">
  <h1>من زاخو <em>للفاو</em></h1>
  <p>كل محلات وخدمات العراق بمكان واحد — مطاعم، فنادق، صيدليات، مستشفيات، صيانة، عقارات ووظائف.</p>
  <div class="stat">
    <div><b>15</b><span>قسم</span></div>
    <div><b>19</b><span>محافظة</span></div>
    <div><b>24/7</b><span>متاح</span></div>
  </div>
</aside>
<div class="app">

  <!-- ========== الهيدر ========== -->
  <header class="hero">
    <svg class="stars" viewBox="0 0 400 200" preserveAspectRatio="none" aria-hidden="true">
      <g fill="#fff">
        <circle cx="30" cy="24" r="1.2" opacity=".7"/><circle cx="88" cy="12" r="1" opacity=".5"/>
        <circle cx="150" cy="30" r="1.3" opacity=".6"/><circle cx="210" cy="16" r="1" opacity=".45"/>
        <circle cx="280" cy="34" r="1.2" opacity=".65"/><circle cx="340" cy="20" r="1" opacity=".5"/>
        <circle cx="368" cy="60" r="1.2" opacity=".55"/><circle cx="60" cy="66" r="1" opacity=".4"/>
      </g>
    </svg>

    <div class="topbar">
      <button class="icon-btn" id="menuBtn" aria-label="فتح القائمة">☰</button>
      <div class="right-tools">
        <button class="icon-btn" id="themeBtn" aria-label="تبديل الوضع الليلي والنهاري"><span id="themeIcon">☀️</span></button>
        <button class="icon-btn" data-go="notif" aria-label="الإشعارات">🔔<span class="dot-badge" id="nBadge" hidden></span></button>
      </div>
    </div>

    <div class="brand-row">
      <!-- نصب الشهيد + العلم العراقي -->

      <div class="brand">
        <div class="brand-title">
          <span class="from">من زاخو</span>
          <span class="to">للفاو</span>
        </div>
        <div class="slogan">كل العراق <b>بخدمتك</b></div>
      </div>

      <!-- خريطة العراق مع الخط الذهبي بين زاخو والفاو -->
      <svg viewBox="-2 -2 104.8 109.7" aria-label="خريطة العراق من زاخو إلى الفاو">
        <defs>
          <linearGradient id="mapg" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="rgba(242,169,59,.34)"/><stop offset="100%" stop-color="rgba(242,169,59,.08)"/>
          </linearGradient>
          <linearGradient id="route" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0%" stop-color="#FFE7A8"/><stop offset="100%" stop-color="#E09415"/>
          </linearGradient>
        </defs>
        <path d="M37.08,5.19 L38.96,3.78 L41.23,2.71 L44.38,2.12 L47.83,3.07 L51.58,3.78 L54.24,2.83 L57.2,2.24 L59.37,4.13 L61.05,4.84 L63.71,9.79 L67.07,13.33 L68.35,18.53 L72.0,20.41 L74.36,28.32 L72.49,32.21 L70.22,35.75 L72.0,40.71 L76.43,44.84 L84.32,47.2 L87.28,52.16 L89.55,55.22 L91.23,59.94 L88.96,64.9 L91.52,68.09 L89.55,72.57 L92.91,77.41 L95.86,84.13 L98.82,88.38 L98.13,89.8 L93.69,89.33 L89.75,88.03 L87.28,89.33 L81.86,94.75 L78.41,99.71 L69.04,98.53 L60.16,97.59 L49.31,90.27 L39.45,84.13 L29.59,76.11 L19.73,68.09 L12.82,65.25 L5.42,63.6 L3.85,56.99 L1.87,49.21 L9.86,45.19 L17.95,38.59 L23.18,36.93 L25.84,27.49 L26.43,17.58 L27.62,12.15 L31.76,11.21 L34.52,7.67 L37.08,5.19 Z" fill="url(#mapg)" stroke="#F2A93B" stroke-width="1.3" stroke-linejoin="round"/>
        <path d="M40.24,4.84 Q43.4,9.12 44.68,14.28 Q51.92,18.17 57.1,24.54 Q59.5,37.31 56.81,50.03 Q58.12,57.87 56.32,65.61 Q67.04,69.23 75.55,76.7 Q83.73,78.38 90.64,83.07 Q94.63,85.58 97.34,89.44" fill="none" stroke="url(#route)" stroke-width="1.9"
              stroke-linecap="round" stroke-dasharray="4 3"/>
        <circle cx="44.68" cy="14.28" r="1.5" fill="#FFE0A0" opacity=".9"/><circle cx="57.1" cy="24.54" r="1.5" fill="#FFE0A0" opacity=".9"/><circle cx="56.81" cy="50.03" r="1.5" fill="#FFE0A0" opacity=".9"/><circle cx="56.32" cy="65.61" r="1.5" fill="#FFE0A0" opacity=".9"/><circle cx="75.55" cy="76.7" r="1.5" fill="#FFE0A0" opacity=".9"/><circle cx="90.64" cy="83.07" r="1.5" fill="#FFE0A0" opacity=".9"/>
        <circle cx="40.24" cy="4.84" r="3.4" fill="#F2A93B"/><circle cx="40.24" cy="4.84" r="1.3" fill="#2A1600"/>
        <circle cx="97.34" cy="89.44" r="3.4" fill="#F2A93B"/><circle cx="97.34" cy="89.44" r="1.3" fill="#2A1600"/>
        <text x="45.24" y="6.84" font-size="7" fill="#FFE0A0" font-family="Cairo,sans-serif" font-weight="700">زاخو</text>
        <text x="101.34" y="96.44" font-size="7" fill="#FFE0A0" font-family="Cairo,sans-serif" font-weight="700" text-anchor="end">الفاو</text>
      </svg>
    </div>

    <!-- ========== شريط العروض المتحرك (فوق البحث) ========== -->
    <div class="ticker in-hero" id="offersTicker" data-go="ads">
      <span class="tk-tag">📢 عروض</span>
      <div class="tk-view">
        <div class="tk-track" id="tkTrack">
          <span class="tk-item">أهلاً بيك بتطبيق <b>من زاخو للفاو</b> — كل العراق بخدمتك 🇮🇶</span>
        </div>
      </div>
    </div>

    <div class="search-wrap">
      <span class="mag">🔍</span>
      <input id="search" type="search" placeholder="شنو تحتاج اليوم؟" aria-label="ابحث عن قسم أو خدمة">
      <button class="filter-btn" data-toast="خيارات التصفية راح تنضاف بالخطوة الجاية" aria-label="تصفية النتائج">⚙️</button>
    </div>
  </header>

  <!-- ========== الخدمات السريعة ========== -->
  <nav class="quick" aria-label="خدمات سريعة">
    <button class="q" id="govBtn">
      <div class="qi">📍</div><div class="qt">محافظتي</div><div class="qs" id="govLabel">كل العراق</div>
    </button>
    <button class="q" id="favBtn" data-go="fav">
      <div class="qi">❤️</div><div class="qt">المفضلة</div><div class="qs">محلاتك المحفوظة</div>
    </button>
    <button class="q" id="nearBtn">
      <div class="qi">🧭</div><div class="qt">موقعي</div><div class="qs">حدد موقعك</div>
    </button>
    <button class="q" id="sosBtn" data-cat="الطوارئ">
      <div class="qi">🚨</div><div class="qt">الطوارئ</div><div class="qs">إسعاف • إطفاء • شرطة</div>
    </button>
  </nav>


  <div class="svcrow">
    <button class="svc del" id="delCard">
      <span class="si">🚚</span>
      <b>خدمة التوصيل</b>
      <span>طرود وبضائع من أي محافظة لأي مكان بالعراق</span>
    </button>
  </div>

  <!-- ========== شبكة الأقسام ========== -->
  <main class="grid" id="grid" aria-label="أقسام التطبيق">
    <button class="tile c1" data-name="المطاعم"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i1"/></svg></span><span class="tt">المطاعم</span><span class="ts">مطاعم • كافيتريات<br>حلويات • وجبات سريعة</span></button>
    <button class="tile c2" data-name="الفنادق"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i2"/></svg></span><span class="tt">الفنادق</span><span class="ts">فنادق • شقق فندقية<br>منتجعات • أوتيلات</span></button>
    <button class="tile c8" data-name="السوق"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i8"/></svg></span><span class="tt">السوق</span><span class="ts">بيع • شراء<br>جديد • مستعمل</span></button>

    <button class="tile c4" data-name="المستشفيات والعيادات"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i4"/></svg></span><span class="tt long">المستشفيات والعيادات</span><span class="ts">مستشفيات • عيادات<br>مختبرات • أشعة</span></button>
    <button class="tile c3" data-name="الصيدليات"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i3"/></svg></span><span class="tt">الصيدليات</span><span class="ts">صيدليات • مذخر<br>توصيل أدوية</span></button>
    <button class="tile c9" data-name="الخدمات"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i9"/></svg></span><span class="tt">الخدمات</span><span class="ts">كهربائي • سباك<br>نجار • حداد</span></button>

    <button class="tile c10" data-name="سيارتي تعطلت"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i10"/></svg></span><span class="tt">سيارتي تعطلت</span><span class="ts">سحب سيارات • بنجرجي<br>ميكانيكي • كهربائي</span></button>
    <button class="tile c13" data-name="الوقود"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i13"/></svg></span><span class="tt">الوقود</span><span class="ts">محطات وقود • غاز<br>شحن كهربائي • زيوت</span></button>
    <button class="tile c7" data-name="الإيجارات والعقارات"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i7"/></svg></span><span class="tt long">الإيجارات والعقارات</span><span class="ts">عقارات • شاليهات<br>مصايف • شقق</span></button>

    <button class="tile c6" data-name="الوظائف"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i6"/></svg></span><span class="tt">الوظائف</span><span class="ts">وظائف • شركات<br>عمل • فرص عمل</span></button>
    <button class="tile c14" data-name="الصالات الرياضية"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i14"/></svg></span><span class="tt long">الصالات الرياضية</span><span class="ts">نوادي • كمال أجسام<br>لياقة • تدريب</span></button>
    <button class="tile c5" data-name="التعليم"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i5"/></svg></span><span class="tt">التعليم</span><span class="ts">مدارس • جامعات<br>معاهد • دورات</span></button>

    <button class="tile c11" data-name="الزراعة"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i11"/></svg></span><span class="tt">الزراعة</span><span class="ts">مواشي • معدات زراعية<br>بذور • أعلاف</span></button>
    <button class="tile c17" data-name="السيارات"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i17"/></svg></span><span class="tt">السيارات</span><span class="ts">بيع وشراء السيارات<br>سيارات • دراجات نارية</span></button>
    <button class="tile c16" data-name="الطاقة الشمسية"><span class="ic"><svg viewBox="0 0 64 64"><use href="#i16"/></svg></span><span class="tt">الطاقة الشمسية</span><span class="ts">ألواح • بطاريات • إنفرترات<br>تركيب • صيانة</span></button>
  </main>


  <!-- ========== زر أعلن معنا ========== -->
  <section class="ads" data-go="join">
    <button class="ad-cta" data-go="join">أضف إعلانك الآن</button>
    <div class="ad-txt">
      <b>أعلن ووصل لآلاف العملاء</b>
      <span>بكل محافظات العراق — الإدراج مجاني</span>
    </div>
    <div class="ad-ic">📣</div>
  </section>
</div>

<!-- ========== شريط التنقل السفلي ========== -->
<nav class="tabbar" aria-label="التنقل الرئيسي">
  <button class="tab" data-tab="المزيد"><span class="ti">▦</span><span class="tl">المزيد</span></button>
  <button class="tab" data-tab="التوصيل" data-go="del"><span class="ti">🚚</span><span class="tl">التوصيل</span></button>
  <button class="tab home active" data-tab="الرئيسية"><span class="ti">🏠</span><span class="tl">الرئيسية</span></button>
  <button class="tab" data-tab="الإشعارات" data-go="notif"><span class="ti">🔔</span><span class="dot-badge" id="nBadge2" hidden></span><span class="tl">الإشعارات</span></button>
  <button class="tab" data-tab="الأقسام"><span class="ti">▤</span><span class="tl">الأقسام</span></button>
</nav>

<!-- ========== القائمة الجانبية ========== -->
<div class="scrim" id="scrim"></div>
<aside class="drawer" id="drawer" aria-label="قائمة جانبية">
  <h3>من زاخو للفاو</h3>
  <p>كل العراق بخدمتك</p>
  <a href="#" data-go="fav">❤️ المفضلة</a>
  <a href="#" data-go="gov">📍 محافظتي</a>
  <a href="#" data-go="join">🏪 أضف محلك</a>
  <a href="#" data-go="del">🚚 خدمة التوصيل</a>
  <a href="#" data-go="ads">📢 أسعار الإعلانات</a>
  <a href="#" data-go="more">☰ المزيد</a>
  <a href="tel:07774180576">📞 اتصل بينا</a>
</aside>


<section class="screen" id="catScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" id="catBack" aria-label="رجوع">→</button>
    <h2 id="catTitle">القسم</h2>
    <span class="count" id="catCount"></span>
  </div>
  <div class="govbar" id="govBar"><button class="on" data-gov="">كل العراق</button><button data-gov="بغداد">بغداد</button><button data-gov="البصرة">البصرة</button><button data-gov="نينوى">نينوى</button><button data-gov="أربيل">أربيل</button><button data-gov="السليمانية">السليمانية</button><button data-gov="دهوك">دهوك</button><button data-gov="حلبجة">حلبجة</button><button data-gov="كركوك">كركوك</button><button data-gov="ديالى">ديالى</button><button data-gov="الأنبار">الأنبار</button><button data-gov="صلاح الدين">صلاح الدين</button><button data-gov="بابل">بابل</button><button data-gov="كربلاء">كربلاء</button><button data-gov="النجف">النجف</button><button data-gov="واسط">واسط</button><button data-gov="الديوانية">الديوانية</button><button data-gov="ميسان">ميسان</button><button data-gov="ذي قار">ذي قار</button><button data-gov="المثنى">المثنى</button></div>
  <div class="screen-search"><input id="catSearch" type="search" placeholder="دوّر باسم المحل أو العنوان"></div>
  <div class="screen-body" id="catBody"></div>
</section>


<!-- ===== المزيد ===== -->
<section class="screen" id="moreScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>المزيد</h2>
  </div>
  <div class="screen-body">
    <div class="menu">

      <button class="mrow" id="shareRow2" data-share="app">
        <span class="mi">🔗</span>
        <span class="mt">شارك التطبيق<small>خلّي غيرك يستفاد ويدخل التطبيق</small></span>
        <span class="arrow">‹</span>
      </button>
      <button class="mrow" data-go="loc">
        <span class="mi">🧭</span>
        <span class="mt">موقعي<small>حدد موقعك على الخريطة</small></span>
        <span class="arrow">‹</span>
      </button>
      <button class="mrow" id="adminRow" data-go="rate" style="display:none">
        <span class="mi">💰</span>
        <span class="mt">إدارة الأسعار<small>لوحة المدير</small></span>
        <span class="arrow">‹</span>
      </button>
      <span id="shareRow" hidden></span>

      <h3>تواصل معنا</h3>
      <a class="mrow" href="tel:07774180576">
        <span class="mi">📞</span>
        <span class="mt">اتصل بينا<small>0777 418 0576</small></span>
        <span class="arrow">‹</span>
      </a>
      <a class="mrow" href="https://wa.me/9647774180576" target="_blank" rel="noopener">
        <span class="mi">💬</span>
        <span class="mt">واتساب<small>رد سريع</small></span>
        <span class="arrow">‹</span>
      </a>

      <h3>عن التطبيق</h3>
      <div class="about">
        <b>من زاخو للفاو</b> — دليل عراقي شامل يجمع محلات وخدمات كل المحافظات بمكان واحد.
        هدفنا نوصّل صاحب المحل بزبونه بأسهل طريقة.<br><br>
        النسخة 1.0 • كل الحقوق محفوظة
      </div>
    </div>
  </div>
</section>

<!-- ===== اختيار المحافظة ===== -->
<section class="screen" id="govScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>محافظتي</h2>
  </div>
  <div class="screen-body" id="govBody">
    <div class="govgrid" id="govGrid"><button class="all on" data-gov="">كل العراق</button><button data-gov="بغداد">بغداد</button><button data-gov="البصرة">البصرة</button><button data-gov="نينوى">نينوى</button><button data-gov="أربيل">أربيل</button><button data-gov="السليمانية">السليمانية</button><button data-gov="دهوك">دهوك</button><button data-gov="حلبجة">حلبجة</button><button data-gov="كركوك">كركوك</button><button data-gov="ديالى">ديالى</button><button data-gov="الأنبار">الأنبار</button><button data-gov="صلاح الدين">صلاح الدين</button><button data-gov="بابل">بابل</button><button data-gov="كربلاء">كربلاء</button><button data-gov="النجف">النجف</button><button data-gov="واسط">واسط</button><button data-gov="الديوانية">الديوانية</button><button data-gov="ميسان">ميسان</button><button data-gov="ذي قار">ذي قار</button><button data-gov="المثنى">المثنى</button></div>
  </div>
</section>

<!-- ===== أسعار الإعلانات ===== -->
<section class="screen" id="adsScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>ضع إعلانك هنا</h2>
  </div>
  <div class="screen-body" id="adsBody"></div>
</section>

<!-- ===== الإشعارات ===== -->
<section class="screen" id="notifScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>الإشعارات</h2>
    <span class="count" id="notifCount"></span>
  </div>
  <div class="screen-body" id="notifBody"></div>
</section>

<!-- ===== أضف محلك ===== -->
<section class="screen" id="joinScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>أضف محلك للدليل</h2>
  </div>
  <div class="screen-body">
    <form class="jform" id="joinForm">
      <p class="lead">وصّل محلك لآلاف الزباين بكل محافظات العراق. الإدراج الأساسي مجاني.</p>
      <ul class="jperks">
        <li>صفحة لمحلك بيها الهاتف والواتساب والموقع</li>
        <li>الزبون يضغط زر واحد ويتصل بيك</li>
        <li>المحل المميز يطلع أول القسم بإطار ذهبي</li>
      </ul>
      <label for="jn">اسم المحل أو صاحب العمل</label>
      <input id="jn" name="name" required>
      <label for="jp">رقم الهاتف</label>
      <input id="jp" name="phone" inputmode="tel" placeholder="07XXXXXXXXX" required>
      <label for="jc">القسم</label>
      <select id="jc" name="category" required><option value="">اختر القسم</option><option>المطاعم</option><option>الفنادق</option><option>السوق</option><option>المستشفيات والعيادات</option><option>الصيدليات</option><option>الخدمات</option><option>سيارتي تعطلت</option><option>الوقود</option><option>الطاقة الشمسية</option><option>الإيجارات والعقارات</option><option>الوظائف</option><option>الصالات الرياضية</option><option>التعليم</option><option>الزراعة</option></select>
      <label for="jg">المحافظة</label>
      <select id="jg" name="city" required><option value="">اختر المحافظة</option><option>بغداد</option><option>البصرة</option><option>نينوى</option><option>أربيل</option><option>السليمانية</option><option>دهوك</option><option>حلبجة</option><option>كركوك</option><option>ديالى</option><option>الأنبار</option><option>صلاح الدين</option><option>بابل</option><option>كربلاء</option><option>النجف</option><option>واسط</option><option>الديوانية</option><option>ميسان</option><option>ذي قار</option><option>المثنى</option></select>
      <label for="jd">القضاء أو المدينة</label>
      <select id="jd" name="district"><option value="">اختر المحافظة أول</option></select>
      <label for="jt">وصف مختصر والعنوان</label>
      <textarea id="jt" name="note"></textarea>
      <div id="jImgSlot"></div>
      <button type="submit">أرسل الطلب</button>
    </form>
  </div>
</section>


<!-- ===== حسابي ===== -->
<section class="screen" id="acctScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>حسابي</h2>
  </div>
  <div class="screen-body"><div class="acct" id="acctBody"></div></div>
</section>

<!-- ===== المفضلة ===== -->
<section class="screen" id="favScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>المفضلة</h2>
    <span class="count" id="favCount"></span>
  </div>
  <div class="screen-body" id="favBody"></div>
</section>


<section class="screen" id="locScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>موقعي</h2>
  </div>
  <div class="screen-body">
    <div class="loc">
      <div class="locmap"><svg id="locMap" viewBox="-4 -4 108.8 109.7" font-family="Tajawal,Cairo,sans-serif"><path d="M37.08,5.19 L38.96,3.78 L41.23,2.71 L44.38,2.12 L47.83,3.07 L51.58,3.78 L54.24,2.83 L57.2,2.24 L59.37,4.13 L61.05,4.84 L63.71,9.79 L67.07,13.33 L68.35,18.53 L72.0,20.41 L74.36,28.32 L72.49,32.21 L70.22,35.75 L72.0,40.71 L76.43,44.84 L84.32,47.2 L87.28,52.16 L89.55,55.22 L91.23,59.94 L88.96,64.9 L91.52,68.09 L89.55,72.57 L92.91,77.41 L95.86,84.13 L98.82,88.38 L98.13,89.8 L93.69,89.33 L89.75,88.03 L87.28,89.33 L81.86,94.75 L78.41,99.71 L69.04,98.53 L60.16,97.59 L49.31,90.27 L39.45,84.13 L29.59,76.11 L19.73,68.09 L12.82,65.25 L5.42,63.6 L3.85,56.99 L1.87,49.21 L9.86,45.19 L17.95,38.59 L23.18,36.93 L25.84,27.49 L26.43,17.58 L27.62,12.15 L31.76,11.21 L34.52,7.67 L37.08,5.19 Z" fill="rgba(242,169,59,.10)" stroke="#F2A93B" stroke-width="1" stroke-linejoin="round"/><circle cx="56.81" cy="50.03" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="90.54" cy="83.07" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="44.68" cy="14.28" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="53.36" cy="16.05" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="67.46" cy="23.48" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="43.3" cy="8.02" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="72.88" cy="27.97" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="57.1" cy="24.54" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="59.57" cy="44.84" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="46.45" cy="48.73" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="50.1" cy="34.69" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="57.5" cy="59.83" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="53.45" cy="58.29" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="56.32" cy="65.61" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="71.21" cy="59.47" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="62.43" cy="65.61" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="84.32" cy="67.38" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="75.55" cy="76.7" r="1.3" fill="#F2A93B" opacity=".55"/><circle cx="65.88" cy="73.51" r="1.3" fill="#F2A93B" opacity=".55"/><text x="56.81" y="47.43" font-size="3.4" fill="#8FA1BF" text-anchor="middle">بغداد</text><text x="90.54" y="80.47" font-size="3.4" fill="#8FA1BF" text-anchor="middle">البصرة</text><text x="53.36" y="13.450000000000001" font-size="3.4" fill="#8FA1BF" text-anchor="middle">أربيل</text><g id="mePin" style="display:none"><circle id="meHalo" class="pin-me" r="7" fill="#3FD07A" opacity=".28"/><circle id="meDot" r="3" fill="#22C55E" stroke="#fff" stroke-width="1.2"/></g></svg></div>
      <div class="locinfo" id="locInfo">
        <div class="big">ما حددنا موقعك بعد</div>
        <div class="sub">اضغط الزر تحت حتى نحدد وين انت ونوريك محلات منطقتك.</div>
      </div>
      <button class="locbtn" id="locGo">📍 حدد موقعي الآن</button>
      <button class="locbtn" id="locEnable" style="background:linear-gradient(180deg,#3FD495,#1F9E6E);color:#04231A">⚙️ فعّل تحديد الموقع من الجهاز</button>
      <button class="locbtn ghost" id="locManual">اختر محافظتي يدوياً</button>
    </div>
  </div>
</section>


<section class="screen" id="delScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>خدمة التوصيل</h2>
  </div>
  <div class="tabs">
    <button class="on" data-pane="req">أطلب توصيل</button>
    <button data-pane="off">مكاتب التوصيل</button>
  </div>
  <div class="screen-body">
    <div class="dpane" id="paneReq">
      <div class="trip">
        <h4>📤 من وين</h4>
        <div class="two">
          <div><label for="fCity">المحافظة</label><select id="fCity"></select></div>
          <div><label for="fDist">القضاء</label><select id="fDist"></select></div>
        </div>
      </div>
      <div class="trip">
        <h4>📥 إلى وين</h4>
        <div class="two">
          <div><label for="tCity">المحافظة</label><select id="tCity"></select></div>
          <div><label for="tDist">القضاء</label><select id="tDist"></select></div>
        </div>
      </div>
      <div class="trip" id="dKmWrap" style="display:none">
        <h4>📏 المسافة التقريبية داخل المحافظة</h4>
        <select id="dKm"><option value="1">١ كم</option><option value="2">٢ كم</option><option value="3">٣ كم</option><option value="5">٥ كم</option><option value="7">٧ كم</option><option value="10">١٠ كم</option><option value="15">١٥ كم</option><option value="20">٢٠ كم</option><option value="30">٣٠ كم</option></select>
      </div>
      <div class="dist" id="distBox"><b>—</b>اختر نقطة الانطلاق والوصول</div>
      <div class="trip">
        <h4>📦 تفاصيل الشحنة</h4>
        <label for="dKind">نوع الشحنة</label>
        <select id="dKind">
          <option>طرد صغير</option><option>وثائق وأوراق</option><option>أكل ووجبات</option>
          <option>أدوية</option><option>ملابس</option><option>إلكترونيات</option>
          <option>أثاث ومعدات</option><option>مواد غذائية بالجملة</option><option>غير ذلك</option>
        </select>
        <label for="dWeight">الوزن التقريبي</label>
        <select id="dWeight">
          <option>أقل من ٥ كغم</option><option>٥ — ٢٠ كغم</option>
          <option>٢٠ — ١٠٠ كغم</option><option>أكثر من ١٠٠ كغم</option>
        </select>
        <label for="dPhone">رقم هاتفك</label>
        <input id="dPhone" inputmode="tel" placeholder="07XXXXXXXXX">
        <label for="dNote">ملاحظات (العنوان بالتفصيل، وقت الاستلام...)</label>
        <textarea id="dNote"></textarea>
      </div>
      <button class="dsend" id="dSend">أرسل طلب التوصيل</button>
    </div>

    <div class="dpane" id="paneOff" hidden>
      <label for="oCity">اعرض مكاتب محافظة</label>
      <select id="oCity"></select>
      <div id="courList"></div>
    </div>
  </div>
</section>


<section class="screen" id="rateScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>إدارة الأسعار</h2>
  </div>
  <div class="screen-body"><div class="rates" id="rateBody"></div></div>
</section>


<section class="screen" id="admScreen" aria-hidden="true">
  <div class="screen-head">
    <button class="back" data-close aria-label="رجوع">→</button><h2>لوحة المدير</h2>
    <span class="count" id="admCount"></span>
  </div>
  <div class="screen-body"><div class="adm" id="admBody"></div></div>
</section>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
(function(){
  "use strict";
  var root = document.documentElement;

  /* --- تبديل الوضع الليلي / النهاري --- */
  var themeBtn = document.getElementById('themeBtn');
  var themeIcon = document.getElementById('themeIcon');
  var metaColor = document.querySelector('meta[name="theme-color"]');
  themeBtn.addEventListener('click', function(){
    var light = root.getAttribute('data-theme') === 'light';
    root.setAttribute('data-theme', light ? 'dark' : 'light');
    themeIcon.textContent = light ? '☀️' : '🌙';
    metaColor.setAttribute('content', light ? '#0B1220' : '#EDF2F9');
    showToast(light ? 'تم التحويل للوضع الليلي' : 'تم التحويل للوضع النهاري');
  });

  /* --- التنبيه المنبثق --- */
  var toast = document.getElementById('toast'), toastTimer;
  function showToast(msg){
    toast.textContent = msg;
    toast.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function(){ toast.classList.remove('show'); }, 1900);
  }
  document.addEventListener('click', function(e){
    var el = e.target.closest('[data-toast]');
    if(!el) return;
    e.preventDefault();
    showToast(el.getAttribute('data-toast'));
  });

  /* --- فتح الأقسام --- */
  document.getElementById('grid').addEventListener('click', function(e){
    var tile = e.target.closest('.tile');
    if(tile) location.hash = '#/' + encodeURIComponent(tile.dataset.name);
  });
  window.showToast = showToast;

  /* --- شريط التنقل السفلي --- */
  var tabs = document.querySelectorAll('.tab');
  tabs.forEach(function(tab){
    tab.addEventListener('click', function(){
      tabs.forEach(function(t){ t.classList.remove('active'); });
      tab.classList.add('active');
      showToast(tab.dataset.tab);
      window.scrollTo({top:0, behavior:'smooth'});
    });
  });

  /* --- القائمة الجانبية --- */
  var drawer = document.getElementById('drawer'), scrim = document.getElementById('scrim');
  function setDrawer(open){
    drawer.classList.toggle('open', open);
    scrim.classList.toggle('open', open);
  }
  document.getElementById('menuBtn').addEventListener('click', function(){ setDrawer(true); });
  scrim.addEventListener('click', function(){ setDrawer(false); });
  document.addEventListener('keydown', function(e){ if(e.key === 'Escape') setDrawer(false); });

  /* --- البحث داخل الأقسام --- */
  var search = document.getElementById('search');
  var tiles = Array.prototype.slice.call(document.querySelectorAll('.tile'));
  function applyFilter(){
    var q = search.value.trim();
    tiles.forEach(function(t){
      var hit = !q || (t.textContent.indexOf(q) !== -1);
      t.style.display = hit ? '' : 'none';
    });
  }
  search.addEventListener('input', applyFilter);

  /* يرجّع كل الأقسام — ينناداها أي كود يفرّغ خانة البحث */
  window.zfResetTiles = function(){
    search.value = '';
    tiles.forEach(function(t){ t.style.display = ''; });
  };
  /* أمان إضافي: أي رجوع للرئيسية يرجّع الأقسام */
  window.addEventListener('hashchange', function(){
    if(!location.hash) window.zfResetTiles();
  });
})();
</script>

<script>
/* ============================================================
   ربط التطبيق بقاعدة البيانات
   بدّل القيمتين هذولة بعد ما تسوي مشروع Supabase:
   Project Settings ← API ← Project URL و anon public key
   ============================================================ */
window.CONFIG = {
  SUPABASE_URL: "https://sdiumxwgqtgqknvhzeyk.supabase.co",
  SUPABASE_KEY: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InNkaXVteHdncXRncWtudmh6ZXlrIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODYyMjA5OTIsImV4cCI6MjEwMTc5Njk5Mn0.DliB-ntZQ-BGNXT3-q4Bnk8slk8JHNa8EWuUAOlGdqA"
};

(function(){
  "use strict";
  var connected = !!(window.CONFIG.SUPABASE_URL && window.CONFIG.SUPABASE_KEY);

  /* بيانات تجريبية تشتغل حتى بلا انترنت */
  var DEMO = [
    {category:"المطاعم",name:"مطعم النخيل",subtitle:"مشاوي وكباب عراقي",phone:"07701234567",
     whatsapp:"9647701234567",address:"شارع الرشيد",city:"بغداد",featured:true},
    {category:"المطاعم",name:"كافيه زاخو",subtitle:"قهوة وحلويات",phone:"07501112233",
     address:"وسط زاخو",city:"دهوك"},
    {category:"الفنادق",name:"فندق الفاو الدولي",subtitle:"غرف وشقق فندقية",phone:"07709876543",
     address:"كورنيش الفاو",city:"البصرة",featured:true},
    {category:"الصيدليات",name:"صيدلية الشفاء",subtitle:"مناوبة ٢٤ ساعة",phone:"07803334455",
     address:"حي الجامعة",city:"بغداد"},
    {category:"الخدمات",name:"أبو علي للكهربائيات",subtitle:"كهربائي منازل",phone:"07712223344",
     address:"الكرادة",city:"بغداد"}
  ];

  var ICONS = {"المطاعم":"i1","الفنادق":"i2","الصيدليات":"i3","المستشفيات والعيادات":"i4",
    "التعليم":"i5","الوظائف":"i6","الإيجارات والعقارات":"i7","السوق":"i8","الخدمات":"i9",
    "سيارتي تعطلت":"i10","الزراعة":"i11","الطوارئ":"i12","الوقود":"i13",
    "الصالات الرياضية":"i14","الإعلانات":"i15"};

  var scr=document.getElementById('catScreen'), body=document.getElementById('catBody'),
      title=document.getElementById('catTitle'), count=document.getElementById('catCount'),
      box=document.getElementById('catSearch');
  var current=[], cache={};

  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  async function load(cat){
    if(cache[cat]) return cache[cat];
    if(!connected) return DEMO.filter(function(b){ return b.category===cat; });
    var url = window.CONFIG.SUPABASE_URL.replace(/\/$/,'') + '/rest/v1/businesses'
            + '?select=*&active=eq.true&category=eq.' + encodeURIComponent(cat)
            + '&order=featured.desc,name.asc';
    var res = await fetch(url, {headers:{
      apikey: window.CONFIG.SUPABASE_KEY, Authorization:'Bearer '+window.CONFIG.SUPABASE_KEY }});
    if(!res.ok) throw new Error('HTTP '+res.status);
    var data = await res.json();
    cache[cat] = data;
    return data;
  }

  function card(b){
    try{ (window.__zfReg=window.__zfReg||{})['b'+(b.id||'')]=b; }catch(e){}
    var acts='';
    if(b.phone)    acts += '<a class="call" href="tel:'+esc(b.phone)+'">📞 اتصل</a>';
    if(b.whatsapp) acts += '<a class="wa" href="https://wa.me/'+esc(b.whatsapp)+'">واتساب</a>';
    if(b.map_url)  acts += '<a href="'+esc(b.map_url)+'">📍 الموقع</a>';
    var thumb = b.image_url
      ? '<img class="thumb" src="'+esc(b.image_url)+'" alt="">'
      : '<div class="thumb"><svg viewBox="0 0 64 64" width="34" height="34"><use href="#'
        + (ICONS[b.category]||'i1') + '"/></svg></div>';
    var line = [b.address, b.city].filter(Boolean).join(' — ');
    return '<article class="biz'+(b.featured?' featured':'')+'" data-bid="'+(b.id||'')+'">'
      + (b.featured?'<span class="tag">مميز</span>':'')
      + (b.id?'<button class="fav" data-fid="'+b.id+'" aria-label="حفظ">♥</button>':'')
      + '<button class="shr" data-sname="'+esc(b.name)+'" data-ssub="'+esc(b.subtitle||'')+'" data-sphone="'+esc(b.phone||'')+'" aria-label="مشاركة">↗</button>'
      + thumb + '<div class="info"><h3>'+esc(b.name)+'</h3>'
      + (b.subtitle?'<p>'+esc(b.subtitle)+'</p>':'')
      + (line?'<p>'+esc(line)+'</p>':'')
      + (acts?'<div class="acts">'+acts+'</div>':'')
      + '</div></article>';
  }

  window.zfCard = card;
  function render(list){
    if(!list.length){
      body.innerHTML = '<div class="state"><b>ماكو محلات بهذا القسم للحين</b>'
        + 'كون انت الأول — أضف محلك من قسم الإعلانات</div>';
    } else {
      body.innerHTML = list.map(card).join('');
      if(window.zfMarks) window.zfMarks();
      if(window.zfLogView) window.zfLogView(list);
    }
    count.textContent = list.length ? list.length + ' نتيجة' : '';
  }

  var lastCat = null;
  window.refreshCategory = function(){ if(lastCat) apply(); };
  function apply(){
    var g = window.getGov ? window.getGov() : "";
    var q = box.value.trim();
    var d = window.getDist ? window.getDist() : "";
    var list = current.filter(function(b){
      if(g && (b.city||"") !== g) return false;
      if(d && (b.district||"") !== d) return false;
      if(q && (b.name+' '+(b.subtitle||'')+' '+(b.address||'')+' '+(b.city||'')).indexOf(q) === -1) return false;
      return true;
    });
    render(list);
  }
  window.openCategory = async function(cat){
    lastCat = cat;
    title.textContent = cat; box.value=''; body.innerHTML='<div class="state"><div class="spin"></div>جاري التحميل</div>';
    if(window.showScreen) window.showScreen('cat');
    else { scr.classList.add('open'); scr.setAttribute('aria-hidden','false'); }
    try{
      current = await load(cat);
      apply();
    }catch(err){
      body.innerHTML = '<div class="state"><b>ما وصلنا للبيانات</b>'
        + 'تأكد من الانترنت وحاول مرة ثانية</div>';
      count.textContent='';
    }
  };

  function close(){
    scr.classList.remove('open'); scr.setAttribute('aria-hidden','true');
  }
  document.getElementById('catBack').addEventListener('click', function(){
    if(window.zfBack) window.zfBack(); else location.hash=''; });

  box.addEventListener('input', apply);

  /* ---- شريط العروض المتحرك من قاعدة البيانات (جدول ads) ---- */
  (async function(){
    var track = document.getElementById('tkTrack');
    if(!track) return;
    var items = [];
    if(connected){
      try{
        var url = window.CONFIG.SUPABASE_URL.replace(/\/$/,'') + '/rest/v1/ads'
                + '?select=title,body,priority,color&active=eq.true&order=priority.desc&limit=12';
        var r = await fetch(url,{headers:{apikey:window.CONFIG.SUPABASE_KEY,
                Authorization:'Bearer '+window.CONFIG.SUPABASE_KEY}});
        var rows = await r.json();
        if(Array.isArray(rows)){
          items = rows.map(function(a){
            return '<b>'+esc(a.title||'')+'</b>' + (a.body ? ' — '+esc(a.body) : '');
          });
          /* لون الشريط: نستخدم لون أعلى إعلان عنده لون */
          var withColor = rows.filter(function(a){ return a.color; });
          var tk = document.getElementById('offersTicker');
          if(tk && withColor.length){
            tk.style.background = withColor[0].color;
            tk.style.animation = 'none';
          }
        }
      }catch(e){}
    }
    /* لو ماكو عروض بقاعدة البيانات، نخلي رسائل ترحيب افتراضية */
    if(!items.length){
      items = [
        'أهلاً بيك بتطبيق <b>من زاخو للفاو</b> — كل العراق بخدمتك 🇮🇶',
        '📢 أضف محلك أو خدمتك <b>مجاناً</b> ووصل لآلاف العراقيين',
        '🛒 بيع واشتري بسهولة من قسم <b>السوق</b>',
        '🚨 أرقام <b>الطوارئ</b> بمتناول يدك بأي وقت'
      ];
    }
    /* نكرر العناصر حتى يصير التمرير سلس بلا فراغ */
    var one = items.map(function(x){ return '<span class="tk-item">'+x+'</span>'; }).join('');
    track.innerHTML = one + one;
    /* نظبّط سرعة الحركة حسب عدد العروض */
    var secs = Math.max(18, items.length * 6);
    track.style.animationDuration = secs + 's';
  })();

})();
</script>

<script>
/* ============ المزيد + المحافظات + أضف محلك ============ */
(function(){
  "use strict";
  var GOV = "";                       // "" = كل العراق
  var $ = function(s){ return document.querySelector(s); };
  var say = function(m){ (window.showToast||function(x){alert(x)})(m); };

  var screens = {
    more: $('#moreScreen'), gov: $('#govScreen'),
    ads:  $('#adsScreen'),  join: $('#joinScreen'), cat: $('#catScreen'),
    acct: $('#acctScreen'), fav:  $('#favScreen'), loc:  $('#locScreen'),
    del:  $('#delScreen'),     rate: $('#rateScreen'), adm:  $('#admScreen'),
    notif:$('#notifScreen')
  };
  /* كل شاشة إلها مفتاح بالرابط حتى زر الرجوع مال الموبايل يشتغل */
  var HASHKEY = {
    more:'المزيد', join:'اضف-محلك', ads:'الاعلانات', gov:'المحافظات',
    fav:'المفضلة', loc:'موقعي', del:'التوصيل', rate:'الاسعار',
    acct:'حسابي', adm:'المدير', notif:'الاشعارات'
  };
  function show(k){
    if(HASHKEY[k] && !window.__zfRouting){
      var cur = '';
      try{ cur = decodeURIComponent(location.hash.replace(/^#\/?/, '')); }
      catch(e){ cur = location.hash.replace(/^#\/?/, ''); }
      if(cur !== HASHKEY[k]){
        location.hash = '#/' + encodeURIComponent(HASHKEY[k]);
        return;
      }
    }
    Object.keys(screens).forEach(function(n){
      if(n!==k && screens[n]){ screens[n].classList.remove('open');
        screens[n].setAttribute('aria-hidden','true'); }
    });
    if(screens[k]){ screens[k].classList.add('open'); screens[k].setAttribute('aria-hidden','false'); }
  }
  function hideAll(){
    Object.keys(screens).forEach(function(n){
      if(screens[n]){ screens[n].classList.remove('open'); screens[n].setAttribute('aria-hidden','true'); }
    });
    /* ننضّف نتائج البحث ونرجّع الأقسام حتى ما تبقى الرئيسية فارغة */
    var hits = document.getElementById('smartHits');
    if(hits){ hits.style.display = 'none'; hits.innerHTML = ''; }
    if(window.zfResetTiles) window.zfResetTiles();
  }
  /* رجوع بضغطة وحدة: نرجع بالسجل بدل ما نكدّس صفحات */
  function zfBack(){
    if(location.hash){
      if(history.length > 1) history.back();
      else location.hash = '';
    } else hideAll();
  }
  window.showScreen = show; window.hideScreens = hideAll; window.zfBack = zfBack;

  /* ---- المحافظة المختارة ---- */
  window.getGov = function(){ return GOV; };
  function setGov(g){
    GOV = g || "";
    var label = GOV || "كل العراق";
    var a=$('#govLabel'), b=$('#govVal');
    if(a) a.textContent = label;
    if(b) b.textContent = label;
    document.querySelectorAll('#govGrid button').forEach(function(x){
      x.classList.toggle('on', (x.dataset.gov||"") === GOV); });
    document.querySelectorAll('#govBar button').forEach(function(x){
      x.classList.toggle('on', (x.dataset.gov||"") === GOV); });
    if(window.refreshCategory) window.refreshCategory();
  }
  window.setGov = setGov;

  /* أزرار المحافظات تُبنى ديناميكياً — التعامل معها بالتفويض داخل شاشة محافظتي */
  document.querySelectorAll('#govBar button').forEach(function(b){
    b.addEventListener('click', function(){ setGov(b.dataset.gov); });
  });
  var gb=$('#govBtn'); if(gb) gb.addEventListener('click', function(){ show('gov'); });
  var sos=$('#sosBtn');
  if(sos) sos.addEventListener('click', function(){
    location.hash = '#/' + encodeURIComponent('الطوارئ'); });

  /* ---- التنقل داخل المزيد ---- */
  document.addEventListener('click', function(e){
    var close = e.target.closest('[data-close]');
    if(close){ zfBack(); return; }
    var go = e.target.closest('[data-go]');
    if(go){ e.preventDefault();
      var dr=document.getElementById('drawer'), sc=document.getElementById('scrim');
      if(dr){ dr.classList.remove('open'); } if(sc){ sc.classList.remove('open'); }
      show(go.dataset.go); return; }
    var c = e.target.closest('.mrow[data-cat]');
    if(c){ location.hash = '#/' + encodeURIComponent(c.dataset.cat); }
  });

  /* ---- تبويب المزيد بالشريط السفلي ---- */
  document.querySelectorAll('.tab').forEach(function(t){
    if(t.dataset.tab === 'المزيد') t.addEventListener('click', function(){ show('more'); });
    if(t.dataset.tab === 'الرئيسية') t.addEventListener('click', zfBack);
    if(t.dataset.tab === 'الأقسام') t.addEventListener('click', function(){
      zfBack(); var g=document.getElementById('grid');
      if(g) g.scrollIntoView({behavior:'smooth'}); });
  });

  /* ---- زر الإعلان بالصفحة الرئيسية ---- */
  var cta = document.querySelector('.ads .ad-cta');
  if(cta) cta.addEventListener('click', function(e){ e.stopImmediatePropagation(); show('join'); }, true);

  /* ---- الوضع الليلي من المزيد ---- */
  var tr=$('#themeRow');
  if(tr) tr.addEventListener('click', function(){
    var btn=document.getElementById('themeBtn'); if(btn) btn.click();
    var mi=$('#themeMi');
    if(mi) mi.textContent = document.documentElement.getAttribute('data-theme')==='light' ? '☀️' : '🌙';
  });

  /* ---- المشاركة ---- */
  var sr=$('#shareRow2') || $('#shareRow');
  if(sr) sr.addEventListener('click', async function(){
    var d={title:'من زاخو للفاو', text:'دليل العراق للمحلات والخدمات', url:location.href};
    try{
      if(navigator.share) await navigator.share(d);
      else if(navigator.clipboard){ await navigator.clipboard.writeText(location.href); say('انتسخ الرابط'); }
      else say('انسخ رابط الصفحة وشاركه');
    }catch(err){}
  });

  /* ---- حقل صورة المحل داخل نموذج أضف محلك ---- */
  (function(){
    var slot = document.getElementById('jImgSlot');
    if(!slot) return;
    var tries = 0;
    (function fill(){
      if(window.zfUploadField){
        slot.innerHTML = window.zfUploadField('jImg', '', 'صورة المحل (اختياري)');
      } else if(++tries < 40){ setTimeout(fill, 150); }
      else { slot.innerHTML = '<label>رابط صورة (اختياري)</label>'
             + '<input id="jImg" placeholder="https://...">'; }
    })();
  })();

  /* ---- إرسال طلب الإدراج ---- */
  var jf=$('#joinForm');
  if(jf) jf.addEventListener('submit', async function(e){
    e.preventDefault();
    var f=e.target, btn=f.querySelector('button');
    var d=Object.fromEntries(new FormData(f));
    var C = window.CONFIG || {};
    if(!(C.SUPABASE_URL && C.SUPABASE_KEY)){
      say('استلمنا طلبك — راح نتواصل وياك'); f.reset(); hideAll(); return;
    }
    btn.disabled=true; btn.textContent='جاري الإرسال...';
    try{
      var base = C.SUPABASE_URL.replace(/\/$/,'');
      var H = {apikey:C.SUPABASE_KEY, Authorization:'Bearer '+C.SUPABASE_KEY,
               'Content-Type':'application/json', Prefer:'return=minimal'};
      var jimg = (document.getElementById('jImg')||{}).value || '';

      var full = { name:d.name, category:d.category||null, subtitle:(d.note||null),
                   phone:d.phone||null, city:d.city||null, district:d.district||null,
                   image_url: jimg || null, active:false, status:'بالانتظار', featured:false };
      var noStatus = { name:d.name, category:d.category||null, subtitle:(d.note||null),
                       phone:d.phone||null, city:d.city||null, district:d.district||null,
                       image_url: jimg || null, active:false };
      var core = { name:d.name, category:d.category||null, phone:d.phone||null, active:false };

      var tries = [full, noStatus, core], ok = false, lastErr = '';
      for(var i = 0; i < tries.length && !ok; i++){
        var r = await fetch(base+'/rest/v1/businesses',
                  {method:'POST', headers:H, body:JSON.stringify(tries[i])});
        if(r.ok){ ok = true; break; }
        lastErr = r.status + ' ' + (await r.text()).slice(0,160);
      }

      if(ok){
        say('وصل طلبك ✓ — إعلانك بانتظار موافقة المدير، وبعدها يظهر للناس');
        f.reset(); hideAll();
        try{ if(window.zfClearCache) window.zfClearCache(); }catch(e){}
      } else {
        var note = (d.note||'') + (d.city ? ' — المحافظة: '+d.city : '')
                 + (d.district ? ' — القضاء: '+d.district : '')
                 + (jimg ? ' — صورة: '+jimg : '');
        var r2 = await fetch(base+'/rest/v1/ad_requests', {method:'POST', headers:H,
          body: JSON.stringify({name:d.name, phone:d.phone, category:d.category, note:note})});
        if(r2.ok) alert('ما انضاف للدليل مباشرة. سبب الرفض:\n' + lastErr
                      + '\n\nانحفظ كطلب بلوحة المدير.');
        else      alert('ما انضاف نهائياً.\nالدليل: ' + lastErr
                      + '\nالطلبات: ' + r2.status);
      }
    }catch(err){ alert('خطأ اتصال: ' + (err && err.message ? err.message : err)); }
    btn.disabled=false; btn.textContent='أرسل الطلب';
  });
})();
</script>
<script>
/* ====== المفضلة العامة: تخدم السوق والإعلانات ====== */
window.getFavorites = function(){
  try{ return JSON.parse(localStorage.getItem('app_user_favorites') || '[]'); }
  catch(e){ return []; }
};
window.toggleFavorite = function(item){
  if(!item) return;
  var favs = window.getFavorites();
  var id = String(item.id || item.title || item.name || '');
  var i = favs.findIndex(function(f){ return String(f.id || f.title || f.name || '') === id; });
  if(i > -1) favs.splice(i,1); else favs.push(item);
  localStorage.setItem('app_user_favorites', JSON.stringify(favs));
  if(window.showToast) window.showToast(i > -1 ? 'انشال من المفضلة' : 'انحفظ بالمفضلة');
  if(location.hash.indexOf(encodeURIComponent('المفضلة')) > -1 && window.openFav) window.openFav();
};
/* ============ مشاركة أي إعلان ============ */
window.zfShareItem = async function(btn){
  if(!btn) return;
  var d = btn.dataset || {};
  var title = d.st || 'من زاخو للفاو';
  var lines = [];
  lines.push('📢 ' + title);
  if(d.sp) lines.push('💰 ' + d.sp);
  if(d.sl) lines.push('📍 ' + d.sl);
  if(d.sph) lines.push('📞 ' + d.sph);
  lines.push('');
  lines.push('شفته بتطبيق «من زاخو للفاو» — دليل العراق للمحلات والخدمات:');
  var url = 'https://square-tree-80ed.minbalad2020.workers.dev/';
  var text = lines.join('\n');
  try{
    if(navigator.share){ await navigator.share({title:title, text:text, url:url}); return; }
  }catch(e){ return; }
  /* لو المشاركة مو مدعومة، ننسخ النص */
  try{ await navigator.clipboard.writeText(text + '\n' + url); alert('تم نسخ الإعلان — الصقه بأي محادثة'); }
  catch(e){ alert(text + '\n' + url); }
};
document.addEventListener('click', function(e){
  var sb = e.target.closest('.zshare');
  if(sb){ e.preventDefault(); e.stopPropagation(); window.zfShareItem(sb); }
});

window.isFavorited = function(id){
  id = String(id);
  return window.getFavorites().some(function(f){
    return String(f.id || f.title || f.name || '') === id; });
};
/* يبدل القلب بمكانه بدون ما يعيد رسم القائمة */
window.zfHeart = function(btn, item){
  /* نضيف تفاصيل الإعلان من الأزرار حتى تظهر المفضلة كاملة */
  if(btn && btn.dataset){
    if(btn.dataset.fp && !item.price) item.price = btn.dataset.fp;
    if(btn.dataset.fc) item.city = btn.dataset.fc;
    if(btn.dataset.fd) item.district = btn.dataset.fd;
    if(btn.dataset.fi) item.image_url = btn.dataset.fi;
    if(btn.dataset.fb) item.body = btn.dataset.fb;
  }
  window.toggleFavorite(item);
  var id = String(item.id || item.title || item.name || '');
  var isOn = window.isFavorited(id);
  btn.classList.toggle('on', isOn);
  /* نبدّل الإيموجي لو الزر يستخدم إيموجي قلب */
  if(btn.textContent==='🤍' || btn.textContent==='❤️') btn.textContent = isOn ? '❤️' : '🤍';
};
window.removeFromFav = function(id){
  var favs = window.getFavorites().filter(function(f){
    return String(f.id || f.title || f.name || '') !== String(id); });
  localStorage.setItem('app_user_favorites', JSON.stringify(favs));
  if(window.openFav) window.openFav();
};
</script>

<script>
/* ============ روابط الأقسام والصفحات ============ */
(function(){
  "use strict";
  var hero = document.querySelector('.hero');
  if(hero){
    var bg = getComputedStyle(hero).backgroundImage;
    if(bg && bg !== 'none') document.getElementById('pageBg').style.backgroundImage = bg;
  }
  var PAGES = {'المزيد':'more','اضف-محلك':'join','الاعلانات':'ads','المحافظات':'gov',
               'المفضلة':'fav','موقعي':'loc','التوصيل':'del','الاسعار':'rate',
               'حسابي':'acct','المدير':'adm','الاشعارات':'notif'};
  function route(){
    var k = decodeURIComponent(location.hash.replace(/^#\/?/, ''));
    if(!k){ if(window.hideScreens) window.hideScreens(); return; }
    if(PAGES[k]){ window.__zfRouting = true;
      if(window.showScreen) window.showScreen(PAGES[k]);
      window.__zfRouting = false;
      if(PAGES[k] === 'fav' && window.openFav) window.openFav();
      if(PAGES[k] === 'ads' && window.openAds) window.openAds();
      if(PAGES[k] === 'gov' && window.openGovHub) window.openGovHub();
      if(PAGES[k] === 'notif' && window.openNotif) window.openNotif();
      return; }
    if(window.openCategory) window.openCategory(k);
  }
  window.addEventListener('hashchange', route);
  route();

  document.getElementById('grid').addEventListener('click', function(e){
    var t = e.target.closest('.tile');
    if(t) location.hash = '#/' + encodeURIComponent(t.dataset.name);
  }, true);
  document.querySelectorAll('[data-close]').forEach(function(b){
    b.addEventListener('click', function(){ if(window.zfBack) window.zfBack(); });
  });
})();
</script>


<script>
/* ============ الإعلانات: محافظة ← قضاء ← إعلانات ============ */
(function(){
  "use strict";
  var IRAQ = {"بغداد": ["الرصافة", "الكرخ", "الأعظمية", "الكاظمية", "مدينة الصدر", "المدائن", "أبو غريب", "الطارمية", "المحمودية", "التاجي", "النهروان"], "البصرة": ["البصرة", "الزبير", "أبو الخصيب", "شط العرب", "القرنة", "المدينة", "الفاو", "الهارثة"], "نينوى": ["الموصل", "تلعفر", "سنجار", "الحمدانية", "تلكيف", "الشيخان", "البعاج", "الحضر", "مخمور", "حمام العليل"], "أربيل": ["أربيل", "شقلاوة", "كويسنجق", "سوران", "مخمور", "جومان", "رواندز", "خبات", "ميركه سور"], "السليمانية": ["السليمانية", "چمچمال", "كلار", "رانية", "دوكان", "پنجوين", "دربنديخان", "ماوت", "سيد صادق", "شاربازير", "قره داغ"], "دهوك": ["دهوك", "زاخو", "سميل", "العمادية", "عقرة", "بردرش"], "حلبجة": ["حلبجة", "خورمال", "سيروان", "بيارة"], "كركوك": ["كركوك", "الحويجة", "داقوق", "دبس"], "ديالى": ["بعقوبة", "المقدادية", "خانقين", "بلدروز", "الخالص", "كفري", "المنصورية"], "الأنبار": ["الرمادي", "الفلوجة", "هيت", "حديثة", "عانة", "راوة", "القائم", "الرطبة", "الخالدية", "الحبانية"], "صلاح الدين": ["تكريت", "سامراء", "بلد", "الدجيل", "بيجي", "الدور", "الشرقاط", "طوزخورماتو", "الإسحاقي", "العلم"], "بابل": ["الحلة", "المحاويل", "المسيب", "الهاشمية", "القاسم", "الإسكندرية"], "كربلاء": ["كربلاء", "الهندية", "عين التمر"], "النجف": ["النجف", "الكوفة", "المناذرة", "المشخاب", "الحيرة"], "واسط": ["الكوت", "الصويرة", "النعمانية", "الحي", "بدرة", "العزيزية", "الزبيدية"], "الديوانية": ["الديوانية", "عفك", "الشامية", "الحمزة", "السنية"], "ميسان": ["العمارة", "المجر الكبير", "قلعة صالح", "علي الغربي", "الميمونة", "الكحلاء"], "ذي قار": ["الناصرية", "الشطرة", "سوق الشيوخ", "الرفاعي", "الجبايش", "النصر", "الإصلاح"], "المثنى": ["السماوة", "الرميثة", "الخضر", "السلمان", "الوركاء"]};
  var GOVS = Object.keys(IRAQ);

  var DEMO_ADS = [
    {title:"مطعم النخيل — خصم افتتاح", body:"خصم ٢٠٪ على كل الوجبات لأول أسبوع", phone:"07701234567", city:"بغداد", district:"الكرخ", priority:9},
    {title:"معرض دجلة للسيارات", body:"سيارات مستوردة وأقساط مريحة", phone:"07709998877", city:"بغداد", district:"الرصافة", priority:3},
    {title:"مخبز بلد الذهبي", body:"صمون حجري طازة يومياً", phone:"07711234567", city:"صلاح الدين", district:"بلد", priority:6},
    {title:"معرض تكريت للأثاث", body:"عروض غرف نوم كاملة", phone:"07712345678", city:"صلاح الدين", district:"تكريت", priority:4},
    {title:"صيدلية سامراء المركزية", body:"مناوبة ٢٤ ساعة وتوصيل", phone:"07713456789", city:"صلاح الدين", district:"سامراء", priority:2},
    {title:"فندق الفاو الدولي", body:"عرض نهاية الأسبوع — غرفتين بسعر وحدة", phone:"07709876543", city:"البصرة", district:"الفاو", priority:7},
    {title:"صيدلية الشفاء", body:"توصيل مجاني داخل القضاء", phone:"07803334455", city:"البصرة", district:"الزبير", priority:2},
    {title:"سوق زاخو الجديد", body:"افتتاح ٢٠ محل — احجز محلك", phone:"07501112233", city:"دهوك", district:"زاخو", priority:6},
    {title:"مركز أربيل للياقة", body:"اشتراك ٣ أشهر بسعر شهرين", phone:"07504445566", city:"أربيل", district:"أربيل", priority:4}
  ];

  var body=document.getElementById('catBody'), title=document.getElementById('catTitle'),
      count=document.getElementById('catCount'), bar=document.getElementById('govBar'),
      search=document.querySelector('.screen-search');

  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  var cache=null;
  async function load(){
    if(cache) return cache;
    var C = window.CONFIG || {};
    if(!(C.SUPABASE_URL && C.SUPABASE_KEY)) return DEMO_ADS;
    var u = C.SUPABASE_URL.replace(/\/$/,'') + '/rest/v1/ads?select=*&order=priority.desc';
    var r = await fetch(u,{headers:{apikey:C.SUPABASE_KEY, Authorization:'Bearer '+C.SUPABASE_KEY}});
    if(!r.ok) throw new Error(r.status);
    cache = await r.json();
    return cache;
  }

  function crumb(gov, dist){
    var h = '<div class="crumb"><button data-lvl="0">🇮🇶 كل العراق</button>';
    if(gov){ h += '<span class="sep">‹</span>';
      if(dist) h += '<button data-lvl="1">'+esc(gov)+'</button><span class="sep">‹</span><span class="now">'+esc(dist)+'</span>';
      else h += '<span class="now">'+esc(gov)+'</span>';
    }
    return h + '</div>';
  }

  function card(a, i){
    var acts = a.phone ? '<a class="cta" href="tel:'+esc(a.phone)+'">📞 اتصل</a>' : '';
    var link = a.link ? '<a class="cta" href="'+esc(a.link)+'" target="_blank">🔗 الرابط</a>' : '';
    var place = [a.district, a.city].filter(Boolean).join(' - ') || 'كل العراق';
    
    // زر المفضلة ❤️
    var _aid = esc(a.id || a.title);
    var _aon = (window.isFavorited && window.isFavorited(_aid));
    var _abody = esc(String(a.body||'').replace(/[\r\n]+/g,' ').slice(0,300));
    var _acity = esc(a.city||''); var _adist = esc(a.district||'');
    var _apic  = esc((String(a.image_url||'').split('|')[0]||'').trim());
    var fav = '<button type="button" class="mfav'+(_aon?' on':'')+'" aria-label="حفظ"'
            + ' data-fp="'+esc(a.price||'')+'" data-fc="'+_acity+'" data-fd="'+_adist+'" data-fi="'+_apic+'" data-fb="'+_abody+'"'
            + ' onclick="event.stopPropagation(); window.zfHeart(this,{id:\''+_aid+'\', title:\''+esc(a.title)+'\', body:\''+esc(a.body||'')+'\', phone:\''+esc(a.phone||'')+'\'})">♥</button>';

    fav += '<button type="button" class="zshare mfav" aria-label="شارك" data-st="'+esc(a.title)+'" data-sp="" data-sl="'+esc([a.district,a.city].filter(Boolean).join(' - '))+'" data-sph="'+esc(a.phone||'')+'">📤</button>';
    return '<article class="adcard'+(i===0?' hot':'')+'">' + fav + '<h3>'+esc(a.title)+'</h3>'
        + (a.body?'<p>'+esc(a.body)+'</p>':'')
        + '<div class="meta"><span class="chip">📍 '+esc(place)+'</span>'
        + (i===0?'<span class="chip">★ مميز</span>':'') + acts + link + '</div></article>';
}

  /* ---------- المستوى 1: المحافظات ---------- */
  function lvlGov(ads){
    var n={}; ads.forEach(function(a){ if(a.city) n[a.city]=(n[a.city]||0)+1; });
    title.textContent='الإعلانات'; count.textContent=ads.length+' إعلان';
    body.innerHTML = crumb()
      + '<div class="sechead">اختر محافظتك</div><div class="citygrid">'
      + '<button class="citycard all" data-gov="*"><span class="pin">🇮🇶</span>'
      + '<span><span class="cn">كل العراق</span><span class="cc">'+ads.length+' إعلان</span></span></button>'
      + GOVS.map(function(g){ var c=n[g]||0;
          return '<button class="citycard" data-gov="'+esc(g)+'"><span class="pin">📍</span>'
            +'<span><span class="cn">'+esc(g)+'</span><span class="cc">'
            + (c? c+' إعلان' : 'ماكو إعلانات بعد')+'</span></span></button>'; }).join('')
      + '</div>';
    body.querySelectorAll('.citycard').forEach(function(b){
      b.addEventListener('click', function(){
        if(b.dataset.gov === '*') lvlAds(ads, null, null);
        else lvlDist(ads, b.dataset.gov);
      });
    });
    wire(ads);
  }

  /* ---------- المستوى 2: الأقضية ---------- */
  function lvlDist(ads, gov){
    var inGov = ads.filter(function(a){ return a.city === gov; });
    var n={}; inGov.forEach(function(a){ if(a.district) n[a.district]=(n[a.district]||0)+1; });
    var dists = IRAQ[gov] || [];
    title.textContent = gov; count.textContent = inGov.length+' إعلان';
    body.innerHTML = crumb(gov)
      + '<div class="sechead">اختر القضاء أو المدينة</div><div class="citygrid">'
      + '<button class="citycard all" data-d="*"><span class="pin">🗺️</span>'
      + '<span><span class="cn">كل '+esc(gov)+'</span><span class="cc">'+inGov.length+' إعلان</span></span></button>'
      + dists.map(function(d){ var c=n[d]||0;
          return '<button class="citycard" data-d="'+esc(d)+'"><span class="pin d">🏙️</span>'
            +'<span><span class="cn">'+esc(d)+'</span><span class="cc">'
            + (c? c+' إعلان' : 'ماكو إعلانات بعد')+'</span></span></button>'; }).join('')
      + '</div>';
    body.querySelectorAll('.citycard').forEach(function(b){
      b.addEventListener('click', function(){
        lvlAds(ads, gov, b.dataset.d === '*' ? null : b.dataset.d);
      });
    });
    wire(ads);
  }

  /* ---------- المستوى 3: الإعلانات ---------- */
  function lvlAds(ads, gov, dist){
    var list = ads.filter(function(a){
      if(gov && a.city && a.city !== gov) return false;
      if(dist && a.district && a.district !== dist) return false;
      if(dist && !a.district && a.city !== gov) return false;
      return true;
    });
    list.sort(function(x,y){ return (y.priority||0)-(x.priority||0); });
    title.textContent = dist ? ('إعلانات '+dist) : (gov ? ('إعلانات '+gov) : 'إعلانات كل العراق');
    count.textContent = list.length ? list.length+' إعلان' : '';
    body.innerHTML = crumb(gov, dist)
      + (list.length ? list.map(card).join('')
        : '<div class="state"><b>ماكو إعلانات هنا للحين</b>كون انت الأول — أضف إعلانك من المزيد</div>');
    wire(ads);
  }

  function wire(ads){
    body.querySelectorAll('.crumb button').forEach(function(b){
      b.addEventListener('click', function(){
        if(b.dataset.lvl === '0') lvlGov(ads);
        else lvlDist(ads, b.textContent.trim());
      });
    });
  }

  async function openAds(){
    title.textContent='الإعلانات'; count.textContent='';
    if(bar) bar.style.display='none';
    if(search) search.style.display='none';
    body.innerHTML = '<div class="state"><div class="spin"></div>جاري التحميل</div>';
    if(window.showScreen) window.showScreen('cat');
    try{ lvlGov(await load()); }
    catch(e){ body.innerHTML='<div class="state"><b>ما وصلنا للإعلانات</b>تأكد من الانترنت وحاول مرة ثانية</div>'; }
  }

  var orig = window.openCategory;
  window.openCategory = function(cat){
    if(cat === 'الإعلانات') return openAds();
    if(bar) bar.style.display='';
    if(search) search.style.display='';
    return orig.apply(this, arguments);
  };

  /* ---------- القضاء داخل نموذج أضف محلك ---------- */
  var gsel=document.getElementById('jg'), dsel=document.getElementById('jd');
  if(gsel && dsel){
    gsel.addEventListener('change', function(){
      var list = IRAQ[gsel.value] || [];
      dsel.innerHTML = '<option value="">اختر القضاء</option>'
        + list.map(function(d){ return '<option>'+d+'</option>'; }).join('');
      dsel.disabled = !list.length;
    });
    dsel.disabled = true;
  }
})();
</script>


<script>
/* ============ موقعي — تحديد الموقع على خريطة العراق ============ */
(function(){
  "use strict";
  var GC = {"بغداد": [33.31, 44.36], "البصرة": [30.51, 47.78], "نينوى": [36.34, 43.13], "أربيل": [36.19, 44.01], "السليمانية": [35.56, 45.44], "دهوك": [36.87, 42.99], "حلبجة": [35.18, 45.99], "كركوك": [35.47, 44.39], "ديالى": [33.75, 44.64], "الأنبار": [33.42, 43.31], "صلاح الدين": [34.61, 43.68], "بابل": [32.48, 44.43], "كربلاء": [32.61, 44.02], "النجف": [31.99, 44.31], "واسط": [32.51, 45.82], "الديوانية": [31.99, 44.93], "ميسان": [31.84, 47.15], "ذي قار": [31.05, 46.26], "المثنى": [31.32, 45.28]}, PROJ = {"lon0": 38.6, "lat0": 37.55, "s": 11.8, "kx": 9.86253};
  var $=function(s){return document.querySelector(s)};
  var say=function(m){ (window.showToast||function(x){alert(x)})(m); };

  /* نفس إسقاط الخريطة: من إحداثيات جغرافية إلى نقطة على الرسم */
  function xy(lat, lon){
    return { x:(lon - PROJ.lon0) * PROJ.kx, y:(PROJ.lat0 - lat) * PROJ.s };
  }
  var QADA = [
["الرصافة","بغداد",33.34,44.42],["الكرخ","بغداد",33.31,44.36],["الأعظمية","بغداد",33.38,44.37],["الكاظمية","بغداد",33.38,44.34],["مدينة الصدر","بغداد",33.39,44.47],["المدائن","بغداد",33.11,44.58],["أبو غريب","بغداد",33.31,44.18],["الطارمية","بغداد",33.63,44.36],["المحمودية","بغداد",33.11,44.30],["التاجي","بغداد",33.52,44.25],["النهروان","بغداد",33.22,44.72],
["البصرة","البصرة",30.51,47.78],["الزبير","البصرة",30.39,47.71],["أبو الخصيب","البصرة",30.44,47.98],["شط العرب","البصرة",30.55,47.90],["القرنة","البصرة",31.01,47.44],["المدينة","البصرة",30.96,47.43],["الفاو","البصرة",29.97,48.47],["الهارثة","البصرة",30.62,47.76],
["الموصل","نينوى",36.34,43.13],["تلعفر","نينوى",36.38,42.45],["سنجار","نينوى",36.32,41.85],["الحمدانية","نينوى",36.27,43.38],["تلكيف","نينوى",36.49,43.12],["الشيخان","نينوى",36.69,43.34],["البعاج","نينوى",35.94,41.64],["الحضر","نينوى",35.58,42.72],["حمام العليل","نينوى",36.16,43.26],
["أربيل","أربيل",36.19,44.01],["شقلاوة","أربيل",36.40,44.32],["كويسنجق","أربيل",36.08,44.63],["سوران","أربيل",36.65,44.55],["مخمور","أربيل",35.77,43.60],["جومان","أربيل",36.63,44.91],["رواندز","أربيل",36.61,44.53],["خبات","أربيل",36.27,43.63],["ميركه سور","أربيل",36.78,44.61],
["السليمانية","السليمانية",35.56,45.44],["چمچمال","السليمانية",35.53,44.83],["كلار","السليمانية",34.63,45.32],["رانية","السليمانية",36.25,44.88],["دوكان","السليمانية",35.95,44.95],["پنجوين","السليمانية",35.62,45.95],["دربنديخان","السليمانية",35.11,45.70],["ماوت","السليمانية",35.87,45.44],["سيد صادق","السليمانية",35.36,45.86],["شاربازير","السليمانية",35.85,45.28],["قره داغ","السليمانية",35.28,45.36],
["دهوك","دهوك",36.87,42.99],["زاخو","دهوك",37.14,42.68],["سميل","دهوك",36.86,42.85],["العمادية","دهوك",37.09,43.49],["عقرة","دهوك",36.74,43.89],["بردرش","دهوك",36.68,43.60],
["حلبجة","حلبجة",35.18,45.99],["خورمال","حلبجة",35.30,45.90],["سيروان","حلبجة",35.15,45.85],["بيارة","حلبجة",35.19,46.14],
["كركوك","كركوك",35.47,44.39],["الحويجة","كركوك",35.32,43.77],["داقوق","كركوك",35.13,44.44],["دبس","كركوك",35.66,44.08],
["بعقوبة","ديالى",33.75,44.64],["المقدادية","ديالى",33.98,44.94],["خانقين","ديالى",34.35,45.39],["بلدروز","ديالى",33.70,45.09],["الخالص","ديالى",33.83,44.53],["كفري","ديالى",34.69,44.97],["المنصورية","ديالى",33.97,44.85],
["الرمادي","الأنبار",33.42,43.31],["الفلوجة","الأنبار",33.35,43.78],["هيت","الأنبار",33.64,42.83],["حديثة","الأنبار",34.13,42.38],["عانة","الأنبار",34.37,41.95],["راوة","الأنبار",34.47,41.92],["القائم","الأنبار",34.37,41.10],["الرطبة","الأنبار",33.04,40.28],["الخالدية","الأنبار",33.38,43.50],["الحبانية","الأنبار",33.36,43.56],
["تكريت","صلاح الدين",34.61,43.68],["سامراء","صلاح الدين",34.20,43.87],["بلد","صلاح الدين",34.01,44.15],["الدجيل","صلاح الدين",33.85,44.24],["بيجي","صلاح الدين",34.93,43.49],["الدور","صلاح الدين",34.46,43.79],["الشرقاط","صلاح الدين",35.46,43.26],["طوزخورماتو","صلاح الدين",34.88,44.63],["الإسحاقي","صلاح الدين",33.93,44.28],["العلم","صلاح الدين",34.66,43.77],
["الحلة","بابل",32.48,44.43],["المحاويل","بابل",32.75,44.42],["المسيب","بابل",32.78,44.29],["الهاشمية","بابل",32.44,44.68],["القاسم","بابل",32.31,44.65],["الإسكندرية","بابل",32.88,44.36],
["كربلاء","كربلاء",32.61,44.02],["الهندية","كربلاء",32.55,44.27],["عين التمر","كربلاء",32.61,43.49],
["النجف","النجف",31.99,44.31],["الكوفة","النجف",32.03,44.40],["المناذرة","النجف",31.85,44.48],["المشخاب","النجف",31.80,44.53],["الحيرة","النجف",31.87,44.45],
["الكوت","واسط",32.51,45.82],["الصويرة","واسط",32.92,44.78],["النعمانية","واسط",32.53,45.38],["الحي","واسط",32.17,46.04],["بدرة","واسط",33.11,45.95],["العزيزية","واسط",32.91,45.07],["الزبيدية","واسط",32.72,45.29],
["الديوانية","الديوانية",31.99,44.93],["عفك","الديوانية",32.06,45.24],["الشامية","الديوانية",31.96,44.60],["الحمزة","الديوانية",31.73,44.98],["السنية","الديوانية",31.90,44.79],
["العمارة","ميسان",31.84,47.15],["المجر الكبير","ميسان",31.56,47.12],["قلعة صالح","ميسان",31.52,47.28],["علي الغربي","ميسان",32.46,46.72],["الميمونة","ميسان",31.73,47.28],["الكحلاء","ميسان",31.71,47.20],
["الناصرية","ذي قار",31.05,46.26],["الشطرة","ذي قار",31.41,46.17],["سوق الشيوخ","ذي قار",30.89,46.47],["الرفاعي","ذي قار",31.68,46.10],["الجبايش","ذي قار",30.97,46.98],["النصر","ذي قار",31.10,46.10],["الإصلاح","ذي قار",31.30,46.44],
["السماوة","المثنى",31.32,45.28],["الرميثة","المثنى",31.53,45.20],["الخضر","المثنى",31.10,45.55],["السلمان","المثنى",30.50,44.55],["الوركاء","المثنى",31.32,45.64]
];

function nearestGov(lat, lon){
  var best=null, bd=1e9;
  for(var i=0;i<QADA.length;i++){
    var d=Math.pow(QADA[i][2]-lat,2)+Math.pow((QADA[i][3]-lon)*0.84,2);
    if(d<bd){ bd=d; best=QADA[i]; }
  }
  return {gov:best[1], qada:best[0], km: Math.round(Math.sqrt(bd)*111)};
}

  var found=null;

  function drawPin(lat, lon){
    var p=xy(lat, lon), g=$('#mePin');
    if(!g) return;
    $('#meHalo').setAttribute('cx', p.x); $('#meHalo').setAttribute('cy', p.y);
    $('#meDot').setAttribute('cx', p.x);  $('#meDot').setAttribute('cy', p.y);
    g.style.display='';
  }

  async function reverse(lat, lon){
    try{
      var r=await fetch('https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat='
        +lat+'&lon='+lon+'&accept-language=ar&zoom=12',{headers:{'Accept':'application/json'}});
      if(!r.ok) return null;
      var a=(await r.json()).address||{};
      return [a.suburb||a.neighbourhood||a.village||a.town||a.city_district,
              a.county||a.city, a.state].filter(Boolean).join(' — ');
    }catch(e){ return null; }
  }

  function locate(){
    var info=$('#locInfo');
    if(!navigator.geolocation){
      info.innerHTML='<div class="big">جهازك ما يدعم تحديد الموقع</div>'
        +'<div class="sub">اختر محافظتك يدوياً من الزر تحت.</div>'; return;
    }
    info.innerHTML='<div class="big">نحدد موقعك...</div><div class="sub">اسمح للتطبيق بالوصول للموقع، وتأكد إن تحديد الموقع (GPS) شغّال.</div>';

    var settled = false, lowTried = false;

    function success(p){
      if(settled) return;
      settled = true;
      var lat=p.coords.latitude, lon=p.coords.longitude, acc=Math.round(p.coords.accuracy||0);
      drawPin(lat, lon);
      var n=nearestGov(lat, lon);
      found=n.gov;
      var out = n.km > 260
        ? '<div class="big">يبدو انك خارج العراق</div>'
          +'<div class="sub">أقرب محافظة عراقية إلك: <b>'+n.gov+'</b></div>'
        : '<div class="big">'+n.gov+'</div>'
          +'<div class="sub" id="locAddr">قضاء <b>'+(n.qada||'')+'</b></div>';
      info.innerHTML = out
        + '<div class="co">'+lat.toFixed(5)+', '+lon.toFixed(5)+(acc?' • دقة '+acc+' م':'')+'</div>';
      $('#locGo').textContent = '✓ اعتمد ' + n.gov + ' وشوف محلاتها';
      $('#locGo').dataset.mode = 'apply';
      /* تفاصيل أدق من الإنترنت لو متوفر (اختياري) */
      reverse(lat, lon).then(function(addr){
        var el=$('#locAddr');
        if(el && addr) el.innerHTML = addr;
      });
    }

    /* لو فشل GPS الدقيق نجرب تحديد عبر الشبكة — يشتغل حتى داخل البيت */
    function tryLow(){
      lowTried = true;
      info.innerHTML='<div class="big">نجرب طريقة ثانية...</div>'
        +'<div class="sub">نحدد موقعك عبر الشبكة (يشتغل حتى داخل البيت)</div>';
      navigator.geolocation.getCurrentPosition(success, finalFail,
        {enableHighAccuracy:false, timeout:20000, maximumAge:300000});
    }

    function onErr(err){
      if(settled) return;
      if(!lowTried && (!err || err.code === 3 || err.code === 2)){ tryLow(); return; }
      finalFail(err);
    }

    function finalFail(err){
      if(settled) return;
      settled = true;
      var why = 'شغّل تحديد الموقع (GPS) من إعدادات الهاتف وحاول مرة ثانية، أو اختر محافظتك يدوياً.';
      if(err && err.code === 1) why = 'تحديد الموقع مطفي أو الإذن مرفوض. شغّل الموقع من إعدادات الهاتف واسمح للتطبيق، بعدها حاول مرة ثانية.';
      else if(err && err.code === 3) why = 'الإشارة ضعيفة أو الموقع مطفي. شغّل تحديد الموقع (GPS) واطلع لمكان مفتوح، وحاول مرة ثانية.';
      /* زر يفتح إعدادات الموقع بالموبايل مباشرة (لو التطبيق يدعمه) */
      var canOpen = !!(window.Android && window.Android.openLocationSettings);
      var btns = (canOpen ? '<button class="locbtn" id="openLocSet" style="margin-top:12px">📍 اذهب لتفعيل تحديد الموقع</button>' : '')
               + '<button class="locbtn" id="retryLoc" style="margin-top:10px;background:var(--surface-2);color:var(--text)">🔄 حاول مرة ثانية</button>';
      info.innerHTML = '<div class="big">ما كدرنا نحدد موقعك</div><div class="sub">'+why+'</div>'+btns;
      var os=document.getElementById('openLocSet');
      if(os) os.addEventListener('click', function(){ try{ window.Android.openLocationSettings(); }catch(e){} });
      var rt=document.getElementById('retryLoc');
      if(rt) rt.addEventListener('click', function(){ locate(); });
    }

    navigator.geolocation.getCurrentPosition(success, onErr,
      {enableHighAccuracy:true, timeout:12000, maximumAge:60000});
  }

  var le=$('#locEnable');
  if(le) le.addEventListener('click', function(){
    if(window.Android && window.Android.openLocationSettings){ window.Android.openLocationSettings(); }
    else { alert('افتح إعدادات الهاتف ← الموقع (Location) وشغّله، بعدها ارجع واضغط «حدد موقعي الآن».'); }
  });
  var go=$('#locGo');
  if(go) go.addEventListener('click', function(){
    if(this.dataset.mode === 'apply' && found){
      if(window.setGov) window.setGov(found);
      say('محافظتك: '+found);
      if(window.hideScreens) window.hideScreens();
      return;
    }
    locate();
  });
  var man=$('#locManual');
  if(man) man.addEventListener('click', function(){ if(window.showScreen) window.showScreen('gov'); });

  /* فتح الشاشة من الأزرار */
  function openLoc(){ if(window.showScreen) window.showScreen('loc'); }
  window.openLocation = openLoc;
  var nb=$('#nearBtn'); if(nb){ var c=nb.cloneNode(true); nb.parentNode.replaceChild(c,nb);
    c.addEventListener('click', openLoc); }
  document.addEventListener('click', function(e){
    if(e.target.closest('[data-go="loc"]')) openLoc();
  });
})();
</script>

<script>
/* ============ خدمة التوصيل — كل العراق ============ */
(function(){
  "use strict";
  var IRAQ = {"بغداد": ["الرصافة", "الكرخ", "الأعظمية", "الكاظمية", "مدينة الصدر", "المدائن", "أبو غريب", "الطارمية", "المحمودية", "التاجي", "النهروان"], "البصرة": ["البصرة", "الزبير", "أبو الخصيب", "شط العرب", "القرنة", "المدينة", "الفاو", "الهارثة"], "نينوى": ["الموصل", "تلعفر", "سنجار", "الحمدانية", "تلكيف", "الشيخان", "البعاج", "الحضر", "مخمور", "حمام العليل"], "أربيل": ["أربيل", "شقلاوة", "كويسنجق", "سوران", "مخمور", "جومان", "رواندز", "خبات", "ميركه سور"], "السليمانية": ["السليمانية", "چمچمال", "كلار", "رانية", "دوكان", "پنجوين", "دربنديخان", "ماوت", "سيد صادق", "شاربازير", "قره داغ"], "دهوك": ["دهوك", "زاخو", "سميل", "العمادية", "عقرة", "بردرش"], "حلبجة": ["حلبجة", "خورمال", "سيروان", "بيارة"], "كركوك": ["كركوك", "الحويجة", "داقوق", "دبس"], "ديالى": ["بعقوبة", "المقدادية", "خانقين", "بلدروز", "الخالص", "كفري", "المنصورية"], "الأنبار": ["الرمادي", "الفلوجة", "هيت", "حديثة", "عانة", "راوة", "القائم", "الرطبة", "الخالدية", "الحبانية"], "صلاح الدين": ["تكريت", "سامراء", "بلد", "الدجيل", "بيجي", "الدور", "الشرقاط", "طوزخورماتو", "الإسحاقي", "العلم"], "بابل": ["الحلة", "المحاويل", "المسيب", "الهاشمية", "القاسم", "الإسكندرية"], "كربلاء": ["كربلاء", "الهندية", "عين التمر"], "النجف": ["النجف", "الكوفة", "المناذرة", "المشخاب", "الحيرة"], "واسط": ["الكوت", "الصويرة", "النعمانية", "الحي", "بدرة", "العزيزية", "الزبيدية"], "الديوانية": ["الديوانية", "عفك", "الشامية", "الحمزة", "السنية"], "ميسان": ["العمارة", "المجر الكبير", "قلعة صالح", "علي الغربي", "الميمونة", "الكحلاء"], "ذي قار": ["الناصرية", "الشطرة", "سوق الشيوخ", "الرفاعي", "الجبايش", "النصر", "الإصلاح"], "المثنى": ["السماوة", "الرميثة", "الخضر", "السلمان", "الوركاء"]}, GC = {"بغداد": [33.31, 44.36], "البصرة": [30.51, 47.78], "نينوى": [36.34, 43.13], "أربيل": [36.19, 44.01], "السليمانية": [35.56, 45.44], "دهوك": [36.87, 42.99], "حلبجة": [35.18, 45.99], "كركوك": [35.47, 44.39], "ديالى": [33.75, 44.64], "الأنبار": [33.42, 43.31], "صلاح الدين": [34.61, 43.68], "بابل": [32.48, 44.43], "كربلاء": [32.61, 44.02], "النجف": [31.99, 44.31], "واسط": [32.51, 45.82], "الديوانية": [31.99, 44.93], "ميسان": [31.84, 47.15], "ذي قار": [31.05, 46.26], "المثنى": [31.32, 45.28]};
  var GOVS = Object.keys(IRAQ);
  var $=function(s){return document.querySelector(s)};
  var say=function(m){ (window.showToast||function(x){alert(x)})(m); };
  var C=function(){ return window.CONFIG||{}; };
  var linked=function(){ var c=C(); return !!(c.SUPABASE_URL && c.SUPABASE_KEY); };
  var base=function(){ return C().SUPABASE_URL.replace(/\/$/,''); };
  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  var DEMO = [
    {name:"مكتب دجلة للنقل السريع", phone:"07701112233", whatsapp:"9647701112233",
     city:"بغداد", district:"الكرخ", intercity:true, same_day:true,
     note:"توصيل بين كل المحافظات — استلام من باب المحل"},
    {name:"البريد السريع — بغداد", phone:"07702223344", city:"بغداد", district:"الرصافة",
     intercity:true, same_day:false, note:"طرود ووثائق، تسليم خلال ٢٤-٤٨ ساعة"},
    {name:"مكتب صلاح الدين للتوصيل", phone:"07711234567", whatsapp:"9647711234567",
     city:"صلاح الدين", district:"بلد", intercity:true, same_day:true,
     note:"يغطي بلد والدجيل وسامراء وتكريت"},
    {name:"سريع البصرة", phone:"07709876543", city:"البصرة", district:"البصرة",
     intercity:true, same_day:true, note:"توصيل داخل المحافظة خلال ساعتين"},
    {name:"مكتب زاخو للشحن", phone:"07501112233", city:"دهوك", district:"زاخو",
     intercity:true, same_day:false, note:"شحن بضائع وطرود لكل العراق"}
  ];

  /* ---------- تعبئة القوائم ---------- */
  function fillGov(sel, blank){
    sel.innerHTML = (blank? '<option value="">'+blank+'</option>' : '')
      + GOVS.map(function(g){ return '<option>'+g+'</option>'; }).join('');
  }
  function fillDist(sel, gov){
    var list = IRAQ[gov]||[];
    sel.innerHTML = '<option value="">كل المحافظة</option>'
      + list.map(function(d){ return '<option>'+d+'</option>'; }).join('');
  }
  var fC=$('#fCity'), fD=$('#fDist'), tC=$('#tCity'), tD=$('#tDist'), oC=$('#oCity');
  fillGov(fC,'اختر المحافظة'); fillGov(tC,'اختر المحافظة'); fillGov(oC,'كل العراق');
  fillDist(fD,''); fillDist(tD,'');
  fC.addEventListener('change', function(){ fillDist(fD, fC.value); dist(); });
  tC.addEventListener('change', function(){ fillDist(tD, tC.value); dist(); });

  /* ---------- المسافة بين المحافظتين ---------- */
  function km(a,b){
    var R=6371, p=Math.PI/180;
    var d1=(b[0]-a[0])*p, d2=(b[1]-a[1])*p;
    var x=Math.sin(d1/2)*Math.sin(d1/2)
        + Math.cos(a[0]*p)*Math.cos(b[0]*p)*Math.sin(d2/2)*Math.sin(d2/2);
    return Math.round(R*2*Math.atan2(Math.sqrt(x),Math.sqrt(1-x)));
  }
  function wf(r){
    var w=$('#dWeight').value;
    if(w.indexOf('٥ — ٢٠')>-1) return Number(r.w_mid||1.3);
    if(w.indexOf('٢٠ — ١٠٠')>-1) return Number(r.w_big||1.8);
    if(w.indexOf('أكثر')>-1) return Number(r.w_huge||2.5);
    return Number(r.w_small||1);
  }
  async function dist(){
    var box=$('#distBox'), a=GC[fC.value], b=GC[tC.value];
    var kmBox=$('#dKmWrap');
    if(!a || !b){ box.innerHTML='<b>—</b>اختر نقطة الانطلاق والوصول';
      if(kmBox) kmBox.style.display='none'; return; }
    var R=await window.zfRates();
    if(fC.value === tC.value){
      if(kmBox) kmBox.style.display='';
      var r1=R['delivery:internal'], d1=Number($('#dKm').value)||5;
      box.innerHTML='<b>توصيل داخل '+fC.value+'</b>عادة بنفس اليوم'
        + window.zfPriceBox(r1, d1, {weightFactor:wf(r1), label:'كلفة التوصيل التقريبية'});
      return;
    }
    if(kmBox) kmBox.style.display='none';
    var d=km(a,b), r2=R['delivery:intercity'];
    var t = d<150 ? 'عادة بنفس اليوم أو اليوم التالي'
          : d<400 ? 'عادة خلال ٢٤ ساعة' : 'عادة خلال ٢٤ — ٤٨ ساعة';
    box.innerHTML='<b>~'+d+' كم</b>'+fC.value+' ← '+tC.value+'<br>'+t
      + window.zfPriceBox(r2, d, {weightFactor:wf(r2), label:'كلفة الشحن التقريبية'});
  }
  var wsel=document.getElementById('dWeight');
  if(wsel) wsel.addEventListener('change', dist);

  /* ---------- إرسال الطلب ---------- */
  $('#dSend').addEventListener('click', async function(){
    var btn=this;
    var d={ from_city:fC.value, from_district:fD.value, to_city:tC.value, to_district:tD.value,
            kind:$('#dKind').value, weight:$('#dWeight').value,
            phone:$('#dPhone').value.trim(), note:$('#dNote').value.trim() };
    if(!d.from_city || !d.to_city){ say('اختر من وين وإلى وين'); return; }
    if(!d.phone){ say('اكتب رقم هاتفك حتى نتواصل وياك'); $('#dPhone').focus(); return; }
    if(!linked()){
      say('وصلنا طلبك — راح يتواصل وياك أقرب مكتب');
      $('#dPhone').value=''; $('#dNote').value=''; return;
    }
    btn.disabled=true; btn.textContent='جاري الإرسال...';
    try{
      var r=await fetch(base()+'/rest/v1/delivery_requests',{method:'POST',
        headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+C().SUPABASE_KEY,
          'Content-Type':'application/json', Prefer:'return=minimal'},
        body:JSON.stringify(d)});
      if(!r.ok) throw new Error(r.status);
      say('وصلنا طلبك — راح يتواصل وياك أقرب مكتب');
      $('#dPhone').value=''; $('#dNote').value='';
    }catch(e){ say('ما انرسل الطلب — تأكد من الانترنت'); }
    btn.disabled=false; btn.textContent='أرسل طلب التوصيل';
  });

  /* ---------- مكاتب التوصيل ---------- */
  var cache=null;
  async function couriers(){
    if(cache) return cache;
    if(!linked()) return DEMO;
    var r=await fetch(base()+'/rest/v1/couriers?select=*&active=eq.true&order=featured.desc,name.asc',
      {headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+C().SUPABASE_KEY}});
    if(!r.ok) throw new Error(r.status);
    cache=await r.json(); return cache;
  }
  function courCard(c){
    var acts='';
    if(c.phone) acts+='<a class="call" href="tel:'+esc(c.phone)+'">📞 اتصل</a>';
    if(c.whatsapp) acts+='<a class="wa" href="https://wa.me/'+esc(c.whatsapp)+'" target="_blank" rel="noopener">واتساب</a>';
    var place=[c.district,c.city].filter(Boolean).join(' — ');
    return '<article class="cour'+(c.featured?' featured':'')+'">'
      + (c.featured?'<span class="tag">مميز</span>':'')
      + '<h3>'+esc(c.name)+'</h3>'
      + (place?'<p>📍 '+esc(place)+'</p>':'')
      + (c.note?'<p>'+esc(c.note)+'</p>':'')
      + '<div class="badges">'
      + (c.intercity?'<span class="b ok">بين المحافظات</span>':'<span class="b">داخل المحافظة</span>')
      + (c.same_day?'<span class="b ok">توصيل بنفس اليوم</span>':'')
      + '</div>'
      + (acts?'<div class="acts">'+acts+'</div>':'') + '</article>';
  }
  async function drawCour(){
    var box=$('#courList');
    box.innerHTML='<div class="state"><div class="spin"></div>جاري التحميل</div>';
    try{
      var all=await couriers(), g=oC.value;
      var list = g ? all.filter(function(c){ return c.city===g || c.intercity; }) : all;
      box.innerHTML = list.length ? list.map(courCard).join('')
        : '<div class="state"><b>ماكو مكاتب بهذي المحافظة</b>سجّل مكتبك من "أضف محلك"</div>';
    }catch(e){ box.innerHTML='<div class="state"><b>ما وصلنا للبيانات</b>تأكد من الانترنت</div>'; }
  }
  oC.addEventListener('change', drawCour);
  var dkm=document.getElementById('dKm'); if(dkm) dkm.addEventListener('change', dist);

  /* ---------- التبويبات ---------- */
  document.querySelectorAll('#delScreen .tabs button').forEach(function(b){
    b.addEventListener('click', function(){
      document.querySelectorAll('#delScreen .tabs button').forEach(function(x){ x.classList.remove('on'); });
      b.classList.add('on');
      var req = b.dataset.pane === 'req';
      $('#paneReq').hidden = !req; $('#paneOff').hidden = req;
      if(!req) drawCour();
    });
  });

  /* ---------- الفتح ---------- */
  function openDel(){
    if(window.getGov && window.getGov()){
      fC.value = window.getGov(); fillDist(fD, fC.value); dist();
      oC.value = window.getGov();
    }
    if(window.showScreen) window.showScreen('del');
  }
  window.openDelivery = openDel;
  var card=$('#delCard'); if(card) card.addEventListener('click', openDel);
  document.addEventListener('click', function(e){
    if(e.target.closest('[data-go="del"]')) openDel();
  });
})();
</script>



<script>
/* ============ التسعيرة + لوحة إدارة الأسعار ============ */
(function(){
  "use strict";
  var $=function(s){return document.querySelector(s)};
  var say=function(m){ (window.showToast||function(x){alert(x)})(m); };
  var C=function(){ return window.CONFIG||{}; };
  var linked=function(){ var c=C(); return !!(c.SUPABASE_URL && c.SUPABASE_KEY); };
  var base=function(){ return C().SUPABASE_URL.replace(/\/$/,''); };
  function tok(){ return window.zfToken && window.zfToken(); }
  async function tokFresh(){ return (window.zfFresh ? await window.zfFresh() : tok()); }

  /* الأسعار الافتراضية — تنبدل من لوحة الإدارة */
  var DEF = {
    "taxi:internal":     {base_fare:2000, per_km:1000, min_fare:3000, night_pct:25},
    "taxi:intercity":    {base_fare:5000, per_km:400,  min_fare:15000, night_pct:20},
    "delivery:internal": {base_fare:3000, per_km:500,  min_fare:5000,  night_pct:0,
                          w_small:1, w_mid:1.3, w_big:1.8, w_huge:2.5},
    "delivery:intercity":{base_fare:5000, per_km:250,  min_fare:10000, night_pct:0,
                          w_small:1, w_mid:1.3, w_big:1.8, w_huge:2.5}
  };
  var RATES = null;

  async function rates(){
    if(RATES) return RATES;
    RATES = JSON.parse(JSON.stringify(DEF));
    if(linked()){
      try{
        var r=await fetch(base()+'/rest/v1/pricing?select=*&active=eq.true',
          {headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+C().SUPABASE_KEY}});
        (await r.json()).forEach(function(x){
          RATES[x.service+':'+x.scope] = x;
        });
      }catch(e){}
    }
    return RATES;
  }
  window.zfRates = rates;

  function fmt(n){ return Math.round(n).toLocaleString('en-US'); }

  /* حساب السعر */
  function calc(r, km, wf, night){
    var p = Number(r.base_fare||0) + Number(r.per_km||0) * km;
    if(wf) p *= wf;
    if(p < Number(r.min_fare||0)) p = Number(r.min_fare||0);
    if(night) p *= (1 + Number(r.night_pct||0)/100);
    return Math.round(p/250)*250;
  }
  window.zfCalc = calc;

  function isNight(){ var h=new Date().getHours(); return h>=23 || h<5; }

  window.zfPriceBox = function(r, km, opts){
    opts = opts || {};
    var wf = opts.weightFactor || 0;
    var night = isNight() && Number(r.night_pct||0) > 0;
    var total = calc(r, km, wf, night);
    var lines = '<span>أجرة الانطلاق: ' + fmt(r.base_fare) + ' د.ع</span>'
      + '<span>' + fmt(km) + ' كم × ' + fmt(r.per_km) + ' د.ع = ' + fmt(km*r.per_km) + ' د.ع</span>';
    if(wf && wf !== 1) lines += '<span>زيادة الوزن: ×' + wf + '</span>';
    if(night) lines += '<span>تعرفة ليلية: +' + r.night_pct + '٪</span>';
    if(calc(r,km,wf,false) === Number(r.min_fare) && !night)
      lines += '<span>طُبّقت أقل أجرة (' + fmt(r.min_fare) + ' د.ع)</span>';
    return '<div class="price"><div class="lbl">' + (opts.label||'السعر التقريبي') + '</div>'
      + '<div class="amt">' + fmt(total) + ' <small>دينار</small></div>'
      + '<div class="brk">' + lines + '</div>'
      + '<div class="warn">سعر تقديري — يتأكد مع السواق أو المكتب قبل الانطلاق</div></div>';
  };

  /* ---------------- لوحة إدارة الأسعار ---------------- */
  var isAdmin = false;
  async function checkAdmin(){
    var u = window.zfUser && window.zfUser();
    if(!u || !linked() || !tok()) return false;
    try{
      var r=await fetch(base()+'/rest/v1/admins?select=user_id&user_id=eq.'+u.id,
        {headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+(await tokFresh())}});
      isAdmin = (await r.json()).length > 0;
    }catch(e){ isAdmin=false; }
    var row=$('#adminRow'); if(row) row.style.display = isAdmin ? '' : 'none';
    return isAdmin;
  }
  window.zfCheckAdmin = checkAdmin;
  setTimeout(checkAdmin, 1500);

  var TITLES = {
    "delivery:internal":"🚚 توصيل — داخل المحافظة",
    "delivery:intercity":"🚚 توصيل — بين المحافظات"
  };

  async function openRates(){
    if(window.showScreen) window.showScreen('rate');
    var box=$('#rateBody');
    if(!linked()){
      box.innerHTML='<div class="state"><b>قاعدة البيانات مو مربوطة</b>'
        +'اربط التطبيق بـ Supabase حتى تكدر تحفظ الأسعار</div>'; return;
    }
    if(!(await checkAdmin())){
      box.innerHTML='<div class="state"><b>هذي الشاشة للمدير بس</b>'
        +'سجّل دخول بحساب المدير</div>'; return;
    }
    RATES=null;
    var R=await rates();
    var html='<div class="subline">غيّر الأرقام واضغط حفظ — السعر يتحدث بالتطبيق والموقع فوراً.</div>';
    Object.keys(TITLES).forEach(function(k){
      var r=R[k]||{}, del=k.indexOf('delivery')===0;
      html += '<div class="rateblk" data-key="'+k+'"><h4>'+TITLES[k]+'</h4>'
        + '<div class="two">'
        +   '<div><label>أجرة الانطلاق (د.ع)</label><input type="number" data-f="base_fare" value="'+(r.base_fare||0)+'"></div>'
        +   '<div><label>سعر الكيلو (د.ع)</label><input type="number" data-f="per_km" value="'+(r.per_km||0)+'"></div>'
        +   '<div><label>أقل أجرة (د.ع)</label><input type="number" data-f="min_fare" value="'+(r.min_fare||0)+'"></div>'
        +   '<div><label>زيادة ليلية ٪</label><input type="number" data-f="night_pct" value="'+(r.night_pct||0)+'"></div>'
        + '</div>'
        + (del ? '<div class="two">'
        +   '<div><label>وزن ٥-٢٠ كغم ×</label><input type="number" step="0.1" data-f="w_mid" value="'+(r.w_mid||1.3)+'"></div>'
        +   '<div><label>وزن ٢٠-١٠٠ كغم ×</label><input type="number" step="0.1" data-f="w_big" value="'+(r.w_big||1.8)+'"></div>'
        +   '<div><label>أكثر من ١٠٠ كغم ×</label><input type="number" step="0.1" data-f="w_huge" value="'+(r.w_huge||2.5)+'"></div>'
        + '</div>' : '')
        + '</div>';
    });
    if(window.zfAdPrices) await window.zfAdPrices(true);
    if(window.zfAdRatesHTML) html += window.zfAdRatesHTML();
    html += '<button class="dsend" id="rateSave">حفظ كل الأسعار</button>';
    box.innerHTML=html;
    $('#rateSave').addEventListener('click', async function(){
      var btn=this; btn.disabled=true; btn.textContent='جاري الحفظ...';
      try{
        var rows=[];
        box.querySelectorAll('.rateblk').forEach(function(blk){
          var k=blk.dataset.key.split(':'), o={service:k[0], scope:k[1], active:true};
          blk.querySelectorAll('input').forEach(function(i){ o[i.dataset.f]=Number(i.value)||0; });
          rows.push(o);
        });
        var r=await fetch(base()+'/rest/v1/pricing?on_conflict=service,scope',{method:'POST',
          headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+(await tokFresh()),
            'Content-Type':'application/json', Prefer:'resolution=merge-duplicates,return=minimal'},
          body:JSON.stringify(rows)});
        if(!r.ok) throw new Error(r.status);
        if(window.zfSaveAdRates) await window.zfSaveAdRates(box);
        RATES=null; say('انحفظت الأسعار');
      }catch(e){ say('ما انحفظت — تأكد انك مدير ومربوط بالانترنت'); }
      btn.disabled=false; btn.textContent='حفظ كل الأسعار';
    });
  }
  window.openRates = openRates;
  document.addEventListener('click', function(e){
    if(e.target.closest('[data-go="rate"]')) openRates();
  });
})();
</script>

<script>
/* ============ لوحة المدير + المفضلة + المشاركة ============ */
(function(){
  "use strict";
  var IRAQ = {"بغداد": ["الرصافة", "الكرخ", "الأعظمية", "الكاظمية", "مدينة الصدر", "المدائن", "أبو غريب", "الطارمية", "المحمودية", "التاجي", "النهروان"], "البصرة": ["البصرة", "الزبير", "أبو الخصيب", "شط العرب", "القرنة", "المدينة", "الفاو", "الهارثة"], "نينوى": ["الموصل", "تلعفر", "سنجار", "الحمدانية", "تلكيف", "الشيخان", "البعاج", "الحضر", "مخمور", "حمام العليل"], "أربيل": ["أربيل", "شقلاوة", "كويسنجق", "سوران", "مخمور", "جومان", "رواندز", "خبات", "ميركه سور"], "السليمانية": ["السليمانية", "چمچمال", "كلار", "رانية", "دوكان", "پنجوين", "دربنديخان", "ماوت", "سيد صادق", "شاربازير", "قره داغ"], "دهوك": ["دهوك", "زاخو", "سميل", "العمادية", "عقرة", "بردرش"], "حلبجة": ["حلبجة", "خورمال", "سيروان", "بيارة"], "كركوك": ["كركوك", "الحويجة", "داقوق", "دبس"], "ديالى": ["بعقوبة", "المقدادية", "خانقين", "بلدروز", "الخالص", "كفري", "المنصورية"], "الأنبار": ["الرمادي", "الفلوجة", "هيت", "حديثة", "عانة", "راوة", "القائم", "الرطبة", "الخالدية", "الحبانية"], "صلاح الدين": ["تكريت", "سامراء", "بلد", "الدجيل", "بيجي", "الدور", "الشرقاط", "طوزخورماتو", "الإسحاقي", "العلم"], "بابل": ["الحلة", "المحاويل", "المسيب", "الهاشمية", "القاسم", "الإسكندرية"], "كربلاء": ["كربلاء", "الهندية", "عين التمر"], "النجف": ["النجف", "الكوفة", "المناذرة", "المشخاب", "الحيرة"], "واسط": ["الكوت", "الصويرة", "النعمانية", "الحي", "بدرة", "العزيزية", "الزبيدية"], "الديوانية": ["الديوانية", "عفك", "الشامية", "الحمزة", "السنية"], "ميسان": ["العمارة", "المجر الكبير", "قلعة صالح", "علي الغربي", "الميمونة", "الكحلاء"], "ذي قار": ["الناصرية", "الشطرة", "سوق الشيوخ", "الرفاعي", "الجبايش", "النصر", "الإصلاح"], "المثنى": ["السماوة", "الرميثة", "الخضر", "السلمان", "الوركاء"]}, CATS = ["المطاعم", "الفنادق", "السوق", "المستشفيات والعيادات", "الصيدليات", "الخدمات", "سيارتي تعطلت", "الوقود", "الطاقة الشمسية", "الإيجارات والعقارات", "الوظائف", "الصالات الرياضية", "التعليم", "الزراعة"];
  var GOVS = Object.keys(IRAQ);
  var $ = function(s){ return document.querySelector(s); };
  var say = function(m){ (window.showToast||function(x){alert(x)})(m); };
  var C = function(){ return window.CONFIG||{}; };
  var linked = function(){ var c=C(); return !!(c.SUPABASE_URL && c.SUPABASE_KEY); };
  var base = function(){ return C().SUPABASE_URL.replace(/\/$/,''); };
  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  /* ---------- الجلسة ----------
     تبقى بالذاكرة. لما تنشر الموقع تكدر تخليها تتذكرك:
     بدّل السطرين تحت بـ localStorage.setItem / getItem
  -------------------------------------------------------- */
  var TOKEN = null, USER = null, IS_ADMIN = false, REFRESH = null, EXPAT = 0;

  /* نحفظ الجلسة حتى تبقى بعد ما يسكر التطبيق */
  function saveSess(){
    try{
      if(TOKEN) localStorage.setItem('zf_sess', JSON.stringify(
        {t:TOKEN, r:REFRESH, e:EXPAT, u:USER}));
      else localStorage.removeItem('zf_sess');
    }catch(e){}
  }
  function loadSess(){
    try{
      var d = JSON.parse(localStorage.getItem('zf_sess')||'null');
      if(d && d.t){ TOKEN=d.t; REFRESH=d.r||null; EXPAT=d.e||0; USER=d.u||null; }
    }catch(e){}
  }
  function setSess(d){
    TOKEN   = d.access_token;
    REFRESH = d.refresh_token || REFRESH;
    USER    = d.user || USER;
    EXPAT   = Date.now() + ((d.expires_in || 3600) * 1000);
    saveSess();
  }

  /* التوكن يعيش ساعة بس — نجدده قبل ما ينتهي */
  var renewing = null;
  async function renew(){
    if(!REFRESH) return false;
    if(renewing) return renewing;
    renewing = (async function(){
      try{
        var r = await fetch(base()+'/auth/v1/token?grant_type=refresh_token', {
          method:'POST',
          headers:{apikey:C().SUPABASE_KEY, 'Content-Type':'application/json'},
          body: JSON.stringify({refresh_token: REFRESH})
        });
        var d = await r.json();
        if(!r.ok || !d.access_token){ return false; }
        setSess(d); return true;
      }catch(e){ return false; }
      finally{ renewing = null; }
    })();
    return renewing;
  }

  /* أي طلب يمر من هنا يضمن توكن صالح */
  async function fresh(){
    if(!TOKEN) return null;
    if(EXPAT && Date.now() > EXPAT - 60000) await renew();
    return TOKEN;
  }

  loadSess();
  window.zfUser    = function(){ return USER; };
  window.zfToken   = function(){ return TOKEN; };
  window.zfFresh   = fresh;
  window.zfRenew   = renew;

  async function login(email, pass){
    var r = await fetch(base()+'/auth/v1/token?grant_type=password', {
      method:'POST',
      headers:{apikey:C().SUPABASE_KEY, 'Content-Type':'application/json'},
      body: JSON.stringify({email:email, password:pass})
    });
    var d = await r.json();
    if(!r.ok || !d.access_token) throw new Error(d.error_description || d.msg || 'فشل الدخول');
    setSess(d);
    return d;
  }
  function logout(){ TOKEN=null; USER=null; IS_ADMIN=false; REFRESH=null; EXPAT=0; try{localStorage.removeItem('zf_adm');}catch(e){} saveSess(); }

  /* ============================================================
     فحص المدير — استعلام مباشر من السيرفر كل مرة (بدون كاش)
     الخطوات: (1) نجدّد التوكن  (2) نجيب المستخدم الحقيقي من السيرفر
              (3) نستعلم مباشرة عن جدول admins بالـ id الحقيقي
     ما نعتبرك مدير إلا إذا رجع السيرفر Success وأكّد ذلك الآن.
  ============================================================ */
  async function checkAdmin(){
    IS_ADMIN = false;
    try{
      await fresh();                 // نضمن توكن صالح (يجدده لو انتهى)
      if(!TOKEN){ return false; }

      // (2) نجيب المستخدم الحقيقي الحالي من السيرفر — نتجاوز أي كائن مخزّن
      var uHeaders = {apikey:C().SUPABASE_KEY, Authorization:'Bearer '+TOKEN};
      var ur = await fetch(base()+'/auth/v1/user', {headers:uHeaders});
      if(ur.status === 401){
        if(!(await renew())) return false;
        uHeaders.Authorization = 'Bearer '+TOKEN;
        ur = await fetch(base()+'/auth/v1/user', {headers:uHeaders});
      }
      if(!ur.ok) return false;
      var realUser = await ur.json();
      if(!realUser || !realUser.id) return false;
      USER = realUser;               // نحدّث المستخدم بالحقيقي من السيرفر

      // (3) استعلام مباشر عن صلاحية المدير بالـ id الحقيقي
      var r = await fetch(base()+'/rest/v1/admins?select=user_id&user_id=eq.'+realUser.id, {headers:uHeaders});
      if(r.status === 401){
        if(!(await renew())) return false;
        uHeaders.Authorization = 'Bearer '+TOKEN;
        r = await fetch(base()+'/rest/v1/admins?select=user_id&user_id=eq.'+realUser.id, {headers:uHeaders});
      }
      if(!r.ok) return false;        // ما نأكّد إلا مع Success
      var rows = await r.json();
      IS_ADMIN = Array.isArray(rows) && rows.length > 0;
    }catch(e){ IS_ADMIN = false; }
    var row=$('#adminRow'); if(row) row.style.display = IS_ADMIN ? '' : 'none';
    return IS_ADMIN;
  }
  window.zfCheckAdmin = checkAdmin;

  function H(auth){
    var h = {apikey:C().SUPABASE_KEY, 'Content-Type':'application/json'};
    h.Authorization = 'Bearer ' + (auth && TOKEN ? TOKEN : C().SUPABASE_KEY);
    return h;
  }

  /* ---------- المفضلة (بالذاكرة) ---------- */
  var FAV = {};
  try{ FAV = JSON.parse(localStorage.getItem('zf_fav') || '{}') || {}; }catch(e){ FAV = {}; }
  function saveFav(){ try{ localStorage.setItem('zf_fav', JSON.stringify(FAV)); }catch(e){} }
  window.zfMarks = function(){
    document.querySelectorAll('.fav').forEach(function(b){
      if(b.dataset.fid) b.classList.toggle('on', !!FAV[b.dataset.fid]); });
  };
  document.addEventListener('click', function(e){
    var b = e.target.closest('.fav'); if(!b || !b.dataset.fid) return;
    e.stopPropagation();
    var id = b.dataset.fid;
    if(FAV[id]){ delete FAV[id]; b.classList.remove('on'); say('انشال من المفضلة'); }
    else { FAV[id] = b.closest('[data-bid]') ? b.closest('[data-bid]').outerHTML : '';
           b.classList.add('on'); say('انحفظ بالمفضلة'); }
    saveFav();
    if(location.hash.indexOf(encodeURIComponent('المفضلة')) > -1) window.openFav();
  });
  window.openFav = function(){
    var body=$('#favBody'), cnt=$('#favCount');
    if(window.showScreen) window.showScreen('fav');
    var ids = Object.keys(FAV);
    var extra = (window.getFavorites ? window.getFavorites() : []);
    var total = ids.length + extra.length;
    cnt.textContent = '';

    var html = '';
    if(ids.length) html += ids.map(function(i){ return FAV[i]; }).join('');
    if(extra.length){
      html += extra.map(function(it){
        var id  = String(it.id || it.title || it.name || '');
        var ttl = it.title || it.name || 'بدون عنوان';
        var price = it.price || it.subtitle || '';
        var loc = [it.district, it.city].filter(Boolean).join(' - ');
        var body = it.body || '';
        var tel = it.phone || '';
        var pic = it.image_url || '';
        var safeIdJs = id.replace(/'/g,"\\'");
        return '<article class="favcard">'
          + (pic ? '<img class="favimg" src="'+pic+'" alt="" loading="lazy" onerror="this.style.display=\'none\'">' : '')
          + '<div class="favinfo">'
          +   '<h3>'+ttl+'</h3>'
          +   (price ? '<div class="favprice">'+price+'</div>' : '')
          +   (loc ? '<div class="favloc">📍 '+loc+'</div>' : '')
          +   (body ? '<p class="favdesc">'+body+'</p>' : '')
          +   '<div class="favacts">'
          +     (tel ? '<a class="call" href="tel:'+tel+'">📞 اتصال</a>' : '')
          +     '<button type="button" class="favdel" onclick="window.removeFromFav(\''+safeIdJs+'\')">🗑️ إزالة</button>'
          +   '</div>'
          + '</div>'
          + '</article>';
      }).join('');
    }

    body.innerHTML = total
      ? '<div style="padding:12px 14px 28px">' + html + '</div>'
      : '<div class="state"><b>ماكو محلات محفوظة</b>اضغط على القلب بأي محل حتى يتحفظ</div>';
    window.zfMarks();
  };
  document.addEventListener('click', function(e){
    if(e.target.closest('[data-go="fav"]')) window.openFav();
  });
  window.addEventListener('hashchange', function(){
    var k = decodeURIComponent(location.hash.replace(/^#\/?/, ''));
    if(k === 'المفضلة') window.openFav();
  });

  /* ---------- المشاركة ---------- */
  function shareText(name, sub, phone){
    var t = '📍 ' + name + (sub ? '\n' + sub : '') + (phone ? '\n📞 ' + phone : '')
          + '\n\nلگيته بتطبيق «من زاخو للفاو» — دليل العراق\n' + location.origin + location.pathname;
    return t;
  }
  async function doShare(txt){
    try{
      if(navigator.share) await navigator.share({text:txt});
      else if(navigator.clipboard){ await navigator.clipboard.writeText(txt); say('انتسخ — الصقه وين ما تريد'); }
      else say('انسخ الرابط وشاركه');
    }catch(e){}
  }
  window.zfShare = doShare;
  document.addEventListener('click', function(e){
    var b = e.target.closest('.shr'); if(!b) return;
    e.stopPropagation();
    doShare(shareText(b.dataset.sname, b.dataset.ssub, b.dataset.sphone));
  });
  var sb = $('#shareBtn');
  if(sb) sb.addEventListener('click', function(){
    doShare('تطبيق «من زاخو للفاو» — دليل العراق للمحلات والخدمات\n'
      + location.origin + location.pathname);
  });

  /* ==================== لوحة المدير ==================== */
  var TAB = 'biz';

  function loginForm(msg){
    return '<div class="login"><div class="lk">🔐</div>'
      + '<h3>لوحة المدير</h3>'
      + '<p>هذي الشاشة إلك انت بس.<br>سجّل دخول بحسابك حتى تدير الدليل.</p>'
      + (msg ? '<p style="color:#E4635B">'+esc(msg)+'</p>' : '')
      + '<label for="admEmail">الإيميل</label>'
      + '<input id="admEmail" type="email" inputmode="email" autocomplete="username">'
      + '<label for="admPass">كلمة السر</label>'
      + '<input id="admPass" type="password" autocomplete="current-password">'
      + '<button class="admbtn" id="admGo">دخول</button></div>';
  }

  function tabs(){
    var T = [['biz','المحلات'],['mkt','السوق'],['ads','الإعلانات'],['req','طلبات الإدراج'],
             ['del','طلبات التوصيل'],['set','الإعدادات']];
    return '<div class="admtabs">' + T.map(function(t){
      return '<button data-tab="'+t[0]+'"'+(TAB===t[0]?' class="on"':'')+'>'+t[1]+'</button>';
    }).join('') + '</div>';
  }

  async function get(path){
    var r = await fetch(base()+'/rest/v1/'+path, {headers:H(true)});
    if(!r.ok) throw new Error(r.status);
    return await r.json();
  }

  /* ---- المحلات ---- */
  async function paneBiz(){
    var rows = await get('businesses?select=*&order=id.desc');
    /* المحلات المعلّقة (بانتظار الموافقة) تطلع أول */
    rows.sort(function(a,b){
      var pa = (a.active===false)?0:1, pb=(b.active===false)?0:1;
      return pa-pb;
    });
    var waiting = rows.filter(function(b){ return b.active===false; }).length;
    var html = '<div class="admhead"><h4>'+rows.length+' محل'+(waiting?' • '+waiting+' بانتظار الموافقة':'')+'</h4>'
             + '<button id="addBiz">+ أضف محل</button></div>';
    if(!rows.length) html += '<div class="state"><b>ماكو محلات بعد</b>اضغط "أضف محل" وابدي</div>';
    rows.forEach(function(b){
      var live = b.active !== false && (b.status||'منشور')==='منشور';
      html += '<article class="arow'+(live?'':' off')+'">'
        + '<span class="ai"><b>'+esc(b.name)
        +   (b.featured?' <span class="tag2">مميز</span>':'')
        +   (live?'':' <span class="tag2" style="background:#E0A32A;color:#3A2200">بانتظار الموافقة</span>')+'</b>'
        + '<small>'+esc(b.category||'')+' • '+esc([b.district,b.city].filter(Boolean).join(' — '))+'</small>'
        + '<small>'+esc(b.phone||'بلا رقم')+'</small></span>'
        + '<span class="ax">'
        +   (live ? '' : '<button data-tog="'+b.id+'" title="وافق وانشر" style="background:rgba(43,182,115,.15);border-color:rgba(43,182,115,.4);color:#2BB673">✓ وافق</button>')
        +   '<button data-edit="'+b.id+'" title="تعديل">✏️</button>'
        +   (live ? '<button data-tog="'+b.id+'" title="إخفاء">👁️</button>' : '')
        +   '<button data-del="'+b.id+'" title="حذف">🗑️</button>'
        + '</span></article>';
    });
    return {html:html, rows:rows};
  }

  function bizForm(b){
    b = b || {};
    var opt = function(list, val){ return list.map(function(x){
      return '<option'+(x===val?' selected':'')+'>'+x+'</option>'; }).join(''); };
    return '<div class="admhead"><h4>'+(b.id?'تعديل محل':'محل جديد')+'</h4>'
      + '<button class="ghost" id="bizBack" style="background:var(--surface-2);color:var(--text)">رجوع</button></div>'
      + '<label>اسم المحل</label><input id="bName" value="'+esc(b.name)+'">'
      + '<label>القسم</label><select id="bCat"><option value="">اختر</option>'+opt(CATS,b.category)+'</select>'
      + '<label>وصف قصير</label><input id="bSub" value="'+esc(b.subtitle)+'" placeholder="مثلاً: مشاوي وكباب">'
      + '<div class="two2">'
      +   '<div><label>الهاتف</label><input id="bPhone" inputmode="tel" value="'+esc(b.phone)+'" placeholder="07XXXXXXXXX"></div>'
      +   '<div><label>واتساب</label><input id="bWa" inputmode="tel" value="'+esc(b.whatsapp)+'" placeholder="9647XXXXXXXXX"></div>'
      + '</div>'
      + '<div class="two2">'
      +   '<div><label>المحافظة</label><select id="bCity"><option value="">اختر</option>'+opt(GOVS,b.city)+'</select></div>'
      +   '<div><label>القضاء</label><select id="bDist"></select></div>'
      + '</div>'
      + '<label>العنوان</label><input id="bAddr" value="'+esc(b.address)+'">'
      + '<label>أوقات الدوام</label><input id="bHours" value="'+esc(b.hours)+'" placeholder="٩ صباحاً — ١١ ليلاً">'
      + (window.zfUploadField ? window.zfUploadField('bImg', b.image_url, 'صورة المحل (اختياري)')
          : '<label>رابط صورة</label><input id="bImg" value="'+esc(b.image_url)+'">')
      + '<label class="chk"><input type="checkbox" id="bFeat"'+(b.featured?' checked':'')+'> محل مميز (يطلع أول القسم)</label>'
      + '<label class="chk"><input type="checkbox" id="bAct"'+(b.active===false?'':' checked')+'> ظاهر للناس</label>'
      + '<button class="admbtn" id="bizSave">'+(b.id?'حفظ التعديلات':'أضف المحل')+'</button>'
      + (b.id?'<button class="admbtn danger" id="bizDel" style="margin-top:9px">حذف المحل</button>':'');
  }

  function fillDist(gov, val){
    var d = $('#bDist'); if(!d) return;
    d.innerHTML = '<option value="">كل المحافظة</option>'
      + (IRAQ[gov]||[]).map(function(x){
          return '<option'+(x===val?' selected':'')+'>'+x+'</option>'; }).join('');
  }

  function wireBizForm(b){
    b = b || {};
    fillDist(b.city, b.district);
    var cs=$('#bCity'); if(cs) cs.addEventListener('change', function(){ fillDist(cs.value); });
    $('#bizBack').addEventListener('click', render);
    var del=$('#bizDel');
    if(del) del.addEventListener('click', async function(){
      if(!confirm('تحذف "'+b.name+'" نهائياً؟')) return;
      try{
        var r=await fetch(base()+'/rest/v1/businesses?id=eq.'+b.id,{method:'DELETE',headers:H(true)});
        if(!r.ok) throw 0;
        say('انحذف المحل'); render();
      }catch(e){ say('ما انحذف — تأكد من الانترنت'); }
    });
    $('#bizSave').addEventListener('click', async function(){
      var btn=this;
      var d = { name:$('#bName').value.trim(), category:$('#bCat').value,
                subtitle:$('#bSub').value.trim()||null, phone:$('#bPhone').value.trim()||null,
                whatsapp:$('#bWa').value.trim()||null, city:$('#bCity').value||null,
                district:$('#bDist').value||null, address:$('#bAddr').value.trim()||null,
                hours:$('#bHours').value.trim()||null, image_url:$('#bImg').value.trim()||null,
                featured:$('#bFeat').checked, active:$('#bAct').checked, status:'منشور' };
      if(!d.name || !d.category){ say('اكتب الاسم واختر القسم'); return; }
      btn.disabled=true; btn.textContent='جاري الحفظ...';
      try{
        var r;
        if(b.id) r = await fetch(base()+'/rest/v1/businesses?id=eq.'+b.id,
              {method:'PATCH', headers:Object.assign(H(true),{Prefer:'return=minimal'}), body:JSON.stringify(d)});
        else     r = await fetch(base()+'/rest/v1/businesses',
              {method:'POST', headers:Object.assign(H(true),{Prefer:'return=minimal'}), body:JSON.stringify(d)});
        if(!r.ok) throw new Error(r.status);
        say(b.id?'انحفظت التعديلات':'انضاف المحل'); render();
      }catch(e){ say('ما انحفظ — تأكد انك مدير ومربوط بالانترنت'); }
      btn.disabled=false; btn.textContent = b.id?'حفظ التعديلات':'أضف المحل';
    });
  }

  /* ---- الإعلانات ---- */
  async function paneAds(){
    var rows = await get('ads?select=*&order=id.desc');
    var html = '<div class="admhead"><h4>'+rows.length+' إعلان</h4>'
             + '<button id="addAd">+ أضف إعلان</button></div>';
    if(!rows.length) html += '<div class="state"><b>ماكو إعلانات</b>اضغط "أضف إعلان"</div>';
    rows.forEach(function(a){
      var live = a.active !== false;
      html += '<article class="arow'+(live?'':' off')+'">'
        + '<span class="ai"><b>'+esc(a.title)+(live?'':' <span class="tag2" style="background:#8892a0;color:#fff">متوقف</span>')+'</b>'
        + '<small>'+esc([a.district,a.city].filter(Boolean).join(' — ')||'كل العراق')+'</small>'
        + '<small>'+(a.ends_at?'ينتهي '+esc(a.ends_at):'بلا تاريخ انتهاء')+'</small></span>'
        + '<span class="ax">'
        + '<button data-atog="'+a.id+'" data-live="'+(live?'1':'0')+'" title="'+(live?'إيقاف':'تشغيل')+'" style="'+(live?'border-color:rgba(226,150,20,.5);color:#E29614':'border-color:rgba(43,182,115,.5);color:#2BB673')+'">'+(live?'⏸️':'▶️')+'</button>'
        + '<button data-adel="'+a.id+'" title="حذف">🗑️</button></span></article>';
    });
    return {html:html, rows:rows};
  }

  function adForm(){
    var opt=function(l){ return l.map(function(x){ return '<option>'+x+'</option>'; }).join(''); };
    return '<div class="admhead"><h4>إعلان جديد</h4>'
      + '<button class="ghost" id="adBack" style="background:var(--surface-2);color:var(--text)">رجوع</button></div>'
      + '<label>عنوان الإعلان</label><input id="aTitle">'
      + '<label>النص</label><textarea id="aBody"></textarea>'
      + '<label>هاتف المعلن</label><input id="aPhone" inputmode="tel" placeholder="07XXXXXXXXX">'
      + '<div class="two2">'
      +   '<div><label>المحافظة</label><select id="aCity"><option value="">كل العراق</option>'+opt(GOVS)+'</select></div>'
      +   '<div><label>القضاء</label><select id="aDist"><option value="">كل المحافظة</option></select></div>'
      + '</div>'
      + '<label>تاريخ الانتهاء</label><input id="aEnds" type="date">'
      + '<label>الأولوية (رقم أكبر = يطلع أول)</label><input id="aPri" type="number" value="5">'
      + '<label>لون الشريط</label>'
      + '<div class="tkcolors" id="aColorRow">'
      +   '<button type="button" class="tkc on" data-c="" style="background:linear-gradient(90deg,#7A1FA2,#C2185B,#E29614,#1F9E6E,#1565C0)"></button>'
      +   '<button type="button" class="tkc" data-c="#1F9E6E" style="background:#1F9E6E"></button>'
      +   '<button type="button" class="tkc" data-c="#C2185B" style="background:#C2185B"></button>'
      +   '<button type="button" class="tkc" data-c="#1565C0" style="background:#1565C0"></button>'
      +   '<button type="button" class="tkc" data-c="#E29614" style="background:#E29614"></button>'
      +   '<button type="button" class="tkc" data-c="#7A1FA2" style="background:#7A1FA2"></button>'
      +   '<button type="button" class="tkc" data-c="#B71C1C" style="background:#B71C1C"></button>'
      + '</div>'
      + '<input type="hidden" id="aColor" value="">'
      + '<button class="admbtn" id="adSave">أضف الإعلان</button>';
  }

  function wireAdForm(){
    var cr=$('#aColorRow');
    if(cr) cr.querySelectorAll('.tkc').forEach(function(b){
      b.addEventListener('click', function(){
        cr.querySelectorAll('.tkc').forEach(function(x){ x.classList.remove('on'); });
        b.classList.add('on'); $('#aColor').value = b.dataset.c || '';
      });
    });
    var cs=$('#aCity');
    cs.addEventListener('change', function(){
      $('#aDist').innerHTML = '<option value="">كل المحافظة</option>'
        + (IRAQ[cs.value]||[]).map(function(x){ return '<option>'+x+'</option>'; }).join('');
    });
    $('#adBack').addEventListener('click', render);
    $('#adSave').addEventListener('click', async function(){
      var btn=this;
      var d = { title:$('#aTitle').value.trim(), body:$('#aBody').value.trim()||null,
                phone:$('#aPhone').value.trim()||null, city:$('#aCity').value||null,
                district:$('#aDist').value||null, ends_at:$('#aEnds').value||null,
                priority:Number($('#aPri').value)||0, color:($('#aColor')?$('#aColor').value:''), active:true };
      if(!d.title){ say('اكتب عنوان الإعلان'); return; }
      btn.disabled=true; btn.textContent='جاري الحفظ...';
      try{
        var r = await fetch(base()+'/rest/v1/ads',
          {method:'POST', headers:Object.assign(H(true),{Prefer:'return=minimal'}), body:JSON.stringify(d)});
        if(!r.ok) throw 0;
        /* دزّ إشعار رنّة لكل المستخدمين (لو دالة السيرفر منشورة) */
        if(window.zfPush) window.zfPush(d.title, d.body || 'عرض جديد بالتطبيق');
        say('انضاف الإعلان — وانرسل إشعار'); render();
      }catch(e){ say('ما انحفظ'); }
      btn.disabled=false; btn.textContent='أضف الإعلان';
    });
  }

  /* ---- الطلبات ---- */
  async function paneReq(){
    var rows = await get('ad_requests?select=*&order=id.desc');
    var jadid = rows.filter(function(q){ return (q.status||'جديد')==='جديد'; });
    var html = '<div class="admhead"><h4>'+jadid.length+' طلب جديد'
             + (rows.length>jadid.length ? ' • '+(rows.length-jadid.length)+' مؤرشف' : '')
             + '</h4></div>';
    if(!rows.length) html += '<div class="state"><b>ماكو طلبات</b>الطلبات تجي من زر "أرسل طلب إدراج"</div>';
    rows.forEach(function(q){
      var st = q.status||'جديد';
      var done = st !== 'جديد';
      var badge = st==='تمت الموافقة' ? '<span class="tag2" style="background:#2BB673;color:#fff">معتمد</span>'
                : st==='مرفوض' ? '<span class="tag2" style="background:#E4635B;color:#fff">مرفوض</span>' : '';
      html += '<article class="arow'+(done?' off':'')+'">'
        + '<span class="ai"><b>'+esc(q.name)+' '+badge+'</b>'
        + '<small>'+esc(q.category||'بلا قسم')+' • '+esc(q.phone||'بلا رقم')+'</small>'
        + (q.note?'<small>'+esc(q.note)+'</small>':'') + '</span>'
        + '<span class="ax">'
        + (q.phone?'<a href="tel:'+esc(q.phone)+'" title="اتصل" style="width:34px;height:34px;border-radius:10px;border:1px solid var(--line);background:var(--surface-2);display:grid;place-items:center;text-decoration:none">📞</a>':'')
        + (done ? '' :
            '<button data-ok="'+q.id+'" title="اعتمد وحوّله لمحل" style="border-color:rgba(43,182,115,.5);color:#2BB673">✓</button>'
          + '<button data-no="'+q.id+'" title="ارفض" style="border-color:rgba(228,99,91,.5);color:#E4635B">✕</button>')
        + '<button data-rdel="'+q.id+'" title="حذف الطلب">🗑️</button>'
        + '</span></article>';
    });
    return {html:html, rows:rows};
  }

  /* تحويل الطلب لمحل */
  function reqToBiz(q){
    var city = null, district = null, note = q.note || '';
    var m = note.match(/المحافظة:\s*([^\n—]+)/);
    if(m){ city = m[1].trim(); note = note.replace(m[0],'').replace(/—\s*$/,'').trim(); }
    if(city){
      var ds = IRAQ[city] || [];
      for(var i=0;i<ds.length;i++){ if(note.indexOf(ds[i]) > -1){ district = ds[i]; break; } }
    }
    return { name:q.name, category:q.category||null, subtitle:note||null,
             phone:q.phone||null, city:city, district:district,
             active:true, status:'منشور', featured:false };
  }

  async function paneDel(){
    var rows = await get('delivery_requests?select=*&order=id.desc&limit=50');
    var html = '<div class="admhead"><h4>'+rows.length+' طلب توصيل</h4></div>';
    if(!rows.length) html += '<div class="state"><b>ماكو طلبات توصيل</b></div>';
    rows.forEach(function(q){
      html += '<article class="arow"><span class="ai">'
        + '<b>'+esc(q.from_city)+' ← '+esc(q.to_city)+'</b>'
        + '<small>'+esc(q.kind||'')+' • '+esc(q.weight||'')+'</small>'
        + '<small>'+esc(q.phone||'')+' • '+esc(q.status||'جديد')+'</small></span>'
        + '<span class="ax">'
        + (q.phone?'<a href="tel:'+esc(q.phone)+'" style="width:34px;height:34px;border-radius:10px;border:1px solid var(--line);background:var(--surface-2);display:grid;place-items:center;text-decoration:none">📞</a>':'')
        + '</span></article>';
    });
    return {html:html};
  }

  function paneSet(){
    return '<div class="admhead"><h4>الإعدادات</h4></div>'
      + '<button class="admbtn ghost" data-go="rate" style="margin-bottom:10px">💰 إدارة أسعار التوصيل</button>'
      + '<div class="subline">تدخل بحساب: <b>'+esc(USER && USER.email)+'</b></div>'
      + '<button class="admbtn danger" id="admOut" style="margin-top:10px">تسجيل الخروج</button>';
  }

  /* ---- السوق: موافقة ورفض ---- */
  async function paneMkt(){
    var rows = await get('market_items?select=*&order=created_at.desc&limit=200');
    var wait = rows.filter(function(x){ return x.status==='بالانتظار'; });
    var html = '<div class="admhead"><h4>'+wait.length+' إعلان ينتظر الموافقة</h4></div>';
    if(!rows.length) html += '<div class="state"><b>ماكو إعلانات بالسوق بعد</b></div>';
    rows.forEach(function(x){
      var ok = x.status==='معتمد';
      var place = [x.district, x.city].filter(Boolean).join(' — ');
      html += '<article class="arow'+(ok?'':' off')+'">'
        + '<span class="ai"><b>'+esc(x.title)+' <span class="tag2">'+esc(x.kind||'بيع')+'</span></b>'
        + '<small>'+esc(x.category||'')+(place?' • '+esc(place):'')+'</small>'
        + '<small>'+esc(x.price||'بلا سعر')+' • '+esc(x.phone||x.whatsapp||'بلا رقم')
        + ' • '+esc(x.status)+'</small></span>'
        + '<span class="ax">'
        +   '<button data-mok="'+x.id+'" title="اعتماد">✅</button>'
        +   '<button data-mno="'+x.id+'" title="رفض">⛔</button>'
        +   '<button data-mdel="'+x.id+'" title="حذف">🗑️</button>'
        + '</span></article>';
    });
    return {html:html, rows:rows};
  }

  async function mktSet(id, status){
    var r = await fetch(base()+'/rest/v1/market_items?id=eq.'+id, {method:'PATCH',
      headers:H(true), body: JSON.stringify({status:status})});
    if(!r.ok) throw new Error(r.status);
  }

  /* ---- الرسم ---- */
  async function render(){
    var box = $('#admBody'), cnt = $('#admCount');
    if(!linked()){
      box.innerHTML = '<div class="state"><b>قاعدة البيانات مو مربوطة</b>اربط التطبيق بـ Supabase</div>';
      return;
    }
    if(!TOKEN){ box.innerHTML = loginForm(); wireLogin(); cnt.textContent=''; return; }

    /* مؤشر تحميل أثناء التحقق المباشر من السيرفر */
    box.innerHTML = '<div class="state"><div class="spin"></div>جاري التحقق من صلاحية المدير...</div>';
    cnt.textContent = '';

    /* فحص مباشر (fresh) من السيرفر — ننتظر النتيجة قبل ما نقرر */
    var isAdmin = await checkAdmin();

    if(!isAdmin){
      box.innerHTML = '<div class="state"><b>هذا الحساب مو مدير</b>'
        + 'تواصل مع المطوّر حتى يضيفك<br><br>'
        + '<button class="admbtn ghost" id="admOut2">خروج</button></div>';
      var o2=$('#admOut2'); if(o2) o2.addEventListener('click', function(){ logout(); render(); });
      return;
    }
    cnt.textContent = 'مدير';
    box.innerHTML = tabs() + '<div class="state"><div class="spin"></div>جاري التحميل</div>';
    wireTabs();
    try{
      var res;
      if(TAB==='biz') res = await paneBiz();
      else if(TAB==='mkt') res = await paneMkt();
      else if(TAB==='ads') res = await paneAds();
      else if(TAB==='req') res = await paneReq();
      else if(TAB==='del') res = await paneDel();
      else res = {html:paneSet()};
      box.innerHTML = tabs() + res.html;
      wireTabs();
      wirePane(res.rows||[]);
    }catch(e){
      box.innerHTML = tabs() + '<div class="state"><b>ما وصلنا للبيانات</b>تأكد من الانترنت</div>';
      wireTabs();
    }
  }

  function wireTabs(){
    document.querySelectorAll('#admBody .admtabs button').forEach(function(b){
      b.addEventListener('click', function(){ TAB = b.dataset.tab; render(); });
    });
  }

  function wirePane(rows){
    var box = $('#admBody');
    var add = $('#addBiz');
    if(add) add.addEventListener('click', function(){
      box.innerHTML = bizForm(); wireBizForm();
    });
    var addA = $('#addAd');
    if(addA) addA.addEventListener('click', function(){
      box.innerHTML = adForm(); wireAdForm();
    });
    var out = $('#admOut');
    if(out) out.addEventListener('click', function(){ logout(); say('طلعت من حسابك'); render(); });

    [['data-mok','معتمد','انعتمد الإعلان'],['data-mno','مرفوض','انرفض الإعلان']].forEach(function(a){
      box.querySelectorAll('['+a[0]+']').forEach(function(btn){
        btn.addEventListener('click', async function(){
          btn.disabled = true;
          try{ await mktSet(btn.getAttribute(a[0]), a[1]); say(a[2]); render(); }
          catch(e){ say('ما تم — تأكد انك مدير'); btn.disabled = false; }
        });
      });
    });
    box.querySelectorAll('[data-mdel]').forEach(function(btn){
      btn.addEventListener('click', async function(){
        if(!confirm('تحذف هذا الإعلان نهائياً؟')) return;
        btn.disabled = true;
        try{
          var r = await fetch(base()+'/rest/v1/market_items?id=eq.'+btn.getAttribute('data-mdel'),
            {method:'DELETE', headers:H(true)});
          if(!r.ok) throw new Error(r.status);
          say('انحذف'); render();
        }catch(e){ say('ما انحذف'); btn.disabled = false; }
      });
    });

    box.querySelectorAll('[data-edit]').forEach(function(btn){
      btn.addEventListener('click', function(){
        var b = rows.filter(function(x){ return String(x.id)===btn.dataset.edit; })[0];
        box.innerHTML = bizForm(b); wireBizForm(b);
      });
    });
    box.querySelectorAll('[data-tog]').forEach(function(btn){
      btn.addEventListener('click', async function(){
        var b = rows.filter(function(x){ return String(x.id)===btn.dataset.tog; })[0];
        var isLive = b.active !== false && (b.status||'منشور')==='منشور';
        /* وافق = نفعّل وننشر / إخفاء = نطفّي */
        var body = isLive ? {active:false} : {active:true, status:'منشور'};
        try{
          var r = await fetch(base()+'/rest/v1/businesses?id=eq.'+b.id, {method:'PATCH',
            headers:Object.assign(H(true),{Prefer:'return=minimal'}),
            body: JSON.stringify(body)});
          if(!r.ok) throw 0;
          say(isLive ? 'انخفى المحل' : 'انوافق ونشر ✓');
          render();
        }catch(e){ say('ما زبطت — تأكد إنك مسجّل دخول كمدير'); }
      });
    });
    box.querySelectorAll('[data-del]').forEach(function(btn){
      btn.addEventListener('click', async function(){
        var b = rows.filter(function(x){ return String(x.id)===btn.dataset.del; })[0];
        if(!confirm('تحذف "'+b.name+'" نهائياً؟')) return;
        try{
          await fetch(base()+'/rest/v1/businesses?id=eq.'+b.id, {method:'DELETE', headers:H(true)});
          say('انحذف'); render();
        }catch(e){ say('ما انحذف'); }
      });
    });
    box.querySelectorAll('[data-ok]').forEach(function(btn){
      btn.addEventListener('click', async function(){
        var q = rows.filter(function(x){ return String(x.id)===btn.dataset.ok; })[0];
        var d = reqToBiz(q);
        if(!d.category){ say('الطلب بلا قسم — عدّله يدوياً من "المحلات"'); }
        if(!confirm('تعتمد "'+q.name+'" ويصير محل بالدليل؟')) return;
        btn.disabled = true;
        try{
          var r = await fetch(base()+'/rest/v1/businesses', {method:'POST',
            headers:Object.assign(H(true),{Prefer:'return=minimal'}), body:JSON.stringify(d)});
          if(!r.ok) throw new Error(r.status);
          await fetch(base()+'/rest/v1/ad_requests?id=eq.'+q.id, {method:'PATCH',
            headers:Object.assign(H(true),{Prefer:'return=minimal'}),
            body:JSON.stringify({status:'تمت الموافقة'})});
          say('انعتمد وصار محل بالدليل'); render();
        }catch(e){ say('ما زبطت — تأكد من الانترنت'); btn.disabled = false; }
      });
    });
    box.querySelectorAll('[data-no]').forEach(function(btn){
      btn.addEventListener('click', async function(){
        if(!confirm('ترفض هذا الطلب؟')) return;
        try{
          await fetch(base()+'/rest/v1/ad_requests?id=eq.'+btn.dataset.no, {method:'PATCH',
            headers:Object.assign(H(true),{Prefer:'return=minimal'}),
            body:JSON.stringify({status:'مرفوض'})});
          say('انرفض الطلب'); render();
        }catch(e){ say('ما زبطت'); }
      });
    });
    box.querySelectorAll('[data-rdel]').forEach(function(btn){
      btn.addEventListener('click', async function(){
        if(!confirm('تحذف الطلب نهائياً؟')) return;
        try{
          await fetch(base()+'/rest/v1/ad_requests?id=eq.'+btn.dataset.rdel,
            {method:'DELETE', headers:H(true)});
          say('انحذف'); render();
        }catch(e){ say('ما انحذف'); }
      });
    });
    box.querySelectorAll('[data-adel]').forEach(function(btn){
      btn.addEventListener('click', async function(){
        if(!confirm('تحذف هذا الإعلان؟')) return;
        try{
          await fetch(base()+'/rest/v1/ads?id=eq.'+btn.dataset.adel, {method:'DELETE', headers:H(true)});
          say('انحذف'); render();
        }catch(e){ say('ما انحذف'); }
      });
    });
    /* زر الإيقاف/التشغيل — يوقّف الإعلان بدون حذف (يختفي من الشريط) أو يرجّعه */
    box.querySelectorAll('[data-atog]').forEach(function(btn){
      btn.addEventListener('click', async function(){
        var willLive = btn.dataset.live !== '1';   // لو متوقف نشغّله، لو شغّال نوقّفه
        try{
          await fetch(base()+'/rest/v1/ads?id=eq.'+btn.dataset.atog, {method:'PATCH',
            headers:Object.assign(H(true),{Prefer:'return=minimal'}),
            body:JSON.stringify({active: willLive})});
          say(willLive ? 'انشغّل الإعلان' : 'انوقّف الإعلان'); render();
        }catch(e){ say('ما زبطت'); }
      });
    });
  }

  function wireLogin(){
    var go = $('#admGo');
    async function tryLogin(){
      var e = $('#admEmail').value.trim(), p = $('#admPass').value;
      if(!e || !p){ say('اكتب الإيميل وكلمة السر'); return; }
      go.disabled = true; go.textContent = 'جاري الدخول...';
      try{
        await login(e, p);
        await checkAdmin();
        render();
      }catch(err){
        $('#admBody').innerHTML = loginForm('الإيميل أو كلمة السر غلط');
        wireLogin();
      }
    }
    go.addEventListener('click', tryLogin);
    $('#admPass').addEventListener('keydown', function(ev){ if(ev.key==='Enter') tryLogin(); });
  }

  window.openAdmin = function(){
    if(window.showScreen) window.showScreen('adm');
    render();
  };
  document.addEventListener('click', function(e){
    if(e.target.closest('[data-go="adm"]')) window.openAdmin();
  });
})();
</script>

<script>
/* ============ تسجيل المشاهدات والاتصالات ============ */
(function(){
  "use strict";
  var seen={};
  function C(){ return window.CONFIG||{}; }
  function ok(){ var c=C(); return !!(c.SUPABASE_URL && c.SUPABASE_KEY); }
  function log(id, kind){
    if(!id || !ok()) return;
    if(kind==='view'){ if(seen[id]) return; seen[id]=1; }
    fetch(C().SUPABASE_URL.replace(/\/$/,'')+'/rest/v1/business_events',{method:'POST',
      headers:{apikey:C().SUPABASE_KEY,'Content-Type':'application/json',Prefer:'return=minimal'},
      body:JSON.stringify({business_id:Number(id), kind:kind})}).catch(function(){});
  }
  window.zfLogView = function(list){ (list||[]).forEach(function(b){ if(b&&b.id) log(b.id,'view'); }); };
  document.addEventListener('click', function(e){
    var a=e.target.closest('.acts a'); if(!a) return;
    var card=a.closest('[data-bid]'); if(!card) return;
    log(card.dataset.bid, a.classList.contains('call')?'call'
      : a.classList.contains('wa')?'whatsapp':'map');
  });
})();
</script>

<script>
/* ============ الدخول السري للوحة المدير ============ */
(function(){
  "use strict";
  var taps = 0, timer = null;
  var NEEDED = 7;      // عدد الضغطات
  var WINDOW = 5000;   // خلال 5 ثواني

  function hit(){
    taps++;
    clearTimeout(timer);
    timer = setTimeout(function(){ taps = 0; }, WINDOW);

    // تلميح خفيف بعد الضغطة الخامسة حتى تعرف انك بالطريق الصح
    if(taps === 5 && window.showToast) window.showToast('••');

    if(taps >= NEEDED){
      taps = 0; clearTimeout(timer);
      if(navigator.vibrate) navigator.vibrate(60);
      if(window.openAdmin) window.openAdmin();
    }
  }

  function bind(){
    var t = document.querySelector('.brand .to');
    if(t){ t.style.cursor='default'; t.addEventListener('click', hit); }
  }
  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', bind);
  else bind();
})();
</script>

<script>
/* ============ فلتر الأقضية داخل القسم ============ */
(function(){
  "use strict";
  var IRAQ = {"بغداد": ["الرصافة", "الكرخ", "الأعظمية", "الكاظمية", "مدينة الصدر", "المدائن", "أبو غريب", "الطارمية", "المحمودية", "التاجي", "النهروان"], "البصرة": ["البصرة", "الزبير", "أبو الخصيب", "شط العرب", "القرنة", "المدينة", "الفاو", "الهارثة"], "نينوى": ["الموصل", "تلعفر", "سنجار", "الحمدانية", "تلكيف", "الشيخان", "البعاج", "الحضر", "مخمور", "حمام العليل"], "أربيل": ["أربيل", "شقلاوة", "كويسنجق", "سوران", "مخمور", "جومان", "رواندز", "خبات", "ميركه سور"], "السليمانية": ["السليمانية", "چمچمال", "كلار", "رانية", "دوكان", "پنجوين", "دربنديخان", "ماوت", "سيد صادق", "شاربازير", "قره داغ"], "دهوك": ["دهوك", "زاخو", "سميل", "العمادية", "عقرة", "بردرش"], "حلبجة": ["حلبجة", "خورمال", "سيروان", "بيارة"], "كركوك": ["كركوك", "الحويجة", "داقوق", "دبس"], "ديالى": ["بعقوبة", "المقدادية", "خانقين", "بلدروز", "الخالص", "كفري", "المنصورية"], "الأنبار": ["الرمادي", "الفلوجة", "هيت", "حديثة", "عانة", "راوة", "القائم", "الرطبة", "الخالدية", "الحبانية"], "صلاح الدين": ["تكريت", "سامراء", "بلد", "الدجيل", "بيجي", "الدور", "الشرقاط", "طوزخورماتو", "الإسحاقي", "العلم"], "بابل": ["الحلة", "المحاويل", "المسيب", "الهاشمية", "القاسم", "الإسكندرية"], "كربلاء": ["كربلاء", "الهندية", "عين التمر"], "النجف": ["النجف", "الكوفة", "المناذرة", "المشخاب", "الحيرة"], "واسط": ["الكوت", "الصويرة", "النعمانية", "الحي", "بدرة", "العزيزية", "الزبيدية"], "الديوانية": ["الديوانية", "عفك", "الشامية", "الحمزة", "السنية"], "ميسان": ["العمارة", "المجر الكبير", "قلعة صالح", "علي الغربي", "الميمونة", "الكحلاء"], "ذي قار": ["الناصرية", "الشطرة", "سوق الشيوخ", "الرفاعي", "الجبايش", "النصر", "الإصلاح"], "المثنى": ["السماوة", "الرميثة", "الخضر", "السلمان", "الوركاء"]};
  var DIST = "";
  window.ZF_IRAQ = IRAQ;
  window.getDist = function(){ return DIST; };

  var bar = document.getElementById('govBar');
  if(!bar) return;
  var db = document.createElement('div');
  db.className = 'distbar';
  db.id = 'distBar';
  bar.parentNode.insertBefore(db, bar.nextSibling);

  function paint(gov){
    DIST = "";
    var list = IRAQ[gov] || [];
    if(!gov || !list.length){ db.classList.remove('show'); db.innerHTML=''; return; }
    db.innerHTML = '<button class="on" data-d="">كل ' + gov + '</button>'
      + list.map(function(d){ return '<button data-d="'+d+'">'+d+'</button>'; }).join('');
    db.classList.add('show');
    db.scrollLeft = 0;
    db.querySelectorAll('button').forEach(function(b){
      b.addEventListener('click', function(){
        DIST = b.dataset.d || "";
        db.querySelectorAll('button').forEach(function(x){ x.classList.remove('on'); });
        b.classList.add('on');
        if(window.refreshCategory) window.refreshCategory();
      });
    });
  }

  /* نلتف حول setGov حتى نحدّث الأقضية معاها */
  var orig = window.setGov;
  window.setGov = function(g){
    orig.apply(this, arguments);
    paint(g || "");
  };
  paint(window.getGov ? window.getGov() : "");
})();
</script>

<script>
/* ============ قسم الطوارئ — أرقام وطنية ثابتة ============ */
(function(){
  "use strict";
  var NUM = [
    {n:'911', t:'الطوارئ الموحد', i:'🆘', c:'a', tip:'يحوّلك لأقرب جهة مختصة'},
    {n:'104', t:'الشرطة — النجدة', i:'🚓', c:'b', tip:''},
    {n:'115', t:'الدفاع المدني', i:'🚒', c:'c', tip:'الإطفاء والإنقاذ'},
    {n:'122', t:'الإسعاف الفوري', i:'🚑', c:'d', tip:''}
  ];

  var body  = document.getElementById('catBody'),
      title = document.getElementById('catTitle'),
      count = document.getElementById('catCount'),
      bar   = document.getElementById('govBar'),
      dbar  = document.getElementById('distBar'),
      search= document.querySelector('.screen-search');

  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  function cards(){
    return '<div class="sosgrid">' + NUM.map(function(x){
      return '<a class="soscard '+x.c+'" href="tel:'+x.n+'">'
        + '<div class="si2">'+x.i+'</div>'
        + '<div class="num">'+x.n+'</div>'
        + '<div class="nm">'+x.t+'</div>'
        + (x.tip?'<div class="tp">'+x.tip+'</div>':'')
        + '</a>';
    }).join('') + '</div>';
  }

  async function local(){
    var C = window.CONFIG || {};
    if(!(C.SUPABASE_URL && C.SUPABASE_KEY)) return [];
    try{
      var u = C.SUPABASE_URL.replace(/\/$/,'')
        + '/rest/v1/businesses?select=*&active=eq.true&category=eq.'
        + encodeURIComponent('الطوارئ') + '&order=featured.desc,name.asc';
      var r = await fetch(u, {headers:{apikey:C.SUPABASE_KEY, Authorization:'Bearer '+C.SUPABASE_KEY}});
      if(!r.ok) return [];
      return await r.json();
    }catch(e){ return []; }
  }

  function localCard(b){
    var acts = '';
    if(b.phone) acts += '<a class="call" href="tel:'+esc(b.phone)+'">📞 اتصل</a>';
    if(b.whatsapp) acts += '<a class="wa" href="https://wa.me/'+esc(b.whatsapp)+'" target="_blank" rel="noopener">واتساب</a>';
    var place = [b.district, b.city].filter(Boolean).join(' — ');
    return '<article class="biz" data-bid="'+(b.id||'')+'">'
      + '<h3>'+esc(b.name)+'</h3>'
      + (b.subtitle?'<p>'+esc(b.subtitle)+'</p>':'')
      + (place?'<p>📍 '+esc(place)+'</p>':'')
      + (acts?'<div class="acts">'+acts+'</div>':'') + '</article>';
  }

  async function openSOS(){
    title.textContent = 'الطوارئ';
    count.textContent = '';
    if(bar)   bar.style.display   = 'none';
    if(dbar)  dbar.classList.remove('show');
    if(search) search.style.display = 'none';
    if(window.showScreen) window.showScreen('cat');

    body.innerHTML = '<div style="padding:12px 14px 28px">'
      + '<div class="soshead">اضغط على الرقم حتى تتصل فوراً</div>'
      + cards()
      + '<div class="sosnote">هذي أرقام وطنية تشتغل من أي محافظة، وحتى بلا رصيد.<br>'
      + 'إذا ما رد الرقم الموحد، جرّب رقم الجهة مباشرة.</div>'
      + '<div id="sosLocal"></div></div>';

    var box = document.getElementById('sosLocal');
    var rows = await local();
    if(rows.length){
      box.innerHTML = '<div class="soshead">أرقام محلية بالدليل</div>'
        + rows.map(localCard).join('');
      if(window.zfLogView) window.zfLogView(rows);
    }
  }

  var orig = window.openCategory;
  window.openCategory = function(cat){
    if(cat === 'الطوارئ') return openSOS();
    if(bar)   bar.style.display   = '';
    if(search) search.style.display = '';
    return orig.apply(this, arguments);
  };
})();
</script>

<script>
/* ============ ضع إعلانك هنا — أسعار من قاعدة البيانات ============ */
(function(){
  "use strict";
  var $  = function(s){ return document.querySelector(s); };
  var C  = function(){ return window.CONFIG||{}; };
  var linked = function(){ var c=C(); return !!(c.SUPABASE_URL && c.SUPABASE_KEY); };
  var base = function(){ return C().SUPABASE_URL.replace(/\/$/,''); };
  var tok  = function(){ return (window.zfToken && window.zfToken()) || C().SUPABASE_KEY; };
  var tokFresh = async function(){
    if(window.zfFresh){ var t = await window.zfFresh(); if(t) return t; }
    return tok(); };
  var say  = function(m){ (window.showToast||function(x){alert(x)})(m); };
  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function fmt(n){ return Math.round(Number(n)||0).toLocaleString('en-US'); }

  var PLANS = [
    {id:'featured', name:'محل مميز',
     desc:'محلك يطلع أول القسم بإطار ذهبي وعلامة «مميز» — يشوفه كل من يدخل قسمك.'},
    {id:'banner',   name:'بانر الصفحة الرئيسية',
     desc:'إعلانك بشريط الصفحة الرئيسية، يشوفه كل من يفتح التطبيق بمحافظتك.'}
  ];
  var MONTHS = [1,2,3,4,5,6,7,8,9,10,11,12];
  var MNAME = {1:'شهر',2:'شهرين',3:'٣ أشهر',4:'٤ أشهر',5:'٥ أشهر',6:'٦ أشهر',
               7:'٧ أشهر',8:'٨ أشهر',9:'٩ أشهر',10:'١٠ أشهر',11:'١١ شهر',12:'سنة'};

  var PRICES = null;          /* {'featured:3': 25000, ...} */
  var pick   = {plan:'featured', months:1};

  async function loadPrices(force){
    if(PRICES && !force) return PRICES;
    PRICES = {};
    if(!linked()) return PRICES;
    try{
      var r = await fetch(base()+'/rest/v1/ad_pricing?select=plan,months,price&active=eq.true',
        {headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+C().SUPABASE_KEY}});
      if(r.ok) (await r.json()).forEach(function(x){
        PRICES[x.plan+':'+x.months] = Number(x.price)||0; });
    }catch(e){}
    return PRICES;
  }
  window.zfAdPrices = loadPrices;

  function priceOf(plan, m){ return (PRICES && PRICES[plan+':'+m]) || 0; }

  function anyPrice(){
    return Object.keys(PRICES||{}).some(function(k){ return PRICES[k] > 0; });
  }

  function paintFree(){
    var box = $('#adsBody'); if(!box) return;
    box.innerHTML = '<div class="plans">'
      + '<div class="subline"><b>كلها مجانية حالياً 🎉</b><br>'
      +   'خلال فترة الإطلاق، الإدراج والتمييز والبانر كلها بلا أي كلفة.</div>'
      + PLANS.map(function(p){
          return '<div class="plan"><h4>'+esc(p.name)+' — مجاناً</h4><p>'+esc(p.desc)+'</p></div>';
        }).join('')
      + '<div class="about" style="margin-bottom:12px">'
      +   '<b>الإدراج العادي مجاني دائماً</b><br>اسم محلك وهاتفك وعنوانك داخل قسمك.</div>'
      + '<button class="dsend" id="adsGo">أرسل طلبك الآن</button>'
      + '</div>';
  }

  function paint(){
    if(!anyPrice()) return paintFree();
    var box = $('#adsBody'); if(!box) return;
    var html = '<div class="plans">'
      + '<div class="subline">اختر نوع الإعلان والمدة — السعر يطلعلك فوراً.</div>';

    PLANS.forEach(function(p){
      var on = pick.plan === p.id;
      html += '<div class="plan'+(on?' sel':'')+'" data-plan="'+p.id+'">'
        + '<h4>'+esc(p.name)+'</h4><p>'+esc(p.desc)+'</p>';
      if(on){
        html += '<div class="mgrid">' + MONTHS.map(function(m){
          var pr = priceOf(p.id, m);
          return '<button data-m="'+m+'"'+(pr?'':' disabled')
               + (pick.months===m?' class="on"':'')+'>'+MNAME[m]+'</button>';
        }).join('') + '</div>';
        var tot = priceOf(p.id, pick.months);
        html += '<div class="ptot">'
          + (tot ? '<div class="amt">'+fmt(tot)+' <small>دينار</small></div>'
                   + '<div class="sub">'+MNAME[pick.months]+' — '+esc(p.name)+'</div>'
                 : '<div class="sub">هذي المدة مو متاحة حالياً — اختر مدة ثانية أو تواصل وينا</div>')
          + '</div>';
      }
      html += '</div>';
    });

    html += '<div class="about" style="margin-bottom:12px">'
      + '<b>الإدراج العادي مجاني</b><br>اسم محلك وهاتفك وعنوانك داخل قسمك — بلا أي كلفة.</div>'
      + '<button class="dsend" id="adsGo">أرسل طلبك الآن</button>'
      + '</div>';
    box.innerHTML = html;
  }

  async function openAds(){
    var box = $('#adsBody');
    if(box && !box.innerHTML)
      box.innerHTML = '<div class="state"><div class="spin"></div>جاري التحميل</div>';
    await loadPrices(true);
    paint();
  }
  window.openAds = openAds;

  document.addEventListener('click', function(e){
    if(!$('#adsScreen') || !$('#adsScreen').classList.contains('open')) return;
    var pl = e.target.closest('.plan[data-plan]');
    var mb = e.target.closest('.mgrid button[data-m]');
    if(mb){ pick.months = Number(mb.dataset.m); paint(); return; }
    if(pl && pl.dataset.plan !== pick.plan){ pick.plan = pl.dataset.plan; pick.months = 1; paint(); return; }
    if(e.target.closest('#adsGo')){
      location.hash = '#/' + encodeURIComponent('اضف-محلك');
    }
  });

  /* ---------- قسم المدير: أسعار الإعلانات ---------- */
  window.zfAdRatesHTML = function(){
    var h = '';
    PLANS.forEach(function(p){
      h += '<div class="rateblk adblk" data-plan="'+p.id+'"><h4>📢 '+esc(p.name)+' — سعر كل مدة (د.ع)</h4>'
         + '<div class="two">';
      MONTHS.forEach(function(m){
        h += '<div><label>'+MNAME[m]+'</label>'
           + '<input type="number" min="0" data-m="'+m+'" value="'+(priceOf(p.id,m)||0)+'"></div>';
      });
      h += '</div><p style="font-size:11.5px;color:var(--muted);margin:0">'
         + 'خلّي السعر صفر إذا ما تريد تعرض هاي المدة.</p></div>';
    });
    return h;
  };

  window.zfSaveAdRates = async function(box){
    var rows = [];
    box.querySelectorAll('.adblk').forEach(function(blk){
      blk.querySelectorAll('input[data-m]').forEach(function(i){
        rows.push({plan:blk.dataset.plan, months:Number(i.dataset.m),
                   price:Number(i.value)||0, active:true});
      });
    });
    if(!rows.length) return true;
    var r = await fetch(base()+'/rest/v1/ad_pricing?on_conflict=plan,months',{method:'POST',
      headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+(await tokFresh()),
        'Content-Type':'application/json', Prefer:'resolution=merge-duplicates,return=minimal'},
      body:JSON.stringify(rows)});
    if(!r.ok) throw new Error(r.status);
    PRICES = null;
    return true;
  };
})();
</script>

<script>
/* ============ محافظتي — موقع + أقضية + عروض المحافظة ============ */
(function(){
  "use strict";
  var $ = function(s){ return document.querySelector(s); };
  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  var IRAQ = function(){ return window.ZF_IRAQ || {}; };
  var picked = "";          /* القضاء المختار داخل الشاشة */

  function govGridHTML(cur){
    var gs = Object.keys(IRAQ());
    return '<div class="seclbl">اختر محافظتك</div><div class="govgrid" id="govGrid">'
      + '<button class="all'+(cur===''?' on':'')+'" data-gov="">كل العراق</button>'
      + gs.map(function(g){
          return '<button'+(cur===g?' class="on"':'')+' data-gov="'+esc(g)+'">'+esc(g)+'</button>';
        }).join('')
      + '</div>';
  }

  async function offers(gov, dist){
    var c = window.CONFIG||{};
    if(!c.SUPABASE_URL || !c.SUPABASE_KEY || !gov) return null;
    var url = c.SUPABASE_URL.replace(/\/$/,'') + '/rest/v1/businesses'
            + '?select=*&active=eq.true&city=eq.' + encodeURIComponent(gov)
            + (dist ? '&district=eq.' + encodeURIComponent(dist) : '')
            + '&order=featured.desc,name.asc&limit=60';
    var r = await fetch(url, {headers:{apikey:c.SUPABASE_KEY, Authorization:'Bearer '+c.SUPABASE_KEY}});
    if(!r.ok) throw new Error(r.status);
    return await r.json();
  }

  async function paintOffers(gov){
    var host = $('#govOffers'); if(!host) return;
    host.innerHTML = '<div class="state"><div class="spin"></div>جاري التحميل</div>';
    try{
      var rows = await offers(gov, picked);
      if(rows === null){ host.innerHTML = ''; return; }
      if(!rows.length){
        host.innerHTML = '<div class="state"><b>ماكو محلات مسجلة هنا للحين</b>'
          + 'كون انت الأول — أضف محلك من «ضع إعلانك هنا»</div>';
        return;
      }
      var card = window.zfCard;
      host.innerHTML = '<div style="padding:0 14px 28px">'
        + rows.map(function(b){ return card ? card(b)
            : '<article class="biz"><h3>'+esc(b.name)+'</h3></article>'; }).join('')
        + '</div>';
      if(window.zfMarks) window.zfMarks();
    }catch(e){
      host.innerHTML = '<div class="state"><b>ما وصلنا للبيانات</b>تأكد من الانترنت</div>';
    }
  }

  function paint(){
    var box = $('#govBody'); if(!box) return;
    var gov = (window.getGov && window.getGov()) || "";
    var qs  = IRAQ()[gov] || [];
    var html = '<div class="govhead">'
      + '<button class="locbig" data-go="loc">📍 حدد موقعي تلقائياً</button>'
      + '<div class="govnow"><span style="font-size:22px">🗺️</span>'
      +   '<div class="gv"><b>'+esc(gov || 'كل العراق')+'</b>'
      +   '<span>'+(gov ? qs.length+' قضاء' : 'اختر محافظتك حتى نوريك محلاتها')+'</span></div>'
      +   (gov ? '<button id="govChange">غيّر</button>' : '')
      + '</div></div>';

    if(gov){
      html += '<div class="seclbl">أقضية '+esc(gov)+'</div>'
        + '<div class="qchips" id="govQ">'
        + '<button data-q=""'+(picked===''?' class="on"':'')+'>الكل</button>'
        + qs.map(function(q){
            return '<button data-q="'+esc(q)+'"'+(picked===q?' class="on"':'')+'>'+esc(q)+'</button>';
          }).join('')
        + '</div>'
        + '<div class="seclbl">المعروض بـ'+esc(gov)+'</div>'
        + '<div id="govOffers"></div>'
        + '<div id="govPickWrap" style="display:none">'+govGridHTML(gov)+'</div>';
    } else {
      html += govGridHTML('');
    }
    box.innerHTML = html;
    if(gov) paintOffers(gov);
  }

  window.openGovHub = function(){ picked = ""; paint(); };

  document.addEventListener('click', function(e){
    var scr = $('#govScreen');
    if(!scr || !scr.classList.contains('open')) return;

    if(e.target.closest('#govChange')){
      var w = $('#govPickWrap');
      if(w) w.style.display = (w.style.display === 'none' ? '' : 'none');
      return;
    }
    var q = e.target.closest('#govQ button[data-q]');
    if(q){
      picked = q.dataset.q || "";
      $('#govQ').querySelectorAll('button').forEach(function(x){ x.classList.remove('on'); });
      q.classList.add('on');
      if(window.setDistFilter) window.setDistFilter(picked);
      paintOffers((window.getGov && window.getGov()) || "");
      return;
    }
    var g = e.target.closest('#govGrid button[data-gov]');
    if(g){
      picked = "";
      if(window.setGov) window.setGov(g.dataset.gov || "");
      paint();
    }
  });
})();
</script>


<script>
/* ============ السوق — بيع وشراء بموافقة المدير ============ */
(function(){
  "use strict";
  var C = function(){ return window.CONFIG||{}; };
  var linked = function(){ var c=C(); return !!(c.SUPABASE_URL && c.SUPABASE_KEY); };
  var base = function(){ return C().SUPABASE_URL.replace(/\/$/,''); };
  var say  = function(m){ (window.showToast||function(x){alert(x)})(m); };
  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  /* الأقسام — "كلشي وكلاشي" أول وحدة، وتشمل أي شي ما يندرج بغيرها */
  var MCATS = [
    'كلشي وكلاشي',
    'موبايلات وإكسسواراتها',
    'حاسبات وطابعات',
    'بلايستيشن وألعاب',
    'أجهزة كهربائية منزلية',
    'طباخات ومبردات وثلاجات',
    'أثاث ومفروشات',
    'قطع غيار وإطارات',
    'مولدات ومعدات',
    'مواد بناء وعدة شغل',
    'ملابس وأحذية',
    'ذهب وساعات',
    'زراعة وحيوانات',
    'أغراض أطفال',
    'كتب وقرطاسية'
  ];
  window.ZF_MCATS = MCATS;

  var state = {kind:'بيع', cat:'', view:'list', mode:'سوق', gov:''};
  /* أقسام السيارات — نفس جدول السوق بس مفلترة */
  var CARSUBS = ['سيارات','دراجات نارية'];              /* اللي يختاره الناشر ويبين بالفلتر */
  var CARCATS = CARSUBS.concat(['سيارات ودراجات']);     /* + القديمة حتى ما تضيع إعلانات */

  var scr   = function(){ return document.getElementById('catScreen'); };
  var body  = function(){ return document.getElementById('catBody'); };
  var title = function(){ return document.getElementById('catTitle'); };
  var count = function(){ return document.getElementById('catCount'); };

  async function fetchItems(){
    if(!linked()) return [];
    var url = base()+'/rest/v1/market_items'
      + '?select=*&status=eq.' + encodeURIComponent('معتمد');
    if(state.mode === 'سيارات'){
      if(state.cat) url += '&category=eq.'+encodeURIComponent(state.cat);
      else url += '&category=in.('
               + encodeURIComponent(CARCATS.map(function(c){ return '"'+c+'"'; }).join(','))
               + ')';
      if(state.gov) url += '&city=eq.'+encodeURIComponent(state.gov);
    } else if(state.cat){
      url += '&category=eq.'+encodeURIComponent(state.cat);
    } else {
      url += '&category=not.in.('
           + encodeURIComponent(CARCATS.map(function(c){ return '"'+c+'"'; }).join(','))
           + ')';
    }
    url += '&order=created_at.desc&limit=100';
    var H = {apikey:C().SUPABASE_KEY, Authorization:'Bearer '+C().SUPABASE_KEY};
    var r = await fetch(url, {headers:H});
    if(!r.ok) throw new Error(r.status);
    var rows = await r.json();

    /* إعلانات صاحب الجهاز اللي بعدها بالانتظار — يشوفها هو بس */
    try{
      var mine = (window.zfMine ? window.zfMine() : []);
      if(mine && mine.length){
        var ids = mine.map(function(i){ return '"'+i+'"'; }).join(',');
        var mu = base()+'/rest/v1/market_items?select=*&id=in.('
               + encodeURIComponent(ids) + ')&status=neq.'
               + encodeURIComponent('معتمد') + '&order=created_at.desc&limit=20';
        var mr = await fetch(mu, {headers:H});
        if(mr.ok){
          var pend = await mr.json();
          var have = {};
          rows.forEach(function(x){ have[x.id] = 1; });
          pend = pend.filter(function(x){
            if(have[x.id]) return false;
            var isCar = CARCATS.indexOf(x.category) > -1;
            return (state.mode === 'سيارات') ? isCar : !isCar;
          });
          rows = pend.concat(rows);
        }
      }
    }catch(e){}
    return rows;
  }

  function bar(){
    var cars = (state.mode === 'سيارات');
    var bike = cars && state.cat === 'دراجات نارية';
    var list = cars ? CARSUBS : MCATS;
    var html = '<div class="mkbar">'
      + '<div class="mkhint">'
      +   (cars ? 'سيارات ودراجات نارية — بيع وشراء من كل محافظات العراق'
               : 'اعرض أي غرض عندك — والسعر إجباري')
      + '</div>'
      + '<button class="mkadd" id="mkAdd">＋ '+(cars?(bike?'أضف دراجتك':'أضف سيارتك'):'أضف إعلانك')+'</button>'
      + '</div>'
      + '<div class="qchips" id="mkChips">'
      +   '<button data-c=""'+(state.cat===''?' class="on"':'')+'>الكل</button>'
      +   list.map(function(c){
            return '<button data-c="'+esc(c)+'"'+(state.cat===c?' class="on"':'')+'>'+esc(c)+'</button>';
          }).join('')
      + '</div>';
    if(cars){
      var G = Object.keys(window.ZF_IRAQ || {});
      html += '<div class="qchips" id="mkGovChips">'
            + '<button data-g=""'+(state.gov===''?' class="on"':'')+'>كل العراق</button>'
            + G.map(function(g){
                return '<button data-g="'+esc(g)+'"'+(state.gov===g?' class="on"':'')+'>'+esc(g)+'</button>';
              }).join('')
            + '</div>';
    }
    return html;
  }

 function item(x){
    if(!x) return '';
    try{ (window.__zfReg=window.__zfReg||{})['m'+(x.id||x.title||'')]=x; }catch(e){}
    var acts = '';
    if(x.phone)    acts += '<a class="call" href="tel:'+esc(x.phone)+'">📞 اتصل</a>';
    if(x.whatsapp) acts += '<a class="wa" href="https://wa.me/'+esc(x.whatsapp)+'">💬 واتساب</a>';
    var place = [x.district, x.city].filter(Boolean).join(' - ');

    var safeId    = esc(x.id || x.title || '');
    var safeTitle = esc(x.title || x.name || '');
    var safePrice = esc(x.price || '');
    var safePhone = esc(x.phone || '');
    var safeCity  = esc(x.city || '');
    var safeDist  = esc(x.district || '');
    var safePic   = esc((String(x.image_url||'').split('|')[0]||'').trim());
    var safeBody  = esc(String(x.body||x.desc||'').replace(/[\r\n]+/g,' ').slice(0,300));

    var onFav = (window.isFavorited && window.isFavorited(safeId));
    var fav = '<button type="button" class="mfav'+(onFav?' on':'')+'" aria-label="حفظ"'
            + ' data-fp="'+safePrice+'" data-fc="'+safeCity+'" data-fd="'+safeDist+'" data-fi="'+safePic+'" data-fb="'+safeBody+'"'
            + ' onclick="event.stopPropagation(); window.zfHeart(this,{id:\''+safeId+'\', name:\''+safeTitle+'\', title:\''+safeTitle+'\', subtitle:\''+safePrice+'\', phone:\''+safePhone+'\'})">'+(onFav?'❤️':'🤍')+'</button>';

    fav += '<button type="button" class="zshare mfav" aria-label="شارك" data-st="'+safeTitle+'" data-sp="'+safePrice+'" data-sl="'+esc([x.district,x.city].filter(Boolean).join(' - '))+'" data-sph="'+safePhone+'">📤</button>';
    var pics = String(x.image_url||'').split('|').map(function(u){ return u.trim(); }).filter(Boolean);
    var gal = pics.length
      ? '<div class="mkgal'+(pics.length===1?' one':'')+'">'
        + pics.map(function(u){ return '<img src="'+esc(u)+'" alt="" loading="lazy">'; }).join('')
        + '</div>'
      : '';

    var pend = (x.status && x.status !== 'معتمد')
      ? '<span class="badge wait" style="margin-inline-start:6px">بالانتظار</span>' : '';

    return '<article class="mkitem" data-mid="'+(x.id||'')+'" style="position:relative;">'
        + fav
        + '<h3>'+esc(x.title||x.name||'')+pend+'</h3>'
        + gal
        + '<p class="mkp">'+esc(x.price || 'بلا سعر')+'</p>'
        + (x.body?'<p>'+esc(x.body)+'</p>':'')
        + '<div class="mkmeta">'+esc(x.category||'')+(place?' • 📍 '+esc(place):'')+'</div>'
        + '<div class="acts">' + acts
        + ' <button class="chatbtn" data-chat="'+(x.id||'')+'">💬 فاوض</button></div>'
        + '<div class="thread" id="th'+(x.id||'')+'"></div>'
        + '</article>';
}
  async function paintList(){
    state.view='list';
    title().textContent = (state.mode === 'سيارات') ? 'السيارات' : 'السوق';
    var b = body();
    b.innerHTML = bar() + '<div id="mkList"><div class="state"><div class="spin"></div>جاري التحميل</div></div>';
    var host = document.getElementById('mkList');
    try{
      var rows = await fetchItems();
      count().textContent = rows.length ? rows.length+' إعلان' : '';
      host.innerHTML = rows.length
        ? '<div style="padding:2px 14px 28px">'+rows.map(item).join('')+'</div>'
        : '<div class="state"><b>ماكو إعلانات هنا للحين</b>'
          + 'كون انت الأول — اضغط «أضف إعلانك»</div>';
    }catch(e){
      count().textContent='';
      host.innerHTML = '<div class="state"><b>ما وصلنا للبيانات</b>تأكد من الانترنت</div>';
    }
  }

  function govOpts(sel){
    var I = window.ZF_IRAQ || {};
    return '<option value="">اختر المحافظة</option>'
      + Object.keys(I).map(function(g){
          return '<option'+(sel===g?' selected':'')+'>'+esc(g)+'</option>'; }).join('');
  }

  function paintForm(){
    state.view='form';
    var cars = (state.mode === 'سيارات');
    var bike = cars && state.cat === 'دراجات نارية';
    var veh = bike ? 'دراجتك' : 'سيارتك';       /* دراجتك أو سيارتك */
    var vehQ = bike ? 'الدراجة' : 'السيارة';
    var opts = cars ? CARSUBS : MCATS;
    title().textContent = cars ? ('أضف '+veh) : 'أضف إعلانك';
    count().textContent = '';
    body().innerHTML = '<div class="mkform">'
      + '<div class="subline">'
      +   (cars ? ('اكتب تفاصيل '+veh+' والسعر. إعلانك يوصل للمدير، وبعد الموافقة يطلع للناس.')
               : 'اكتب اللي تريد تبيعه أو تشتريه. إعلانك يوصل للمدير، وبعد الموافقة يطلع بالسوق للناس.')
      + '</div>'
      + (cars
          ? '<label>وين يروح إعلانك؟</label>'
            + '<div class="vseg" id="mkVeh">'
            +   '<button type="button" data-v="سيارات">🚗 سيارة</button>'
            +   '<button type="button" data-v="دراجات نارية">🏍️ دراجة نارية</button>'
            + '</div>'
            + '<select id="mkCat" style="display:none">' + opts.map(function(c){
                return '<option>'+esc(c)+'</option>'; }).join('') + '</select>'
            + '<div class="hint">اختر النوع — إعلانك يطلع بفلتره الصح للناس.</div>'
          : '<label>القسم</label>'
            + '<select id="mkCat">' + opts.map(function(c){
                return '<option>'+esc(c)+'</option>'; }).join('') + '</select>'
            + '<div class="hint">ما لگيت قسم يناسب غرضك؟ خلّيه بـ«كلشي وكلاشي».</div>')
      + '<label>'+(cars ? ('شنو '+vehQ+'؟') : 'شنو الغرض؟')+'</label>'
      + '<input id="mkTitle" maxlength="80" placeholder="'
      +   (cars ? (bike ? 'مثلاً: هوندا CG ٢٠٢٠' : 'مثلاً: كيا سيراتو ٢٠١٦ فل') : 'مثلاً: آيفون ١٣ مستعمل') + '">'
      + '<label>التفاصيل</label>'
      + '<textarea id="mkBody" maxlength="600" placeholder="الحالة، المدة، أي شي يهم المشتري"></textarea>'
      + '<label>السعر (إجباري)</label>'
      + '<input id="mkPrice" maxlength="40" placeholder="مثلاً: ٤٠٠ ألف — قابل للتفاوض">'
      + '<div class="hint">لازم تكتب سعر — الإعلان بلا سعر ما ينشر.</div>'
      + '<div class="two">'
      +   '<div><label>رقم الهاتف</label><input id="mkPhone" inputmode="tel" placeholder="07XXXXXXXXX"></div>'
      +   '<div><label>واتساب</label><input id="mkWa" inputmode="tel" placeholder="9647XXXXXXXXX"></div>'
      + '</div>'
      + '<div class="two">'
      +   '<div><label>المحافظة</label><select id="mkGov">'+govOpts(window.getGov?window.getGov():'')+'</select></div>'
      +   '<div><label>القضاء</label><select id="mkDist"><option value="">اختر المحافظة أول</option></select></div>'
      + '</div>'
      + '<label>العنوان</label>'
      + '<input id="mkAddr" maxlength="120" placeholder="أقرب نقطة دالة">'
      + (cars
          ? (window.zfUploadMulti
              ? window.zfUploadMulti('mkImg', '', 'صور '+vehQ+' — لحد ٥ صور (اختياري)', 5)
              : '<label>روابط صور</label><input id="mkImg" placeholder="افصل بينهم بـ |">')
          : (window.zfUploadField
              ? window.zfUploadField('mkImg', '', 'صورة الإعلان (اختياري)')
              : '<label>رابط صورة</label><input id="mkImg" placeholder="https://...">'))
      + '<button class="dsend" id="mkSend">أرسل الإعلان</button>'
      + '<button class="admbtn ghost" id="mkCancel" style="margin-top:9px">رجوع للسوق</button>'
      + '</div>';

    var g = document.getElementById('mkGov'), d = document.getElementById('mkDist');
    function fillD(){
      var I = window.ZF_IRAQ || {}, list = I[g.value] || [];
      d.innerHTML = list.length
        ? '<option value="">اختر القضاء</option>' + list.map(function(x){
            return '<option>'+esc(x)+'</option>'; }).join('')
        : '<option value="">اختر المحافظة أول</option>';
    }
    g.addEventListener('change', fillD); fillD();
    if(state.cat) document.getElementById('mkCat').value = state.cat;

    /* لما يبدّل بين سيارات/دراجات نارية، نحدّث العنوان والحقول فوراً */
    if(cars){
      var catSel = document.getElementById('mkCat');
      var seg = document.getElementById('mkVeh');
      /* الافتراضي: لو داخل من فلتر معيّن ناخذه، وإلا «سيارات» */
      if(!catSel.value || (catSel.value !== 'سيارات' && catSel.value !== 'دراجات نارية'))
        catSel.value = (state.cat === 'دراجات نارية') ? 'دراجات نارية' : 'سيارات';
      function syncSeg(){
        if(!seg) return;
        seg.querySelectorAll('button').forEach(function(b){
          b.classList.toggle('on', b.dataset.v === catSel.value);
        });
      }
      var upd = function(){
        var isBike = catSel.value === 'دراجات نارية';
        var v = isBike ? 'دراجتك' : 'سيارتك';
        var q = isBike ? 'الدراجة' : 'السيارة';
        title().textContent = 'أضف ' + v;
        var lbl = document.getElementById('mkTitle');
        if(lbl){
          var prevLbl = lbl.previousElementSibling;
          if(prevLbl) prevLbl.textContent = 'شنو ' + q + '؟';
          lbl.placeholder = isBike ? 'مثلاً: هوندا CG ٢٠٢٠' : 'مثلاً: كيا سيراتو ٢٠١٦ فل';
        }
        var mkAddBtn = document.getElementById('mkSend');
        if(mkAddBtn) mkAddBtn.textContent = 'أرسل إعلان ' + q;
        syncSeg();
      };
      if(seg) seg.querySelectorAll('button').forEach(function(b){
        b.addEventListener('click', function(){ catSel.value = b.dataset.v; upd(); });
      });
      catSel.addEventListener('change', upd);
      upd();
    }
  }

  async function send(btn){
    var v = function(id){ var e=document.getElementById(id); return e ? e.value.trim() : ''; };
    if(!v('mkTitle')) { say('اكتب شنو الغرض'); return; }
    if(!v('mkPrice')) { say('لازم تكتب السعر'); return; }
    if(!v('mkPhone') && !v('mkWa')) { say('حط رقم هاتف أو واتساب'); return; }
    if(!linked()){ say('التطبيق مو مربوط بقاعدة البيانات'); return; }

    btn.disabled = true; btn.textContent = 'جاري الإرسال...';
    try{
      var row = {
        kind: 'بيع', category: v('mkCat') || 'كلشي وكلاشي',
        title: v('mkTitle'), body: v('mkBody'), price: v('mkPrice'),
        phone: v('mkPhone'), whatsapp: v('mkWa'),
        city: v('mkGov'), district: v('mkDist'), address: v('mkAddr'),
        image_url: v('mkImg'), status: 'بالانتظار'
      };
      var ac = new AbortController();
      var to = setTimeout(function(){ ac.abort(); }, 20000);   /* ما يعلّق أبداً */
      var r = await fetch(base()+'/rest/v1/market_items', {method:'POST', signal: ac.signal,
        headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+C().SUPABASE_KEY,
          'Content-Type':'application/json', Prefer:'return=representation'},
        body: JSON.stringify(row)});
      clearTimeout(to);
      if(!r.ok){
        var detail = '';
        try{
          var t = await r.text();
          try{ var j = JSON.parse(t); detail = j.message || j.hint || j.details || t; }
          catch(_){ detail = t; }
        }catch(_){}
        throw new Error('['+r.status+'] '+String(detail).slice(0,160));
      }
      try{
        var back = await r.json();
        if(back && back[0] && back[0].id && window.zfMine) window.zfMine(back[0].id);
      }catch(e){}
      say('وصل إعلانك ✓ تشوفه بالقائمة معلّم «بالانتظار» — ينشر للناس بعد موافقة المدير');
      paintList();
    }catch(e){
      var m = String(e && e.message || e);
      if(/abort/i.test(m)) m = 'السيرفر ما رد — تأكد من الانترنت';
      say('ما انرسل: ' + m);
      btn.disabled = false; btn.textContent = 'أرسل الإعلان';
    }
  }

  /* نلتف حول فتح الأقسام: "السوق" إله شاشته الخاصة */
  var orig = window.openCategory;
  window.openCategory = function(cat){
    if(cat !== 'السوق' && cat !== 'السيارات') return orig.apply(this, arguments);
    var bar_ = document.getElementById('govBar'), db = document.getElementById('distBar'),
        sb  = document.getElementById('catSearch');
    if(bar_) bar_.style.display = 'none';
    if(db)   db.classList.remove('show');
    if(sb)   sb.style.display = 'none';
    if(window.showScreen) window.showScreen('cat');
    /* نبدل الوضع ونصفّي الفلاتر لما ننتقل بين القسمين */
    var want = (cat === 'السيارات') ? 'سيارات' : 'سوق';
    if(state.mode !== want){ state.mode = want; state.cat = ''; state.gov = ''; }
    state.view='list';
    return paintList();
  };

  /* ---------- التفاوض على الإعلان ---------- */
  function when(t){
    if(!t) return '';
    var d = new Date(t), n = new Date(), m = Math.round((n-d)/60000);
    if(m < 1) return 'هسه';
    if(m < 60) return 'قبل '+m+' دقيقة';
    if(m < 1440) return 'قبل '+Math.round(m/60)+' ساعة';
    return 'قبل '+Math.round(m/1440)+' يوم';
  }

  function myName(v){
    try{ if(v!==undefined) localStorage.setItem('zf_name', v);
         return localStorage.getItem('zf_name') || ''; }catch(e){ return ''; }
  }

  async function loadChat(id){
    var host = document.getElementById('th'+id); if(!host) return;
    host.classList.add('open');
    host.innerHTML = '<div class="empty">جاري التحميل...</div>';
    var msgs = [];
    try{
      if(linked()){
        var r = await fetch(base()+'/rest/v1/market_chat?select=*&item_id=eq.'+id
          + '&order=created_at.asc&limit=100',
          {headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+C().SUPABASE_KEY}});
        if(r.ok) msgs = await r.json();
      }
    }catch(e){}
    host.innerHTML = (msgs.length
        ? msgs.map(function(m){
            return '<div class="msg"><b>'+esc(m.name||'زائر')+'</b>'
              + '<span>'+esc(m.body)+'</span><i>'+when(m.created_at)+'</i></div>'; }).join('')
        : '<div class="empty">ماكو تعليقات — اسأل عن السعر أو التفاصيل.</div>')
      + '<div class="chatform">'
      +   '<input class="nm" id="cn'+id+'" maxlength="24" placeholder="اسمك" value="'+esc(myName())+'">'
      +   '<input id="cb'+id+'" maxlength="300" placeholder="مثلاً: شكد آخر سعر؟">'
      +   '<button data-send="'+id+'">إرسال</button>'
      + '</div>';
  }

  async function sendChat(id, btn){
    var nm = document.getElementById('cn'+id), bd = document.getElementById('cb'+id);
    if(!bd || !bd.value.trim()){ say('اكتب رسالتك'); return; }
    if(!linked()){ say('التطبيق مو مربوط بقاعدة البيانات'); return; }
    btn.disabled = true;
    try{
      myName((nm.value||'').trim());
      var r = await fetch(base()+'/rest/v1/market_chat', {method:'POST',
        headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+C().SUPABASE_KEY,
          'Content-Type':'application/json', Prefer:'return=minimal'},
        body: JSON.stringify({item_id:Number(id), name:(nm.value||'').trim()||'زائر',
                              body:bd.value.trim()})});
      if(!r.ok) throw new Error(r.status);
      bd.value=''; await loadChat(id);
    }catch(e){ say('ما انرسلت الرسالة'); btn.disabled=false; }
  }

  document.addEventListener('click', function(e){
    var s = scr();
    if(!s || !s.classList.contains('open')) return;
    var ch = e.target.closest('[data-chat]');
    if(ch){
      var id = ch.getAttribute('data-chat');
      var host = document.getElementById('th'+id);
      if(host && host.classList.contains('open')){ host.classList.remove('open'); host.innerHTML=''; }
      else loadChat(id);
      return;
    }
    var sd = e.target.closest('[data-send]');
    if(sd){ sendChat(sd.getAttribute('data-send'), sd); return; }
    var c = e.target.closest('#mkChips button[data-c]');
    if(c){ state.cat = c.dataset.c || ''; paintList(); return; }
    var g = e.target.closest('#mkGovChips button[data-g]');
    if(g){ state.gov = g.dataset.g || ''; paintList(); return; }
    if(e.target.closest('#mkAdd'))    { paintForm(); return; }
    if(e.target.closest('#mkCancel')) { paintList(); return; }
    var snd = e.target.closest('#mkSend');
    if(snd){ send(snd); }
  });
})();
</script>


<script>
/* ============ البحث الذكي — يفهم اللهجة ويوصّلك للقسم ============ */
(function(){
  "use strict";

  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  async function smartSearch(q){
    q = (q||'').trim();
    if(q.length < 2) return {biz:[], mkt:[]};
var enc = encodeURIComponent('%'+q+'%');
   var URL = window.CONFIG.SUPABASE_URL, KEY = window.CONFIG.SUPABASE_KEY;
    var h = {apikey:KEY, Authorization:'Bearer '+KEY};
    var out = {biz:[], mkt:[]};
   try{
      var r1 = await fetch(URL+'/rest/v1/businesses?select=id,name,category,city,district'
        +'&or=(name.ilike.'+enc+',subtitle.ilike.'+enc+')'
        +'&status=eq.منشور&limit=6', {headers:h});
      if(r1.ok) out.biz = await r1.json();
    }catch(e){}
    try{
      var r2 = await fetch(URL+'/rest/v1/market_items?select=id,title,category,city,district'
        +'&or=(title.ilike.'+enc+',body.ilike.'+enc+')'
        +'&status=eq.معتمد&limit=6', {headers:h});
      if(r2.ok) out.mkt = await r2.json();
    }catch(e){}
    return out;
  }
  /* تطبيع عربي: يشيل التشكيل ويوحّد الألف والهاء والياء */
  function norm(s){
    return String(s||'').toLowerCase()
      .replace(/[\u064B-\u0652\u0640]/g,'')
      .replace(/[إأآا]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه')
      .replace(/[ؤئ]/g,'ء')
      .replace(/[^\u0600-\u06FFa-z0-9\s]/g,' ')
      .replace(/\s+/g,' ').trim();
  }

  /* نيّة المستخدم → وين نوديه. الكلمات باللهجة العراقية والفصحى */
  var INTENT = [
    {go:'المستشفيات والعيادات', tip:'تلگي أطباء وعيادات وأخصائيين',
     k:'دكتور طبيب دكتوره عياده مستشفى مستشفي صحه مرض مريض وجع الم اتعبت نفساني نفسيه اكتئاب قلق طبيبه اسنان سن عيون جلديه عظام اطفال نسائيه باطنيه قلب تحليل مختبر اشعه سونار ولاده جراحه تخدير'},
    {go:'الصيدليات', tip:'صيدليات وأدوية',
     k:'صيدليه صيدلي دواء ادويه علاج حبوب مرهم شراب فيتامين مضاد حيوي وصفه'},
    {go:'المطاعم', tip:'مطاعم وكافيهات وحلويات',
     k:'مطعم اكل جوعان جوع ياكل طعام غداء عشاء فطور رگي تشريب دولمه كباب مشاوي برگر بيتزا شاورما دجاج سمك مسگوف كافيه قهوه حلويات كيك عصير مشروب وجبه دليفري اكله'},
    {go:'الفنادق', tip:'فنادق وشقق ومنتجعات',
     k:'فندق نزل مبيت شقه فندقيه منتجع اوتيل غرفه حجز اقامه سياحه'},
    {go:'السيارات', tip:'بيع وشراء السيارات — كل المحافظات',
     k:'سياره سيارات مركبه عجله عربه بيع سياره اشتري سياره معرض سيارات كيا هيونداي تويوتا نيسان شفروليه فورد مرسيدس بي ام دبليو اوبل جينسز سوناتا النترا كورولا كامري كرولا برادو لاندكروزر بيك اب حمل شاحنه دراجه ناريه موتور سكوتر قطع غيار اطار اطارات صبغ حادث فل عادي اقساط'},
    {go:'السوق', tip:'بيع وشراء بين الناس',
     k:'بيع شراء اشتري ابيع مستعمل جديد سوق اعلان بضاعه موبايل ايفون سامسونگ حاسبه لابتوب طابعه بلايستيشن تلفزيون ثلاجه مبرده طباخه غساله اثاث كنفه سرير سياره درابزين دراجه قطع غيار اطار مولده جنراتور ذهب ساعه ملابس حذاء لعبه كتاب'},
    {go:'الإيجارات والعقارات', tip:'بيوت وشقق وأراضي للإيجار والبيع',
     k:'ايجار اجار بيت دار شقه عقار ارض قطعه محل مخزن كراج للايجار للبيع عماره سكن'},
    {go:'الوظائف', tip:'وظائف وفرص شغل',
     k:'وظيفه شغل شغله عمل تعيين توظيف مطلوب موظف عامل راتب سيره ذاتيه فرصه دوام'},
    {go:'الخدمات', tip:'تصليح وصيانة وخدمات عامة',
     k:'تصليح صيانه تركيب مصلح كهربائي كهرباء سباك نجار حداد مبرد تكييف غساله ثلاجه موبايل شاشه برمجه تصميم طباعه استنساخ نقل عفش تنظيف حلاق صالون خياط'},
    {go:'سيارتي تعطلت', tip:'كراجات وسحب وتصليح سيارات',
     k:'سياره تعطلت عطل كراج ميكانيك بنجر سحب ونش بطريه اطار كفر تصليح سيارات صبغ سمكري'},
    {go:'الوقود', tip:'محطات وقود وغاز',
     k:'بنزين وقود گاز غاز محطه نفط ديزل كاز عبوه اسطوانه'},
    {go:'الطاقة الشمسية', tip:'منظومات طاقة شمسية',
     k:'طاقه شمسيه الواح بطاريات انفرتر منظومه كهرباء شمس سولار'},
    {go:'الصالات الرياضية', tip:'صالات وأندية رياضية',
     k:'جم نادي رياضه صاله تمارين حديد لياقه كمال اجسام ملعب سباحه'},
    {go:'التعليم', tip:'مدارس ومعاهد ودورات',
     k:'مدرسه معهد جامعه دراسه دوره تعليم استاذ مدرس خصوصي كورس انگليزي حاسوب روضه تدريس امتحان'},
    {go:'الزراعة', tip:'زراعة ومستلزماتها',
     k:'زراعه مزرعه بذور سماد شتلات نخل حيوانات مواشي اغنام دواجن بيطري مبيدات ري'},
    {go:'الطوارئ', tip:'إسعاف وإطفاء وشرطة',
     k:'طوارئ اسعاف اطفاء شرطه حريق حادث نجده خطر بلاغ امن'}
  ].map(function(x){ x.set = norm(x.k).split(' '); return x; });

  var box = document.getElementById('search');
  if(!box) return;
  var panel = document.createElement('div');
  panel.className = 'menu';
  panel.style.cssText = 'padding:0 14px 6px;display:none';
  panel.id = 'smartHits';
  box.parentNode.parentNode.insertBefore(panel, box.parentNode.nextSibling);

  function score(words, s){
    var n = 0;
    words.forEach(function(w){
      if(w.length < 2) return;
      s.set.forEach(function(t){
        if(t === w) n += 3;
        else if(t.length > 3 && w.length > 3 && (t.indexOf(w) === 0 || w.indexOf(t) === 0)) n += 2;
      });
    });
    return n;
  }

  function run(){
    var q = norm(box.value);
    if(q.length < 2){ panel.style.display='none'; panel.innerHTML=''; return; }
    var words = q.split(' ');
    var hits = INTENT.map(function(s){ return {s:s, n:score(words, s)}; })
                     .filter(function(x){ return x.n > 0; })
                     .sort(function(a,b){ return b.n - a.n; })
                     .slice(0,3);
    if(!hits.length){
      var _q = box.value.trim();
      panel.innerHTML = '<div class="about" style="margin:0">جاري البحث…</div>';
      panel.style.display='';
      smartSearch(_q).then(function(res){
        if(box.value.trim() !== _q) return;
        var out = '';
        res.biz.forEach(function(b){
      out += '<button class="nrow zf-res" data-cat="'+esc(b.category)+'">'
              + '<span class="mt">🏪 <b>'+esc(b.name)+'</b><small>'
              + esc([b.district,b.city].filter(Boolean).join(' – '))+'</small></span>'
              + '<span class="arrow">‹</span></button>';
          });
          res.mkt.forEach(function(m){
            out += '<button class="nrow zf-res" data-cat="السوق">'
              + '<span class="mt">📢 <b>'+esc(m.title)+'</b><small>إعلان بالسوق • '
              + esc([m.district,m.city].filter(Boolean).join(' – '))+'</small></span>'
              + '<span class="arrow">‹</span></button>';
        });
        if(!out){
          out = '<div class="about" style="margin:0">ما لگينا شي يناسب «'+esc(_q)+'».<br>'
            + 'جرّب كلمة أوضح، أو دوّر بـ<b> السوق </b>— بيه قسم «كلشي وكلاشي» يشمل كل شي.</div>';
        }
        panel.innerHTML = out;
        panel.style.display='';
      });
      return;
    }
    panel.innerHTML = hits.map(function(h){
      return '<button class="mrow" data-cat="'+esc(h.s.go)+'" style="margin-bottom:8px">'
        + '<span class="mi">🔎</span>'
        + '<span class="mt">'+esc(h.s.go)+'<small>'+esc(h.s.tip)+'</small></span>'
        + '<span class="arrow">‹</span></button>';
    }).join('');
    panel.style.display='';
  }

  box.addEventListener('input', run);
  box.addEventListener('focus', run);

  panel.addEventListener('click', function(e){
    var b = e.target.closest('[data-cat]');
    if(!b) return;
    box.value = '';
    panel.style.display='none'; panel.innerHTML='';
    if(window.zfResetTiles) window.zfResetTiles();
    location.hash = '#/' + encodeURIComponent(b.dataset.cat);
  });

  document.addEventListener('click', function(e){
    if(!panel.contains(e.target) && e.target !== box){
      panel.style.display='none';
    }
  });
})();
</script>


<script>
/* ============ دزّ إشعار رنّة لكل المستخدمين عبر دالة السيرفر ============ */
window.zfPush = async function(title, body){
  try{
    var c = window.CONFIG || {};
    if(!c.SUPABASE_URL || !c.SUPABASE_KEY) return;
    await fetch(c.SUPABASE_URL.replace(/\/$/,'') + '/functions/v1/send-push', {
      method:'POST',
      headers:{ 'Content-Type':'application/json',
                apikey:c.SUPABASE_KEY, Authorization:'Bearer '+c.SUPABASE_KEY },
      body: JSON.stringify({ title: title || 'من زاخو للفاو', body: body || '' })
    });
  }catch(e){ /* الدالة مو منشورة بعد — نتجاهل */ }
};

/* ============ الإشعارات — جديد الدليل والسوق وردود إعلاناتك ============ */
(function(){
  "use strict";
  var C = function(){ return window.CONFIG||{}; };
  var linked = function(){ var c=C(); return !!(c.SUPABASE_URL && c.SUPABASE_KEY); };
  var base = function(){ return C().SUPABASE_URL.replace(/\/$/,''); };
  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  function ls(k, v){
    try{ if(v!==undefined){ localStorage.setItem(k, v); return v; }
         return localStorage.getItem(k); }catch(e){ return null; }
  }
  /* إعلانات السوق اللي نشرها صاحب الجهاز — حتى نوصله ردودها */
  window.zfMine = function(id){
    var a = [];
    try{ a = JSON.parse(ls('zf_mine')||'[]') || []; }catch(e){ a = []; }
    if(id && a.indexOf(id) < 0){ a.push(id); ls('zf_mine', JSON.stringify(a.slice(-40))); }
    return a;
  };

  function when(t){
    if(!t) return '';
    var d = new Date(t), m = Math.round((Date.now()-d)/60000);
    if(m < 1) return 'هسه';
    if(m < 60) return 'قبل '+m+' دقيقة';
    if(m < 1440) return 'قبل '+Math.round(m/60)+' ساعة';
    if(m < 20160) return 'قبل '+Math.round(m/1440)+' يوم';
    return d.toLocaleDateString('ar-IQ');
  }

  async function get(path){
    if(!linked()) return [];
    try{
      var r = await fetch(base()+'/rest/v1/'+path,
        {headers:{apikey:C().SUPABASE_KEY, Authorization:'Bearer '+C().SUPABASE_KEY}});
      return r.ok ? await r.json() : [];
    }catch(e){ return []; }
  }

  async function build(){
    var mine = window.zfMine();
    var jobs = [
      get('businesses?select=id,name,category,city,district,created_at&active=eq.true'
          + '&order=created_at.desc&limit=15'),
      get('market_items?select=id,title,price,category,created_at&status=eq.'
          + encodeURIComponent('معتمد') + '&order=created_at.desc&limit=15'),
      mine.length
        ? get('market_chat?select=id,item_id,name,body,created_at&item_id=in.('
              + mine.join(',') + ')&order=created_at.desc&limit=20')
        : Promise.resolve([]),
      get('ads?select=id,title,body,created_at&order=created_at.desc&limit=15')
    ];
    var res = await Promise.all(jobs);
    var out = [];

    res[0].forEach(function(b){
      out.push({key:'b'+b.id, type:'biz', id:b.id, t:b.created_at, icon:'🏪', go:b.category,
        head:'محل جديد بالدليل',
        body: b.name + (b.district||b.city ? ' — ' + [b.district,b.city].filter(Boolean).join('، ') : '')});
    });
    res[1].forEach(function(m){
      out.push({key:'m'+m.id, type:'mkt', id:m.id, t:m.created_at, icon:'🛒', go:'السوق',
        head:'إعلان جديد بالسوق',
        body: m.title + ' — ' + (m.price||'')});
    });
    res[2].forEach(function(c){
      out.push({key:'c'+c.id, type:'mkt', id:c.item_id, t:c.created_at, icon:'💬', go:'السوق',
        head:'رد على إعلانك',
        body:(c.name||'زائر') + ': ' + c.body});
    });
    (res[3]||[]).forEach(function(a){
      out.push({key:'a'+(a.id||a.created_at), type:'ad', id:a.id, t:a.created_at, icon:'📢', go:'ads',
        head:'عرض / خبر جديد',
        body:(a.title||'') + (a.body ? ' — ' + a.body : '')});
    });

    out.sort(function(a,b){ return new Date(b.t) - new Date(a.t); });
    return out.slice(0, 40);
  }

  /* مجموعة الإشعارات المقروءة — محفوظة بالـ localStorage */
  function readSet(){
    try{ return new Set(JSON.parse(ls('zf_read') || '[]')); }catch(e){ return new Set(); }
  }
  function markAllRead(list){
    var s = readSet();
    list.forEach(function(x){ if(x.key) s.add(x.key); });
    /* نحوّل Set لمصفوفة صح (Array.from) — نحتفظ بآخر 500 */
    var arr = Array.from(s).slice(-500);
    try{ ls('zf_read', JSON.stringify(arr)); }catch(e){}
  }
  function unseen(list){
    var s = readSet();
    return list.filter(function(x){ return x.key && !s.has(x.key); }).length;
  }

  function setBadge(n){
    ['nBadge','nBadge2'].forEach(function(id){
      var el = document.getElementById(id);
      if(!el) return;
      if(n > 0){
        el.textContent = n > 99 ? '99+' : String(n);
        el.hidden = false;
        el.removeAttribute('style');
      } else {
        el.textContent = '';
        el.hidden = true;
        el.style.display = 'none';
      }
    });
  }

  window.openNotif = async function(){
    var box = document.getElementById('notifBody'),
        cnt = document.getElementById('notifCount');
    if(!box) return;
    setBadge(0);   /* تنطفي فوراً */
    window.__notifOpen = true;
    box.innerHTML = '<div class="state"><div class="spin"></div>جاري التحميل</div>';
    var list = await build();

    /* نحسب الجديد (غير المقروء) قبل ما نعلّمهم مقروئين */
    var s = readSet();
    var fresh = list.filter(function(x){ return x.key && !s.has(x.key); }).length;
    if(cnt) cnt.textContent = list.length
      ? (fresh ? fresh + ' جديد من ' + list.length : list.length + ' إشعار')
      : '';

    box.innerHTML = list.length
      ? '<div class="notifs">' + list.map(function(x){
          var isNew = x.key && !s.has(x.key);
          return '<button class="nrow'+(isNew?' new':'')+'" data-cat="'+esc(x.go)+'" data-ntype="'+esc(x.type||'')+'" data-nid="'+esc(x.id||'')+'">'
            + '<span class="ni">'+x.icon+'</span>'
            + '<span class="nt"><b>'+esc(x.head)+'</b>'
            +   '<small>'+esc(x.body)+'</small>'
            +   '<i>'+when(x.t)+'</i></span>'
            + '</button>';
        }).join('') + '</div>'
      : '<div class="state"><b>ماكو إشعارات بعد</b>'
        + 'راح توصلك هنا المحلات الجديدة، إعلانات السوق، وردود الناس على إعلاناتك.</div>';

    /* نعلّم كل الإشعارات المجلوبة كمقروءة ونحفظها بالـ localStorage — ما ترجع تظهر */
    markAllRead(list);
    setBadge(0);
  };

  /* يفتح تفاصيل الإعلان المقصود من الإشعار مباشرة (مع فحص إذا انحذف) */
  async function openNotifTarget(type, id, cat){
    var toast = window.showToast || window.alert;
    if(!id){ if(cat) location.hash = '#/' + encodeURIComponent(cat); return; }
    var table = (type==='mkt') ? 'market_items' : (type==='ad' ? 'ads' : 'businesses');
    try{
      var rows = await get(table+'?select=*&id=eq.'+encodeURIComponent(id)+'&limit=1');
      if(!rows || !rows.length){ toast('هذا الإعلان غير متاح حالياً'); return; }
      var x = rows[0];
      /* لو المحل غير مفعّل (انحذف من العرض) */
      if(table==='businesses' && x.active===false){ toast('هذا الإعلان غير متاح حالياً'); return; }
      var key = (type==='mkt'?'m':(type==='ad'?'a':'b')) + x.id;
      window.__zfReg = window.__zfReg || {}; window.__zfReg[key] = x;
      if(window.zfOpenDetail) window.zfOpenDetail(key);
      else if(cat) location.hash = '#/' + encodeURIComponent(cat);
    }catch(e){ toast('هذا الإعلان غير متاح حالياً'); }
  }

  document.addEventListener('click', function(e){
    /* لو ضغط جرس الإشعارات، نصفّر الرقم */
    var bell = e.target.closest('[data-go="notif"]');
    if(bell){ setTimeout(function(){ if(window.openNotif) window.openNotif(); }, 30); }
    var scr = document.getElementById('notifScreen');
    if(!scr || !scr.classList.contains('open')) return;
    var b = e.target.closest('.nrow');
    if(b) openNotifTarget(b.dataset.ntype, b.dataset.nid, b.dataset.cat);
  });

  /* فحص صامت أول ما يفتح التطبيق حتى تطلع الشارة */
  async function refreshBadge(){
    try{ setBadge(unseen(await build())); }catch(e){}
  }
  setTimeout(refreshBadge, 900);
  /* يعيد الفحص لما يرجع للتطبيق بعد ما يتركه */
  document.addEventListener('visibilitychange', function(){
    if(!document.hidden) refreshBadge();
  });
  window.zfRefreshBadge = refreshBadge;
})();
</script>


<script>
/* ============ رفع الصور — بديل روابط الصور بكل التطبيق ============ */
(function(){
  "use strict";
  var C = function(){ return window.CONFIG||{}; };
  var base = function(){ return (C().SUPABASE_URL||'').replace(/\/$/,''); };
  var tok  = function(){ return (window.zfToken && window.zfToken()) || C().SUPABASE_KEY; };
  var tokFresh = async function(){
    if(window.zfFresh){ var t = await window.zfFresh(); if(t) return t; }
    return tok(); };
  var say  = function(m){ (window.showToast||function(x){alert(x)})(m); };
  var BUCKET = 'photos';
  var MAXPX = 1280, QUALITY = 0.82, MAXMB = 8;

  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  /* حقل رفع جاهز — نفس الـ id يبقى حتى الكود القديم يقرا القيمة عادي */
  window.zfUploadField = function(id, current, label){
    current = current || '';
    return '<label>' + esc(label || 'صورة (اختياري)') + '</label>'
      + '<div class="upl" data-uplwrap="'+id+'">'
      +   '<input type="hidden" id="'+id+'" value="'+esc(current)+'">'
      +   '<label class="uplbtn">📷 اختر صورة من جهازك'
      +     '<input type="file" accept="image/*" data-upl="'+id+'" hidden>'
      +   '</label>'
      +   '<div class="uplbox" data-uplbox="'+id+'">'
      +     (current ? '<img src="'+esc(current)+'" alt=""><button type="button" class="uplx" data-uplx="'+id+'">✕</button>' : '')
      +   '</div>'
      +   '<div class="uplmsg" data-uplmsg="'+id+'"></div>'
      + '</div>';
  };

  /* حقل صور متعددة — يخزن الروابط بنفس الحقل مفصولة بـ " | " */
  window.zfUploadMulti = function(id, current, label, max){
    max = max || 5;
    var list = String(current||'').split('|').map(function(x){ return x.trim(); }).filter(Boolean);
    return '<label>' + esc(label || 'صور (اختياري)') + '</label>'
      + '<div class="upl" data-uplwrap="'+id+'" data-multi="'+max+'">'
      +   '<input type="hidden" id="'+id+'" value="'+esc(list.join(' | '))+'">'
      +   '<label class="uplbtn">📷 أضف صورة — لحد '+max+' صور'
      +     '<input type="file" accept="image/*" data-upl="'+id+'" multiple hidden>'
      +   '</label>'
      +   '<div class="uplgrid" data-uplgrid="'+id+'">' + list.map(function(u,i){
              return '<div class="uplcell"><img src="'+esc(u)+'" alt="">'
                   + '<button type="button" class="uplx" data-uplrm="'+id+'" data-i="'+i+'">✕</button></div>';
            }).join('') + '</div>'
      +   '<div class="uplmsg" data-uplmsg="'+id+'"></div>'
      + '</div>';
  };

  function multiGet(id){
    var h = document.getElementById(id);
    return String(h && h.value || '').split('|').map(function(x){ return x.trim(); }).filter(Boolean);
  }
  function multiSet(id, arr){
    var h = document.getElementById(id);
    if(h) h.value = arr.join(' | ');
    var g = document.querySelector('[data-uplgrid="'+id+'"]');
    if(g) g.innerHTML = arr.map(function(u,i){
      return '<div class="uplcell"><img src="'+esc(u)+'" alt="">'
           + '<button type="button" class="uplx" data-uplrm="'+id+'" data-i="'+i+'">✕</button></div>';
    }).join('');
  }
  window.zfMultiSet = multiSet;

  /* تصغير الصورة قبل الرفع — يوفّر باقة المستخدم ومساحة السيرفر */
  function shrink(file){
    return new Promise(function(res, rej){
      var url = URL.createObjectURL(file);
      var img = new Image();
      img.onload = function(){
        URL.revokeObjectURL(url);
        var w = img.naturalWidth, h = img.naturalHeight;
        var s = Math.min(1, MAXPX / Math.max(w, h));
        var cv = document.createElement('canvas');
        cv.width  = Math.max(1, Math.round(w * s));
        cv.height = Math.max(1, Math.round(h * s));
        var cx = cv.getContext('2d');
        cx.fillStyle = '#fff'; cx.fillRect(0, 0, cv.width, cv.height);
        cx.drawImage(img, 0, 0, cv.width, cv.height);
        cv.toBlob(function(b){ b ? res(b) : rej(new Error('convert')); }, 'image/jpeg', QUALITY);
      };
      img.onerror = function(){ URL.revokeObjectURL(url); rej(new Error('read')); };
      img.src = url;
    });
  }

  async function upload(blob){
    var name = 'u' + Date.now() + Math.random().toString(36).slice(2,8) + '.jpg';
    var r = await fetch(base()+'/storage/v1/object/'+BUCKET+'/'+name, {
      method:'POST',
      headers:{ apikey:C().SUPABASE_KEY, Authorization:'Bearer '+(await tokFresh()),
                'Content-Type':'image/jpeg', 'x-upsert':'false' },
      body: blob });
    if(!r.ok){
      var t=''; try{ t=(await r.text()).slice(0,120); }catch(e){}
      throw new Error(r.status+' '+t);
    }
    return base()+'/storage/v1/object/public/'+BUCKET+'/'+name;
  }
  window.zfUploadBlob = upload;

  function msg(id, text, bad){
    var m = document.querySelector('[data-uplmsg="'+id+'"]');
    if(m){ m.textContent = text || ''; m.className = 'uplmsg' + (bad ? ' bad' : ''); }
  }
  function preview(id, url){
    var box = document.querySelector('[data-uplbox="'+id+'"]');
    if(box) box.innerHTML = url
      ? '<img src="'+esc(url)+'" alt=""><button type="button" class="uplx" data-uplx="'+id+'">✕</button>' : '';
  }

  document.addEventListener('change', async function(e){
    var inp = e.target.closest('input[type="file"][data-upl]');
    if(!inp) return;
    var id = inp.dataset.upl;
    var files = inp.files ? Array.prototype.slice.call(inp.files) : [];
    inp.value = '';
    if(!files.length) return;
    if(!base() || !C().SUPABASE_KEY){ msg(id,'التطبيق مو مربوط بقاعدة البيانات',1); return; }

    var wrap  = document.querySelector('[data-uplwrap="'+id+'"]');
    var multi = wrap && wrap.dataset.multi ? parseInt(wrap.dataset.multi,10) : 0;

    if(!multi){
      var file = files[0];
      if(!/^image\//.test(file.type)){ msg(id,'لازم تختار صورة',1); return; }
      if(file.size > MAXMB*1024*1024){ msg(id,'الصورة كبيرة — أقصى حجم '+MAXMB+' ميغا',1); return; }
      msg(id, 'جاري رفع الصورة...');
      try{
        var url = await upload(await shrink(file));
        var hid = document.getElementById(id);
        if(hid) hid.value = url;
        preview(id, url);
        msg(id, 'انرفعت الصورة ✓');
      }catch(err){ msg(id, 'ما انرفعت — ' + (err && err.message ? err.message : 'تأكد من الانترنت'), 1); }
      return;
    }

    var have = multiGet(id);
    var room = multi - have.length;
    if(room <= 0){ msg(id, 'وصلت للحد الأقصى '+multi+' صور', 1); return; }
    files = files.slice(0, room);

    var done = 0, failed = 0;
    for(var i = 0; i < files.length; i++){
      var f = files[i];
      if(!/^image\//.test(f.type) || f.size > MAXMB*1024*1024){ failed++; continue; }
      msg(id, 'جاري رفع الصورة ' + (done+1) + ' من ' + files.length + '...');
      try{
        var u = await upload(await shrink(f));
        have.push(u); multiSet(id, have); done++;
      }catch(err){ failed++; }
    }
    msg(id, failed ? ('انرفعت ' + done + ' — وفشلت ' + failed) : ('انرفعت ' + done + ' صورة ✓'), failed ? 1 : 0);
  });

  document.addEventListener('click', function(e){
    var rm = e.target.closest('[data-uplrm]');
    if(rm){
      e.preventDefault();
      var rid = rm.dataset.uplrm, arr = multiGet(rid);
      arr.splice(parseInt(rm.dataset.i,10), 1);
      multiSet(rid, arr); msg(rid, '');
      return;
    }
    var x = e.target.closest('[data-uplx]');
    if(!x) return;
    e.preventDefault();
    var id = x.dataset.uplx, hid = document.getElementById(id);
    if(hid) hid.value = '';
    preview(id, ''); msg(id, '');
  });

  /* عارض الصورة بالحجم الكامل */
  window.zfLightbox = function(src){
    var lb = document.getElementById('zfLB');
    if(!lb){
      lb = document.createElement('div');
      lb.id = 'zfLB'; lb.className = 'zfLB';
      lb.innerHTML = '<img alt=""><button type="button" aria-label="اغلاق">✕</button>';
      document.body.appendChild(lb);
      lb.addEventListener('click', function(){ lb.classList.remove('open'); });
    }
    lb.querySelector('img').src = src;
    lb.classList.add('open');
  };
  document.addEventListener('click', function(e){
    var g = e.target.closest('.mkgal img');
    if(g) window.zfLightbox(g.getAttribute('src'));
  });
})();
</script>


<script>
/* ============ شاشة تفاصيل الإعلان ============ */
(function(){
  window.__zfReg = window.__zfReg || {};
  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  window.zfCloseDetail = function(){
    var el = document.getElementById('zfDtl'); if(el) el.remove();
  };

  window.zfOpenDetail = function(key){
    var x = window.__zfReg[key]; if(!x) return;
    var pics = String(x.image_url||'').split('|').map(function(u){return u.trim();}).filter(Boolean);
    var place = [x.district||x.address, x.city].filter(Boolean).join(' — ');
    var title = x.title || x.name || 'إعلان';
    var price = x.price || '';
    var body  = x.body || x.subtitle || x.desc || '';
    var phone = x.phone || '';
    var wa    = x.whatsapp || '';
    var cat   = x.category || '';

    var gal = pics.length
      ? '<div class="dtl-gal">' + pics.map(function(u){ return '<img src="'+esc(u)+'" alt="" loading="lazy">'; }).join('') + '</div>'
      : '';

    var acts = '';
    if(phone) acts += '<a class="dtl-btn call" href="tel:'+esc(phone)+'">📞 اتصال</a>';
    if(wa)    acts += '<a class="dtl-btn wa" href="https://wa.me/'+esc(wa)+'">💬 واتساب</a>';
    acts += '<button type="button" class="dtl-btn shr" onclick="window.zfShareDetail(\''+esc(key)+'\')">📤 مشاركة</button>';

    var html = '<div class="dtl-overlay" id="zfDtl">'
      + '<div class="dtl-card">'
      +   '<button class="dtl-close" onclick="window.zfCloseDetail()">✕</button>'
      +   gal
      +   '<div class="dtl-info">'
      +     '<h2>'+esc(title)+'</h2>'
      +     (price ? '<div class="dtl-price">'+esc(price)+'</div>' : '')
      +     (cat ? '<div class="dtl-meta">🏷️ '+esc(cat)+'</div>' : '')
      +     (place ? '<div class="dtl-meta">📍 '+esc(place)+'</div>' : '')
      +     (phone ? '<div class="dtl-meta">📞 '+esc(phone)+'</div>' : '')
      +     (body ? '<p class="dtl-desc">'+esc(body)+'</p>' : '')
      +     '<div class="dtl-acts">'+acts+'</div>'
      +   '</div>'
      + '</div></div>';
    var wrap = document.createElement('div'); wrap.innerHTML = html;
    document.body.appendChild(wrap.firstElementChild);
    var ov = document.getElementById('zfDtl');
    ov.addEventListener('click', function(e){ if(e.target.id==='zfDtl') window.zfCloseDetail(); });
  };

  window.zfShareDetail = function(key){
    var x = window.__zfReg[key]; if(!x) return;
    var title = x.title || x.name || 'من زاخو للفاو';
    var place = [x.district||x.address, x.city].filter(Boolean).join(' — ');
    var lines = ['📢 '+title];
    if(x.price) lines.push('💰 '+x.price);
    if(place) lines.push('📍 '+place);
    if(x.phone) lines.push('📞 '+x.phone);
    lines.push(''); lines.push('شفته بتطبيق «من زاخو للفاو»:');
    var url='https://square-tree-80ed.minbalad2020.workers.dev/';
    var text=lines.join('\n');
    try{ if(navigator.share){ navigator.share({title:title,text:text,url:url}); return; } }catch(e){}
    try{ navigator.clipboard.writeText(text+'\n'+url); alert('تم نسخ الإعلان'); }catch(e){ alert(text+'\n'+url); }
  };

  /* الضغط على أي إعلان يفتح تفاصيله (نتجاهل الأزرار والروابط) */
  document.addEventListener('click', function(e){
    if(e.target.closest('button, a, input, textarea, select, .mfav, .zshare, .fav, .shr, .chatbtn, .thread, .mkgal')) return;
    var mk = e.target.closest('.mkitem[data-mid]');
    if(mk && mk.dataset.mid){ window.zfOpenDetail('m'+mk.dataset.mid); return; }
    var bz = e.target.closest('.biz[data-bid]');
    if(bz && bz.dataset.bid){ window.zfOpenDetail('b'+bz.dataset.bid); return; }
  });
})();
</script>

</body>
</html>

"""

components.html(html_code, height=1000, scrolling=True)