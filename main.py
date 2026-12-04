<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="theme-color" content="#0b1220">
<title>空气问答 · 守护地球</title>
<style>
  :root{
    --panel:#101a2acc; --line:#2a3a55;
    --teal:#22d3ee; --cyan:#38bdf8; --good:#4ade80; --warn:#fbbf24; --bad:#f87171; --purple:#a855f7; --gold:#f59e0b;
    --txt:#e8eef7; --dim:#9fb0c6;
    --safe-t:env(safe-area-inset-top,0px); --safe-b:env(safe-area-inset-bottom,0px);
  }
  *{box-sizing:border-box;-webkit-tap-highlight-color:transparent;}
  html,body{margin:0;height:100%;overflow:hidden;background:#05080f;color:var(--txt);
    font-family:-apple-system,BlinkMacSystemFont,"PingFang SC","Hiragino Sans GB","Microsoft YaHei",system-ui,sans-serif;
    -webkit-user-select:none;user-select:none;}
  #app{position:fixed;inset:0;overflow:hidden;}
  .screen{position:absolute;inset:0;display:none;overflow-y:auto;-webkit-overflow-scrolling:touch;}
  .screen.active{display:flex;flex-direction:column;}
  .wrap{width:100%;max-width:900px;margin:auto;padding:calc(16px + var(--safe-t)) 16px calc(20px + var(--safe-b));}
  h1{font-size:24px;margin:0 0 6px;}
  .sub{color:var(--dim);font-size:13.5px;line-height:1.7;}
  .rules{background:var(--panel);border:1px solid #ffffff1a;border-radius:16px;padding:14px 16px;margin:14px 0;font-size:14px;line-height:1.9;}
  .rules b{color:var(--teal);}
  .btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;border:none;border-radius:14px;padding:13px 20px;font-size:16px;font-weight:700;color:#06121c;
    background:linear-gradient(135deg,#7dd3fc,#22d3ee);box-shadow:0 6px 18px #22d3ee33;cursor:pointer;transition:transform .08s;}
  .btn:active{transform:scale(.97);}
  .btn.ghost{background:#1b2740;color:var(--txt);border:1px solid #ffffff24;box-shadow:none;}
  .btn.wide{width:100%;}
  .btn:disabled{opacity:.45;cursor:not-allowed;}
  .row{display:flex;gap:10px;flex-wrap:wrap;}

  /* ===== HUD ===== */
  #qTop{display:flex;gap:8px;justify-content:space-between;flex-wrap:wrap;padding:calc(10px + var(--safe-t)) 12px 4px;max-width:900px;margin:0 auto;width:100%;}
  .chip{background:var(--panel);border:1px solid #ffffff1a;border-radius:14px;padding:7px 12px;font-size:12.5px;color:var(--dim);white-space:nowrap;}
  .chip b{color:var(--txt);font-size:15px;}
  .chip.warn b{color:var(--warn);} .chip.bad b{color:var(--bad);}
  #qShieldChip{display:none;color:#7dd3fc;border-color:#38bdf855;}
  #btnSpinInline{display:none;}

  /* ===== 答题主体 ===== */
  #qBody{display:flex;gap:18px;flex-wrap:wrap;align-items:flex-start;max-width:900px;margin:0 auto;width:100%;padding:6px 12px 20px;flex:1;}
  #earthPanel{flex:0 0 216px;display:flex;flex-direction:column;align-items:center;gap:10px;}
  #earthWrap{position:relative;width:208px;height:208px;}
  #earth{width:208px;height:208px;display:block;filter:drop-shadow(0 10px 26px #0008);}
  #earthHint{font-size:12.5px;color:var(--dim);text-align:center;}
  #earthHint b{color:var(--good);}
  .stain{opacity:0;transform:scale(.3);transform-box:fill-box;transform-origin:center;transition:opacity .9s ease,transform 1.1s cubic-bezier(.2,.7,.3,1);}
  .stain.on{opacity:.82;transform:scale(1);}
  #earthWrap.dead #earth{filter:drop-shadow(0 0 22px #f8717155) grayscale(.55) brightness(.72);}
  #smogOverlay{opacity:0;transition:opacity 1s ease;}
  .crack{opacity:0;transition:opacity .8s ease;} #earthWrap.dead .crack{opacity:.9;}

  #qPanel{flex:1 1 320px;min-width:260px;}
  #qText{font-size:19px;font-weight:700;line-height:1.5;margin:4px 0 14px;min-height:52px;}
  #qOptions{display:flex;flex-direction:column;gap:10px;}
  .opt{display:flex;align-items:center;gap:12px;text-align:left;background:#1b2740e6;border:1px solid #ffffff1f;border-radius:15px;padding:14px 15px;
    color:var(--txt);font-size:15.5px;line-height:1.4;cursor:pointer;transition:transform .08s,background .2s,border .2s;}
  .opt:active{transform:scale(.985);}
  .opt .k{flex:0 0 26px;height:26px;border-radius:8px;background:#0e1726;border:1px solid #ffffff22;display:flex;align-items:center;justify-content:center;font-size:13px;color:var(--dim);}
  .opt.right{background:#14532de6;border-color:#4ade8088;}
  .opt.wrong{background:#7f1d1de6;border-color:#f8717188;}
  .opt:disabled{opacity:.85;}
  #qFeedback{margin-top:12px;font-size:13.5px;line-height:1.7;color:var(--dim);min-height:22px;}

  /* 计时条（地球下方） */
  #timeBarWrap{width:208px;height:6px;border-radius:6px;background:#ffffff1f;overflow:hidden;}
  #timeBar{height:100%;width:100%;background:var(--teal);transition:width .95s linear,background .3s;}

  /* ===== 结果页 ===== */
  #resTitle{font-size:26px;font-weight:800;margin:6px 0 2px;}
  #resVerdict{font-size:46px;margin:6px 0;}
  #resSub{color:var(--dim);font-size:14px;line-height:1.7;}
  .statGrid{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:16px 0;}
  .statCell{background:var(--panel);border:1px solid #ffffff1a;border-radius:14px;padding:12px 14px;}
  .statCell .k{font-size:11.5px;color:var(--dim);} .statCell .v{font-size:20px;font-weight:800;margin-top:2px;}
  .titleCard{background:linear-gradient(135deg,#1e293b,#0f172a);border:1px solid #22d3ee55;border-radius:18px;padding:18px;text-align:center;margin:10px 0;}
  .titleCard .tk{font-size:12px;color:var(--dim);letter-spacing:2px;} .titleCard .tv{font-size:24px;font-weight:800;color:var(--teal);margin-top:6px;}

  /* ===== 抽卡 ===== */
  #wheel{width:280px;height:280px;display:block;margin:6px auto;}
  #medalResult{margin-top:8px;}
  .medalCard{background:#0f172ae6;border:2px solid var(--line);border-radius:18px;padding:16px;text-align:center;}
  .medalIcon{font-size:44px;}
  .medalRarity{font-size:13px;font-weight:700;margin-top:2px;}
  .medalName{font-size:20px;font-weight:800;margin-top:6px;}
  .medalDesc{font-size:12.5px;color:var(--dim);margin-top:6px;line-height:1.6;}

  /* ===== 奖牌册 ===== */
  #bookFilters{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0;}
  #bookFilters button{background:#1b2740;border:1px solid #ffffff24;color:var(--txt);border-radius:10px;padding:6px 12px;font-size:13px;cursor:pointer;}
  #bookFilters button.on{background:var(--teal);color:#06121c;border-color:var(--teal);font-weight:700;}
  #bookGrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:8px;}
  .gItem{background:#131c2e;border:1px solid #ffffff14;border-radius:12px;padding:9px 6px;font-size:12px;text-align:center;color:var(--dim);display:flex;flex-direction:column;gap:3px;align-items:center;}
  .gItem.owned{color:var(--txt);border-color:#ffffff30;background:#17233a;}
  .gItem .rn{font-size:11px;} .gItem .gi{font-size:20px;}
  #bookProg{color:var(--dim);font-size:13px;margin:8px 0 14px;}

  /* ===== 排行榜 ===== */
  #boardList{display:flex;flex-direction:column;gap:8px;margin:12px 0;}
  .lbRow{display:flex;align-items:center;gap:12px;background:#131c2e;border:1px solid #ffffff14;border-radius:12px;padding:11px 14px;font-size:14px;}
  .lbRow.me{border-color:#22d3ee88;background:#0f2333;box-shadow:0 0 0 1px #22d3ee33 inset;}
  .lbRank{flex:0 0 26px;height:26px;border-radius:8px;background:#0e1726;display:flex;align-items:center;justify-content:center;font-weight:800;color:var(--teal);}
  .lbName{flex:1;} .lbNum{color:var(--dim);font-weight:700;}
  .lbRow.me .lbNum{color:var(--teal);}

  /* ===== 道具三选一 ===== */
  #powerOptions{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:14px 0;}
  .pwCard{display:flex;flex-direction:column;align-items:center;gap:6px;background:#131c2e;border:1px solid #ffffff1f;border-radius:16px;padding:18px 12px;color:var(--txt);cursor:pointer;transition:transform .1s,border .2s;}
  .pwCard:active{transform:scale(.97);} .pwCard:hover{border-color:#22d3ee88;}
  .pwIcon{font-size:34px;} .pwName{font-size:15px;font-weight:800;} .pwDesc{font-size:12px;color:var(--dim);line-height:1.6;text-align:center;}

  /* ===== 有害气体雨 ===== */
  #gasScreen{overflow:hidden;}
  #gasWrap{position:relative;width:100%;max-width:900px;margin:0 auto;flex:1;display:flex;flex-direction:column;padding:calc(8px + var(--safe-t)) 12px calc(10px + var(--safe-b));}
  #gasTop{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;padding-bottom:6px;}
  #gasCanvas{width:100%;display:block;border-radius:14px;background:#0b1220;touch-action:none;}
  #gasHint{position:absolute;top:calc(52px + var(--safe-t));right:14px;background:#7f1d1de6;border:1px solid #f8717199;border-radius:12px;padding:8px 12px;
    font-size:12.5px;font-weight:700;max-width:60%;line-height:1.5;z-index:3;}
  .gasBanner{position:absolute;left:50%;top:46%;transform:translate(-50%,-50%);background:#0f172af2;border:2px solid #22d3ee88;border-radius:16px;
    padding:16px 22px;font-size:16px;font-weight:800;text-align:center;z-index:5;max-width:80%;}
  #gasBtns{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:10px;}
  #gasBtns .btn{padding:11px 14px;font-size:14px;}

  /* ===== toast ===== */
  #toast{position:fixed;left:50%;bottom:calc(24px + var(--safe-b));transform:translate(-50%,20px);background:#0f172af2;border:1px solid #22d3ee66;color:var(--txt);
    border-radius:14px;padding:11px 18px;font-size:13.5px;max-width:86%;text-align:center;line-height:1.5;opacity:0;pointer-events:none;transition:opacity .25s,transform .25s;z-index:99;}
  #toast.on{opacity:1;transform:translate(-50%,0);}

  @media (max-width:560px){
    #qBody{gap:12px;}
    #earthPanel{flex:1 1 100%;}
    #qText{font-size:17px;}
    #powerOptions{grid-template-columns:1fr;}
  }
</style>
</head>
<body>
<div id="app">

  <!-- 开始页 -->
  <section id="startScreen" class="screen active">
    <div class="wrap">
      <h1>🌍 空气问答 · 守护地球</h1>
      <div class="sub">一边答题，一边守护这颗星球。答错，地球就会被黑色污染一点点地蔓延侵蚀；撑得越久，称号越响亮。</div>
      <div class="rules">
        · 题库共 <b>100 道</b>空气/环境题，<b>一轮内不重复</b>，做完会自动续上，可以一直答下去。<br>
        · 每题限时 <b>20 秒</b>；每 <b>答错一次</b>（或超时），地球就 <b>黑一点</b>。<br>
        · 累计答错 <b>6 次</b>，地球被黑色吞没，本局结束（会记入排行榜）。<br>
        · 每答 <b>5 题</b>，弹出 <b>道具三选一</b>（答题+5 / 30 秒护盾 / 作答时间+10 秒 / 地球净化）。<br>
        · 每答 <b>10 题</b>，进入 <b>有害气体雨</b> 挑战：球形毒气从天而降，别让它落地上，点它收集。<br>
        · 每答对 <b>10 题</b>得 1 张 <b>单车券</b>；每答对 <b>20 题</b>赢下一局，获得 1 次转 <b>命运轮盘</b> 的机会。<br>
        · 轮盘概率：普通 <b>30%</b> · 稀有 <b>20%</b> · 史诗 <b>5%</b> · 传奇 <b>1%</b> · 神话 <b>0.1%</b> · 谢谢惠顾 <b>43.9%</b>。<br>
      </div>
      <div class="row">
        <button class="btn" id="btnStart">开始答题 ▶</button>
        <button class="btn ghost" id="btnBoard">🏆 排行榜</button>
        <button class="btn ghost" id="btnBook">🏅 奖牌册</button>
      </div>
      <div class="sub" style="margin-top:12px">已收集奖牌：<b id="startCount">0</b> / 300</div>
    </div>
  </section>

  <!-- 答题页 -->
  <section id="quizScreen" class="screen">
    <div id="qTop">
      <div class="chip">第 <b id="qIndex">1</b> 题</div>
      <div class="chip">答对 <b id="qCorrect">0</b></div>
      <div class="chip warn" id="qWrongChip">答错 <b id="qWrong">0</b> / 6</div>
      <div class="chip" id="qTimerChip">⏱ <b id="qTime">20</b> s</div>
      <div class="chip">🚲 <b id="qBike">0</b></div>
      <div class="chip" id="qShieldChip">🛡️ 保护 <b>0</b>s</div>
      <button class="btn" id="btnSpinInline" style="padding:7px 12px;font-size:13px">🎰 转轮盘</button>
    </div>
    <div id="qBody">
      <div id="earthPanel">
        <div id="earthWrap">
          <svg id="earth" viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <radialGradient id="ocean" cx="38%" cy="32%" r="78%">
                <stop offset="0%" stop-color="#8fd8ff"/>
                <stop offset="55%" stop-color="#2f8fce"/>
                <stop offset="100%" stop-color="#12507e"/>
              </radialGradient>
              <linearGradient id="land" x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stop-color="#5fce7a"/>
                <stop offset="100%" stop-color="#2f8f46"/>
              </linearGradient>
              <radialGradient id="shine" cx="34%" cy="28%" r="60%">
                <stop offset="0%" stop-color="#ffffff" stop-opacity=".55"/>
                <stop offset="42%" stop-color="#ffffff" stop-opacity=".08"/>
                <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
              </radialGradient>
              <clipPath id="globeClip"><circle cx="100" cy="100" r="88"/></clipPath>
              <filter id="smogFilter" x="-30%" y="-30%" width="160%" height="160%">
                <feGaussianBlur stdDeviation="3.4"/>
              </filter>
            </defs>
            <g clip-path="url(#globeClip)">
              <circle cx="100" cy="100" r="88" fill="url(#ocean)"/>
              <path fill="url(#land)" d="M40,70 50,54 70,48 84,56 82,68 90,78 78,86 66,80 54,84 46,78Z"/>
              <path fill="url(#land)" d="M68,98 82,92 92,102 90,118 84,132 76,146 70,138 74,122 66,110Z"/>
              <path fill="url(#land)" d="M100,52 118,44 140,48 158,58 156,74 140,80 126,74 120,86 108,80 104,66Z"/>
              <path fill="url(#land)" d="M104,84 118,80 130,90 128,108 120,126 110,136 104,124 108,106 100,94Z"/>
              <path fill="url(#land)" d="M142,128 156,124 166,132 162,146 148,148 140,140Z"/>
              <g id="smogLayer" filter="url(#smogFilter)"></g>
              <circle id="smogOverlay" cx="100" cy="100" r="88" fill="#05070c"/>
              <circle cx="100" cy="100" r="88" fill="url(#shine)"/>
            </g>
            <circle cx="100" cy="100" r="88" fill="none" stroke="#ffffff22" stroke-width="2"/>
            <circle id="timeRing" cx="100" cy="100" r="96" fill="none" stroke="#22d3ee" stroke-width="4" stroke-linecap="round"
              transform="rotate(-90 100 100)"/>
            <g class="crack" stroke="#ff7a7a" stroke-width="2" fill="none" stroke-linecap="round">
              <path d="M60,52 L78,74 L66,86 L86,104"/>
              <path d="M132,58 L120,80 L138,96"/>
              <path d="M96,140 L108,120 L100,104"/>
            </g>
          </svg>
        </div>
        <div id="timeBarWrap"><div id="timeBar"></div></div>
        <div id="earthHint">地球状态：<b id="earthState">健康</b></div>
      </div>
      <div id="qPanel">
        <div id="qText">题目加载中…</div>
        <div id="qOptions"></div>
        <div id="qFeedback"></div>
      </div>
    </div>
  </section>

  <!-- 道具三选一 -->
  <section id="powerScreen" class="screen">
    <div class="wrap" style="text-align:center">
      <h1 style="font-size:22px">🎁 道具三选一</h1>
      <div id="powerSub" class="sub"></div>
      <div id="powerOptions"></div>
      <div class="sub" style="font-size:12px">随机出现的 3 个道具，选 1 个立刻生效。</div>
    </div>
  </section>

  <!-- 有害气体雨 -->
  <section id="gasScreen" class="screen">
    <div id="gasWrap">
      <div id="gasTop">
        <div class="chip">💨 气体 <b id="gasCollected">0</b></div>
        <div class="chip">🌳 树 <b id="gasTrees">0</b> / 50</div>
        <div class="chip">⏱ <b id="gasTimer">5:00</b></div>
        <div class="chip">🚲 <b id="gasBike">0</b></div>
      </div>
      <div style="position:relative">
        <canvas id="gasCanvas"></canvas>
        <div id="gasHint">⚠️ 不能让气体掉到地上！<br>点它把它收集起来</div>
        <div id="gasBanner" class="gasBanner" style="display:none"></div>
      </div>
      <div id="gasBtns">
        <button class="btn" id="btnPlant">🌳 种一棵树（10 💨）</button>
        <button class="btn ghost" id="btnBike">🚲 用单车券（0）</button>
        <button class="btn ghost" id="btnGasEnd">⏹ 结束挑战</button>
      </div>
      <div class="sub" style="font-size:12px;text-align:center;margin-top:8px">收集 10 个气体可种 1 棵树，树越多气体出现越慢；种满 50 棵树或坚持 5 分钟即完成挑战。</div>
    </div>
  </section>

  <!-- 结果页 -->
  <section id="resultScreen" class="screen">
    <div class="wrap" style="text-align:center">
      <div id="resVerdict">🌍</div>
      <div id="resTitle">结果</div>
      <div id="resSub"></div>
      <div class="statGrid">
        <div class="statCell"><div class="k">答对</div><div class="v" id="resCorrect">0</div></div>
        <div class="statCell"><div class="k">答错 / 超时</div><div class="v" id="resWrong">0</div></div>
        <div class="statCell"><div class="k">共答</div><div class="v" id="resAnswered">0</div></div>
      </div>
      <div class="titleCard">
        <div class="tk">你获得的称号</div>
        <div class="tv" id="resTitleName">—</div>
      </div>
      <div class="row" style="justify-content:center;margin-top:6px">
        <button class="btn" id="btnSpin">🎰 转动命运轮盘</button>
        <button class="btn ghost" id="btnAgain1">再来一局</button>
        <button class="btn ghost" id="btnBoard2">🏆 排行榜</button>
        <button class="btn ghost" id="btnBook2">🏅 奖牌册</button>
      </div>
      <div id="resSpinHint" class="sub" style="margin-top:12px"></div>
    </div>
  </section>

  <!-- 抽卡 -->
  <section id="gachaScreen" class="screen">
    <div class="wrap" style="text-align:center">
      <h1 style="font-size:20px">命运轮盘</h1>
      <div id="gachaHint" class="sub" style="margin:2px 0 6px"></div>
      <canvas id="wheel" width="280" height="280"></canvas>
      <div id="medalResult"></div>
      <div class="row" style="justify-content:center;margin-top:14px">
        <button class="btn" id="btnSpinGo">开始转动 ↻</button>
        <button class="btn ghost" id="btnGachaBack">← 返回</button>
        <button class="btn ghost" id="btnBook3">🏅 奖牌册</button>
      </div>
      <div class="sub" style="font-size:12px;margin-top:12px">概率：<span style="color:#93a5bd">普通 30%</span> · <span style="color:#38bdf8">稀有 20%</span> · <span style="color:#a855f7">史诗 5%</span> · <span style="color:#f59e0b">传奇 1%</span> · <span style="color:#f43f5e">神话 0.1%</span> · <span style="color:#94a3b8">谢谢惠顾 43.9%</span></div>
    </div>
  </section>

  <!-- 排行榜 -->
  <section id="boardScreen" class="screen">
    <div class="wrap">
      <h1 style="font-size:20px">🏆 排行榜</h1>
      <div class="sub">记录大家一共做了多少道题（本机记录）。</div>
      <div id="boardMyBest" class="sub" style="color:var(--teal);font-weight:800;margin-top:8px"></div>
      <div id="boardList"></div>
      <div style="margin-top:16px"><button class="btn ghost" id="btnBoardBack">← 返回</button></div>
    </div>
  </section>

  <!-- 奖牌册 -->
  <section id="bookScreen" class="screen">
    <div class="wrap">
      <h1 style="font-size:20px">🏅 奖牌册</h1>
      <div id="bookProg"></div>
      <div id="bookFilters"></div>
      <div id="bookGrid"></div>
      <div style="margin-top:16px"><button class="btn ghost" id="btnBookBack">← 返回</button></div>
    </div>
  </section>

</div>
<div id="toast"></div>
<script>
/* 空气问答 · 守护地球 —— 纯前端问答游戏（无 3D） */
(function () {
  'use strict';

  var $ = function (id) { return document.getElementById(id); };
  var rnd = Math.random;
  function pick(a) { return a[Math.floor(rnd() * a.length)]; }
  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function shuffle(a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  /* ============================================================
     一、奖牌系统（300 枚 · 5 个稀有度）—— 与 3D 版共用收藏
     ============================================================ */
  var RARITIES = {
    common:    { key: 'common',    name: '普通', weight: 30.0, color: '#93a5bd', icon: '⚪' },
    rare:      { key: 'rare',      name: '稀有', weight: 20.0, color: '#38bdf8', icon: '🔵' },
    epic:      { key: 'epic',      name: '史诗', weight: 5.0,  color: '#a855f7', icon: '🟣' },
    legendary: { key: 'legendary', name: '传奇', weight: 1.0,  color: '#f59e0b', icon: '🟠' },
    mythic:    { key: 'mythic',    name: '神话', weight: 0.1,  color: '#f43f5e', icon: '🔴' }
  };
  var RARITY_ORDER = ['common', 'rare', 'epic', 'legendary', 'mythic'];

  // 命运轮盘扇区：五个等级 + 「谢谢惠顾」，概率之和 = 100%
  // 神话 0.1% · 传奇 1% · 史诗 5% · 稀有 20% · 普通 30% · 谢谢惠顾 43.9%
  var WHEEL_SLICES = [
    { key: 'common',    label: '普通',     color: '#93a5bd', p: 30.0 },
    { key: 'none',      label: '谢谢惠顾', color: '#475569', p: 43.9 },
    { key: 'rare',      label: '稀有',     color: '#38bdf8', p: 20.0 },
    { key: 'epic',      label: '史诗',     color: '#a855f7', p: 5.0 },
    { key: 'legendary', label: '传奇',     color: '#f59e0b', p: 1.0 },
    { key: 'mythic',    label: '神话',     color: '#f43f5e', p: 0.1 }
  ];

  function buildMedals() {
    var list = [], id = 0;
    function push(rarity, icon, name, desc) { list.push({ id: id++, rarity: rarity, icon: icon, name: name, desc: desc }); }
    var adj14 = ['清晨的', '安静的', '平凡的', '微小的', '朴素的', '勤快的', '好奇的', '温柔的', '透明的', '淡淡的',
      '凉爽的', '干净的', '慢下来的', '会呼吸的', '无名的'];
    var noun10 = ['守望者', '拾光人', '行路人', '呼吸者', '清扫工', '播种者', '筑梦人', '听风者', '归家人', '点灯人'];
    for (var i = 0; i < adj14.length; i++) for (var j = 0; j < noun10.length; j++) push('common', '🍃', adj14[i] + noun10[j], '一段安静的日常，也是一种温柔的力量。');
    var adj15 = ['低碳的', '环保的', '清醒的', '节制的', '绿色的', '有风的', '爱树的', '惜水的', '省电的', '骑行的',
      '复绿的', '净化者', '减碳的', '呼吸自由', '零废弃'];
    var noun6 = ['先锋', '信徒', '骑士', '学徒', '匠人', '旅人'];
    for (var k = 0; k < adj15.length; k++) for (var m = 0; m < noun6.length; m++) push('rare', '🌿', adj15[k] + noun6[m], '你用行动让天空更蓝了一点点。');
    var epicNames = ['城市清道夫', '空气炼金师', '碳足迹猎手', '雾霾终结者', '清风工程师', '蓝天建筑师', '森林复兴者',
      '排放监察官', '绿色革命家', '呼吸守护神', '零碳梦想家', '生态修补匠', '温室挑战者', '循环经济师', '环保布道者',
      '颗粒物克星', '氢能开拓者', '碳中和先驱', '环保发明家', '城市绿肺',
      '清洁能源先锋', '湿地保护者', '荒漠造林人', '清风测算师', '城市花园主', '零废弃达人', '蓝天记录者', '碳账簿管理员',
      '再生材料师', '土壤修复者', '大气化学家', '噪声治理师', '绿色交通官', '建筑节能师', '雨水花园匠', '濒危物种守卫',
      '森林碳汇师', '太阳能传教士', '湿地净化师', '未来气候学家'];
    for (var e = 0; e < epicNames.length; e++) push('epic', '🌳', epicNames[e], '你的选择，改写了这座城市的呼吸。');
    var legNames = ['万物呼吸使', '苍穹净化者', '地球调音师', '大气守望者', '蓝色星球舵手', '碳与光的诗人',
      '清风之冠', '群山呼吸者', '海洋之心', '气候先知', '森林君主', '极地护卫', '阳光炼金士', '循环之环', '永恒清风'];
    for (var l = 0; l < legNames.length; l++) push('legendary', '🏆', legNames[l], '传奇的一生，被风与树共同铭记。');
    var mythNames = ['呼吸之神', '盖亚的化身', '造风者', '地球之心', '永恒之蓝'];
    for (var y = 0; y < mythNames.length; y++) push('mythic', '🌟', mythNames[y], '你与这颗星球的心跳，终于同频。');
    return list;
  }
  var MEDALS = buildMedals();
  function medalsOfRarity(r) { return MEDALS.filter(function (m) { return m.rarity === r; }); }
  var OUTCOME_LINES = [
    '风穿过城市，带着一点点干净的味道。',
    '你记下了一个小小的环保习惯。',
    '天空比昨天透亮了一分。',
    '你开始留意脚下的碳排放。',
    '有人因为你的一句话，少开了一次车。',
    '你把学到的知识讲给了身边的人。',
    '绿色，正在悄悄变多。'
  ];
  function randomOutcome() { return OUTCOME_LINES[Math.floor(rnd() * OUTCOME_LINES.length)]; }

  // 收藏持久化（沿用 3D 版的键，两版奖牌互通）
  var KEY_COL = 'airlife3d.collection';
  var owned = new Set();
  function loadSet(key) { try { var raw = localStorage.getItem(key); if (!raw) return new Set(); return new Set(JSON.parse(raw)); } catch (e) { return new Set(); } }
  function saveAll() { try { localStorage.setItem(KEY_COL, JSON.stringify(Array.from(owned))); } catch (e) {} }

  /* ============================================================
     二、题库（100 题；每轮洗牌后依次出题、一轮内不重复，
         做完 100 题会自动重新洗牌继续）
     ============================================================ */
  var QUESTIONS = [
    { q: 'PM2.5 指的是什么？', a: ['直径≤2.5微米的细颗粒物', '二氧化碳', '氮气', '水蒸气'], ok: 0, tip: 'PM2.5 能进入肺泡甚至血液，危害很大。' },
    { q: '空气质量指数 AQI 数值越低，说明？', a: ['空气越干净', '空气越差', '和空气无关', '噪音越大'], ok: 0, tip: 'AQI 越低，空气越清新。' },
    { q: '下面哪种出行方式碳排放最低？', a: ['步行或骑行', '开私家车', '坐飞机', '坐出租车'], ok: 0, tip: '绿色出行是减碳的第一步。' },
    { q: '雾霾天出门最好？', a: ['戴防颗粒物口罩', '深呼吸锻炼', '大开窗户通风', '长时间户外长跑'], ok: 0, tip: 'N95/KN95 口罩对 PM2.5 更有效。' },
    { q: '树木对空气的主要作用是？', a: ['吸附颗粒物并释放氧气', '制造雾霾', '消耗氧气', '增加噪声'], ok: 0, tip: '一棵大树一年能滞尘数十公斤。' },
    { q: '臭氧污染通常发生在？', a: ['晴热的午后', '深夜', '阴雨清晨', '下雪的时候'], ok: 0, tip: '高温与强光照会促进臭氧生成。' },
    { q: '“碳中和”的意思是？', a: ['排放与吸收相抵为零', '完全停止呼吸', '把碳埋进地下', '从此不再用电'], ok: 0, tip: '碳中和就是实现净零排放。' },
    { q: '汽车尾气里的主要污染物是？', a: ['氮氧化物和颗粒物', '水蒸气', '氦气', '氧气'], ok: 0, tip: 'NOx 是雾霾的重要前体物。' },
    { q: '室内空气污染的一个重要来源是？', a: ['装修材料释放的甲醛', '室内的绿植', '喝的白开水', '地板的颜色'], ok: 0, tip: '新装修的房子要多通风。' },
    { q: '秸秆焚烧对空气的影响是？', a: ['造成严重污染', '净化空气', '完全没有影响', '增加氧气含量'], ok: 0, tip: '秸秆应综合利用，禁止露天焚烧。' },
    { q: '下列能源中最清洁的是？', a: ['风能和太阳能', '煤炭', '柴油', '重油'], ok: 0, tip: '可再生能源更清洁。' },
    { q: 'AQI 超过 200 通常属于？', a: ['重度污染', '优良', '轻微污染', '完全没有污染'], ok: 0, tip: '此时应减少户外活动。' },
    { q: '下列哪项不属于“低碳生活”？', a: ['浪费水电', '少用塑料袋', '多坐公交', '随手关灯'], ok: 0, tip: '低碳＝少排放。' },
    { q: '酸雨的主要成因是？', a: ['二氧化硫和氮氧化物', '氧气过多', '阳光太强', '月球引力'], ok: 0, tip: '减少工业与燃煤排放。' },
    { q: '吸烟对室内空气的影响是？', a: ['显著变差', '没有影响', '会变清新', '能自动净化'], ok: 0, tip: '二手烟危害很大。' },
    { q: '夏天把空调设为多少更省电？', a: ['26℃左右', '16℃', '越低越好', '不需要开窗'], ok: 0, tip: '每调高 1℃ 约省电 7%。' },
    { q: '地球持续升温的主要原因是？', a: ['温室气体增多', '地球离太阳变近了', '月亮变亮了', '海洋变浅了'], ok: 0, tip: '减少 CO₂ 排放是关键。' },
    { q: '绿色屋顶的好处是？', a: ['降温、滞尘、节能', '加重污染', '毫无作用', '增加噪声'], ok: 0, tip: '相当于城市里的小森林。' },
    { q: '下列哪种行为会加重空气污染？', a: ['露天焚烧垃圾', '植树造林', '骑自行车', '使用节能灯'], ok: 0, tip: '避免露天焚烧。' },
    { q: '空气净化器的滤网应该？', a: ['按说明定期清洗或更换', '永远不用管', '冲一次用十年', '越脏越有效'], ok: 0, tip: '定期维护才有效。' },
    { q: '“碳足迹”指的是？', a: ['个人或活动产生的温室气体总量', '脚的大小', '走过的路程', '呼吸的次数'], ok: 0, tip: '碳足迹越小越环保。' },
    { q: '哪种做法能减少汽车尾气？', a: ['短途多走路或骑车', '长时间原地怠速', '猛踩油门', '一直开窗大油门'], ok: 0, tip: '短途绿色出行最有效。' },
    { q: '雾霾天气对健康的主要危害是？', a: ['引发呼吸道和心血管疾病', '让皮肤变白', '增强视力', '让人长高'], ok: 0, tip: '敏感人群要格外注意。' },
    { q: '大气中主要的温室气体是？', a: ['二氧化碳', '氧气', '氮气', '氩气'], ok: 0, tip: 'CO₂ 是最主要的温室气体之一。' },
    { q: '少用一次性塑料袋的意义在于？', a: ['减少白色污染和碳排放', '让袋子更结实', '增加垃圾', '没有任何意义'], ok: 0, tip: '自备购物袋更环保。' },
    { q: '下列哪项能改善城市空气质量？', a: ['增加绿地和公共交通', '增加私家车', '扩建燃煤电厂', '焚烧秸秆'], ok: 0, tip: '绿色交通＋绿化是正解。' },
    { q: '空气污染指数爆表时应该？', a: ['减少户外活动并关窗', '照常户外长跑', '打开所有窗户', '露天烧烤庆祝'], ok: 0, tip: '保护呼吸道最重要。' },
    { q: '关于“低碳饮食”，下列正确的是？', a: ['多吃本地当季食物', '每天只吃进口牛肉', '大量浪费食物', '三餐全靠外卖'], ok: 0, tip: '本地当季食物运输碳排放更低。' },
    { q: '太阳能、风能属于？', a: ['可再生能源', '化石能源', '不可再生能源', '核能源'], ok: 0, tip: '可再生能源取之不尽。' },
    { q: '室内养绿植对空气的作用是？', a: ['有微弱净化，但不能代替通风', '能够完全替代新风', '会制造雾霾', '会产生有毒气体'], ok: 0, tip: '通风才是改善室内空气的关键。' },
    { q: '下列关于“雾”的说法正确的是？', a: ['雾天污染物容易累积', '雾天空气最干净', '雾能净化空气', '雾天适合锻炼'], ok: 0, tip: '雾天逆温，污染物不易扩散。' },
    { q: '汽车“怠速”指的是？', a: ['发动机空转、车辆静止', '高速行驶', '急刹车', '停车熄火'], ok: 0, tip: '长时间怠速既费油又污染。' },
    { q: '下列哪个不是空气污染物？', a: ['氮气', '二氧化硫', '臭氧', 'PM2.5'], ok: 0, tip: '氮气是空气的主要成分，不是污染物。' },
    { q: '节约家庭用电的好处是？', a: ['间接减少发电带来的污染', '让电表转得更快', '增加电费', '没有任何好处'], ok: 0, tip: '省电＝减少化石能源消耗。' },
    { q: '大气污染中的“PM”是指？', a: ['颗粒物', '塑料', '电力', '气压'], ok: 0, tip: 'PM 是 Particulate Matter（颗粒物）。' },
    { q: '下列哪种交通方式最环保？', a: ['地铁或公交', '单人开越野车', '短途坐飞机', '开跑车兜风'], ok: 0, tip: '公共交通人均排放更低。' },
    { q: '保护空气，普通人可以做的有？', a: ['低碳出行、节约用电、少焚烧', '多开私家车', '多烧煤取暖', '什么都不用做'], ok: 0, tip: '每个人的小选择都很重要。' },
    { q: '“能效等级”越高的家电说明？', a: ['越省电', '越费电', '越吵', '越重'], ok: 0, tip: '选一级能效更节能。' },
    { q: '大气中的臭氧层位于？', a: ['平流层', '对流层底部', '地核', '海底'], ok: 0, tip: '臭氧层在平流层，替我们挡住紫外线。' },
    { q: '关于雾霾天开窗，正确的做法是？', a: ['污染高峰时尽量少开窗', '整天大开窗户', '越多开窗越好', '开着窗睡觉'], ok: 0, tip: '选空气较好的时段短时通风。' },
    { q: '世界环境日是每年的？', a: ['6 月 5 日', '3 月 12 日', '5 月 1 日', '12 月 25 日'], ok: 0, tip: '6 月 5 日是世界环境日。' },
    { q: '我国的植树节是？', a: ['3 月 12 日', '6 月 5 日', '4 月 1 日', '9 月 10 日'], ok: 0, tip: '3 月 12 日是植树节。' },
    { q: '下列哪种是常被忽视的强效温室气体？', a: ['甲烷', '氧气', '氮气', '氦气'], ok: 0, tip: '甲烷的增温潜势远高于二氧化碳。' },
    { q: '下列哪项属于“二次污染物”？', a: ['臭氧', '二氧化硫', '烟尘', '一氧化碳'], ok: 0, tip: '臭氧多由氮氧化物和挥发性有机物在阳光下反应生成。' },
    { q: '“城市热岛效应”是指？', a: ['城市温度普遍高于郊区', '城市在下雨时变凉', '城市空气比郊区甜', '城市不会有雾'], ok: 0, tip: '绿化与透水地面能缓解热岛。' },
    { q: '减少食物浪费的意义是？', a: ['减少资源消耗和温室气体', '让垃圾桶更满', '增加粮食产量', '没有任何意义'], ok: 0, tip: '食物从生产到运输都伴随碳排放。' },
    { q: '下列哪种做法更省燃气？', a: ['用锅盖并缩短加热时间', '一直开着大火空烧', '锅底不平也不换', '火苗窜出锅沿'], ok: 0, tip: '盖锅盖、控制火候最节能。' },
    { q: '“白色污染”主要指？', a: ['塑料垃圾造成的污染', '白色的雾', '白色的云', '雪水污染'], ok: 0, tip: '减少一次性塑料使用。' },
    { q: '把白炽灯换成 LED 灯主要是？', a: ['更省电', '更费电', '更容易坏', '更暗'], ok: 0, tip: 'LED 比白炽灯省电得多。' },
    { q: '洗碗时哪种方式更省水？', a: ['用盆接水清洗', '一直开着水龙头冲', '用最大水流', '边冲边玩水'], ok: 0, tip: '按需取水、重复利用更省。' },
    { q: '“光盘行动”倡导的是？', a: ['反对浪费、节约粮食', '把盘子擦到反光', '只吃盘装食物', '购买发光餐具'], ok: 0, tip: '按需点餐、不浪费。' },
    { q: '一般来说哪种更省水？', a: ['短时间淋浴', '长时间盆浴', '一直开着水发呆', '浴缸放满水泡澡'], ok: 0, tip: '短时淋浴比泡澡更省水。' },
    { q: '电脑长时间不用时应该？', a: ['关机或休眠', '一直开着最大亮度', '同时打开很多程序', '插着充电不拔'], ok: 0, tip: '待机也会耗电，不用就关。' },
    { q: '垃圾分类中“可回收物”包括？', a: ['废纸、塑料瓶、金属', '剩菜剩饭', '废电池', '用过的纸巾'], ok: 0, tip: '可回收物清洁后投放更有效。' },
    { q: '下列哪项属于“有害垃圾”？', a: ['废电池、废灯管', '果皮', '纸箱', '塑料瓶'], ok: 0, tip: '有害垃圾需专门处理，别混投。' },
    { q: '“厨余垃圾”主要指？', a: ['剩菜剩饭、果皮', '旧手机', '玻璃瓶', '旧衣服'], ok: 0, tip: '厨余可堆肥资源化利用。' },
    { q: '普通塑料袋在自然界降解大约需要？', a: ['数百年', '几天', '一个月', '完全不会污染'], ok: 0, tip: '所以自备购物袋很有必要。' },
    { q: '乱丢一节废电池可能？', a: ['污染土壤和水源', '让土壤更肥', '净化水源', '没有任何影响'], ok: 0, tip: '废电池要投放到有害垃圾。' },
    { q: '长期噪音污染的主要危害是？', a: ['影响听力与睡眠', '让空气变好', '增加氧气', '让人长高'], ok: 0, tip: '噪音也是一种污染。' },
    { q: '“光污染”主要指？', a: ['过量的人造光', '阳光太弱', '灯太省电', '灯泡太小'], ok: 0, tip: '减少不必要的强光照明。' },
    { q: '土壤污染会直接影响？', a: ['农作物和地下水', '天上的云', '太阳亮度', '月亮形状'], ok: 0, tip: '土壤污染会通过食物链影响健康。' },
    { q: '水土流失的主要原因是？', a: ['植被遭到破坏', '下雨太少', '风太温柔', '土壤太肥'], ok: 0, tip: '植树种草能有效固土。' },
    { q: '“碳达峰”指的是？', a: ['碳排放达到峰值后开始下降', '碳排放永远为零', '碳突然变多', '把碳堆起来'], ok: 0, tip: '碳达峰之后走向碳中和。' },
    { q: '我国提出的“双碳”目标指？', a: ['碳达峰与碳中和', '碳增加与碳减少', '碳买卖与碳囤积', '两种碳元素'], ok: 0, tip: '2030 年前碳达峰、2060 年前碳中和。' },
    { q: '温室效应增强可能导致？', a: ['海平面上升', '海水变少', '地球变冷', '完全没有影响'], ok: 0, tip: '冰川融化使海平面上升。' },
    { q: '全球变暖对极地的主要影响是？', a: ['冰川加速融化', '冰川猛增', '极夜消失', '企鹅变多'], ok: 0, tip: '极地升温速度尤其快。' },
    { q: '保护臭氧层要减少排放？', a: ['氟氯烃等消耗臭氧物质', '氧气', '水蒸气', '氮气'], ok: 0, tip: '氟氯烃会破坏臭氧层。' },
    { q: '臭氧层被破坏的直接危害是？', a: ['到达地面的紫外线增强', '空气变甜', '降雨变多', '地球变重'], ok: 0, tip: '紫外线过强危害皮肤和眼睛。' },
    { q: '下列哪种能源属于不可再生能源？', a: ['煤炭', '风能', '太阳能', '水能'], ok: 0, tip: '化石能源形成需上亿年，用完就没了。' },
    { q: '关于核能，下列说法正确的是？', a: ['发电过程碳排放低', '会产生大量二氧化碳', '靠燃烧煤炭发电', '属于化石能源'], ok: 0, tip: '核能发电几乎不排二氧化碳。' },
    { q: '下列哪种属于可再生能源？', a: ['水能', '石油', '天然气', '煤炭'], ok: 0, tip: '水能可持续利用。' },
    { q: '地热能属于？', a: ['可再生能源', '化石能源', '不可再生能源', '核能源'], ok: 0, tip: '地热来自地球内部，可循环利用。' },
    { q: '生物质能属于？', a: ['可再生能源', '化石能源', '不可再生能源', '金属能源'], ok: 0, tip: '生物质能可自然再生。' },
    { q: '节约用纸最主要的意义是？', a: ['少砍树、保护森林', '让纸张更贵', '增加垃圾', '让字更好看'], ok: 0, tip: '纸张来自木材，省纸就是护林。' },
    { q: '双面打印的好处是？', a: ['节约纸张和资源', '浪费更多纸', '让打印变慢', '没有好处'], ok: 0, tip: '一页两用，减半用纸。' },
    { q: '废旧电子产品应该？', a: ['交给专门的回收渠道', '随手扔进垃圾桶', '埋进花盆里', '烧掉'], ok: 0, tip: '电子垃圾含重金属，要专门回收。' },
    { q: '不再穿的旧衣服最好？', a: ['捐赠或回收再利用', '直接焚烧', '扔进河里', '埋进土里'], ok: 0, tip: '旧衣回收能减少资源浪费。' },
    { q: '“绿色建筑”强调的是？', a: ['节能、环保、舒适', '越豪华越好', '耗能越高越好', '只在乎外观'], ok: 0, tip: '绿色建筑全生命周期都低碳。' },
    { q: '“被动式房屋”的最大特点是？', a: ['采暖和制冷能耗极低', '需要一直开空调', '窗户越多越好', '只靠烧煤取暖'], ok: 0, tip: '靠良好保温与气密性省能。' },
    { q: '“透水路面”的作用是？', a: ['减少积水并补充地下水', '让路面更滑', '增加积水', '加速水土流失'], ok: 0, tip: '透水铺装是“海绵城市”的一部分。' },
    { q: '植树造林的主要生态作用包括？', a: ['固碳、防风固沙、净化空气', '制造沙尘', '消耗氧气', '加剧水土流失'], ok: 0, tip: '森林是地球的“绿肺”。' },
    { q: '土地荒漠化的主要人为原因是？', a: ['过度放牧与乱砍滥伐', '雨水太多', '植被太多', '风力太小'], ok: 0, tip: '合理利用土地能遏制荒漠化。' },
    { q: '城市绿地的主要功能是？', a: ['降温、降噪、净化空气', '加重热岛效应', '增加扬尘', '阻挡行人'], ok: 0, tip: '绿地是城市的“空调”和“滤网”。' },
    { q: '用清洁取暖取代散煤的好处是？', a: ['大幅减少污染物排放', '让屋里更冷', '增加雾霾', '更费能源'], ok: 0, tip: '散煤燃烧是冬季污染重要来源。' },
    { q: '大量燃放烟花爆竹会？', a: ['短时间严重加重空气污染', '净化空气', '让空气变甜', '增加氧气'], ok: 0, tip: '节日也要注意空气质量。' },
    { q: '“二手烟”属于？', a: ['室内空气污染', '一种营养', '清洁能源', '天然香料'], ok: 0, tip: '二手烟危害不亚于主动吸烟。' },
    { q: '室内通风的最佳时机是？', a: ['空气较好的时段短时通风', '污染最重时大开窗', '只在深夜开窗', '整天紧闭门窗'], ok: 0, tip: '选好时段、短时高效通风。' },
    { q: '空气净化器摆放应该？', a: ['避开角落、保持进出风通畅', '紧贴墙角', '塞进柜子里', '用布盖住'], ok: 0, tip: '摆放位置影响净化效果。' },
    { q: 'N95/KN95 口罩主要防护的是？', a: ['PM2.5 等细颗粒物', '阳光', '噪音', '电磁波'], ok: 0, tip: '对细颗粒物有较好过滤效率。' },
    { q: '口罩被呼气打湿后应该？', a: ['及时更换', '晾干继续戴', '无所谓', '反过来戴'], ok: 0, tip: '受潮会降低过滤效果。' },
    { q: '下列哪项不属于“低碳出行”？', a: ['独自驾驶大排量汽车', '步行', '骑自行车', '乘坐公共交通'], ok: 0, tip: '低碳出行提倡公共交通与人力出行。' },
    { q: '多骑共享单车的好处是？', a: ['减少汽车尾气排放', '增加雾霾', '让交通更堵', '没有好处'], ok: 0, tip: '短途骑行既健康又环保。' },
    { q: '拼车出行的一个好处是？', a: ['提高车辆利用率、减少排放', '让道路更堵', '增加尾气', '更费油'], ok: 0, tip: '多人共乘，人均排放更低。' },
    { q: '给电动汽车充电最好安排在？', a: ['夜间用电低谷时段', '用电最高峰', '随时都一样', '边充边跑高速'], ok: 0, tip: '错峰充电更高效也更省。' },
    { q: '家电长期“待机”会导致？', a: ['持续消耗待机电力', '完全省电', '让家电更耐用', '没有任何影响'], ok: 0, tip: '不用时拔掉插头或关闭电源。' },
    { q: '冰箱摆放时应该？', a: ['远离热源并留出散热空间', '紧贴灶台', '塞进密闭柜子', '放在阳光直射处'], ok: 0, tip: '散热好才省电。' },
    { q: '空调外机需要？', a: ['定期清洗以保持效率', '用布包起来', '堵住出风口', '常年不清洗'], ok: 0, tip: '外机脏了会更费电。' },
    { q: '保护地球最根本的是？', a: ['人人参与、从点滴做起', '只靠别人努力', '等科技解决', '什么都不用做'], ok: 0, tip: '每个人的选择汇集起来就是改变。' },
    { q: '“海绵城市”主要解决的城市问题是？', a: ['内涝与雨水利用', '交通拥堵', '噪声污染', '光污染'], ok: 0, tip: '海绵城市让城市像海绵一样吸收、存蓄并利用雨水。' },
    { q: '减少使用一次性餐具的好处是？', a: ['减少资源浪费和垃圾', '让饭菜更好吃', '增加塑料使用', '没有任何好处'], ok: 0, tip: '自备餐具能显著减少一次性塑料垃圾。' }
  ];

  /* ============================================================
     三、地球污染可视化
     ============================================================ */
  var STAIN_POS = [
    [58, 62], [92, 50], [128, 66], [150, 98], [118, 112], [82, 92],
    [100, 140], [64, 122], [140, 86], [108, 74], [88, 134], [124, 142]
  ];
  var stainEls = [];
  function buildStains() {
    var layer = $('smogLayer'); if (!layer) return;
    layer.innerHTML = '';
    stainEls = STAIN_POS.map(function (p) {
      var el = document.createElementNS('http://www.w3.org/2000/svg', 'ellipse');
      el.setAttribute('cx', p[0]); el.setAttribute('cy', p[1]);
      el.setAttribute('rx', 26); el.setAttribute('ry', 21);
      el.setAttribute('fill', '#07090f'); el.setAttribute('class', 'stain');
      layer.appendChild(el); return el;
    });
  }
  function renderEarth(p) {
    var show = Math.round(p * stainEls.length);
    stainEls.forEach(function (el, i) { el.classList.toggle('on', i < show); });
    var ov = $('smogOverlay'); if (ov) ov.style.opacity = p >= 1 ? 0.92 : (p * 0.3).toFixed(2);
    var wrap = $('earthWrap'); if (wrap) wrap.classList.toggle('dead', p >= 1);
    var st = $('earthState'), name, color;
    if (p <= 0) { name = '健康'; color = '#4ade80'; }
    else if (p < 0.34) { name = '轻微污染'; color = '#fbbf24'; }
    else if (p < 0.67) { name = '污染加重'; color = '#fb923c'; }
    else if (p < 1) { name = '濒临毁灭'; color = '#f87171'; }
    else { name = '已被毁灭'; color = '#b91c1c'; }
    if (st) { st.textContent = name; st.style.color = color; }
  }

  /* ============================================================
     四、答题流程
     ============================================================ */
  var TIME_LIMIT = 20;     // 每题基础秒数
  var WRONG_LIMIT = 6;     // 答错几次地球毁灭
  var WIN_EVERY = 20;      // 每答对多少题，赢下一局（1 次轮盘机会）
  var BIKE_EVERY = 10;     // 每答对多少题，获得 1 张单车券
  var POWER_EVERY = 5;     // 每答多少题，弹一次「道具三选一」
  var GAS_EVERY = 10;      // 每答多少题，进入一次「有害气体雨」挑战

  var quiz = {
    list: [], idx: 0, correct: 0, wrong: 0, answered: 0, pollution: 0,
    locked: false, timer: null, timeLeft: 0,
    timeBonusQ: 0, shieldUntil: 0, bikeTickets: 0, wonRounds: 0, bikeEarned: 0
  };
  var RING_C = 2 * Math.PI * 96;
  var spinAvail = false;   // 只有赢下一局，才获得一次转动轮盘的机会
  var spinning = false;

  function nowMs() { return Date.now(); }
  function show(id) { var e = $(id); if (e) e.classList.add('active'); }
  function hide(id) { var e = $(id); if (e) e.classList.remove('active'); }

  var toastTimer = null;
  function toast(msg) {
    var t = $('toast'); if (!t) return;
    t.textContent = msg; t.classList.add('on');
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.classList.remove('on'); }, 2800);
  }

  function makeItem(qq) {
    var opts = qq.a.map(function (t, i) { return { t: t, ok: i === qq.ok }; });
    shuffle(opts);
    return { q: qq.q, opts: opts, tip: qq.tip };
  }
  // 无尽模式：题目永远不会耗尽（做完 100 题会静默重新洗牌续上）
  function refillList() {
    if (quiz.idx >= quiz.list.length) quiz.list = quiz.list.concat(shuffle(QUESTIONS.slice()).map(makeItem));
  }

  function startQuiz() {
    quiz.list = shuffle(QUESTIONS.slice()).map(makeItem);
    quiz.idx = 0; quiz.correct = 0; quiz.wrong = 0; quiz.answered = 0; quiz.pollution = 0;
    quiz.timeBonusQ = 0; quiz.shieldUntil = 0; quiz.wonRounds = 0; quiz.bikeEarned = 0;
    spinAvail = false; spinning = false;
    renderEarth(0);
    var ov = $('smogOverlay'); if (ov) ov.style.opacity = 0;
    GasGame.stop();
    ['startScreen', 'resultScreen', 'gachaScreen', 'bookScreen', 'powerScreen', 'gasScreen', 'boardScreen'].forEach(hide);
    show('quizScreen');
    updateHud(); updateBikeHud(); updateShieldHud(); updateSpinBtn();
    nextQuestion();
  }

  function updateHud() {
    $('qIndex').textContent = quiz.idx + 1;
    $('qCorrect').textContent = quiz.correct;
    $('qWrong').textContent = quiz.wrong;
  }
  function updateBikeHud() {
    var e = $('qBike'); if (e) e.textContent = quiz.bikeTickets;
    var b = $('btnBike'); if (b) b.textContent = '🚲 用单车券（' + quiz.bikeTickets + '）';
  }
  function updateSpinBtn() { var b = $('btnSpinInline'); if (b) b.style.display = spinAvail ? 'inline-flex' : 'none'; }

  function nextQuestion() {
    refillList();
    quiz.locked = false;
    updateHud();
    var item = quiz.list[quiz.idx];
    $('qText').textContent = item.q;
    $('qFeedback').textContent = '';
    var box = $('qOptions'); box.innerHTML = '';
    var keys = ['A', 'B', 'C', 'D'];
    item.opts.forEach(function (o, i) {
      var b = document.createElement('button');
      b.className = 'opt';
      b.innerHTML = '<span class="k">' + keys[i] + '</span><span>' + o.t + '</span>';
      b.onclick = function () { answer(i); };
      box.appendChild(b);
    });
    startTimer();
  }

  function curLimit() { return TIME_LIMIT + (quiz.timeBonusQ > 0 ? 10 : 0); }
  function startTimer() { stopTimer(); quiz.timeLeft = curLimit(); paintTimer(); armTimer(); }
  function armTimer() {
    stopTimer();
    quiz.timer = setInterval(function () {
      quiz.timeLeft -= 0.1;
      if (quiz.timeLeft <= 0) { quiz.timeLeft = 0; paintTimer(); onTimeout(); return; }
      paintTimer();
    }, 100);
  }
  function stopTimer() { if (quiz.timer) { clearInterval(quiz.timer); quiz.timer = null; } }
  function resumeTimer() { if (!quiz.locked && quiz.timeLeft > 0) armTimer(); }
  function paintTimer() {
    var lim = curLimit();
    var t = Math.max(0, quiz.timeLeft);
    var frac = t / lim;
    $('qTime').textContent = Math.ceil(t);
    var bar = $('timeBar'); bar.style.width = (frac * 100) + '%';
    bar.style.background = frac > 0.5 ? '#22d3ee' : (frac > 0.25 ? '#fbbf24' : '#f87171');
    var ring = $('timeRing'); ring.style.stroke = frac > 0.5 ? '#22d3ee' : (frac > 0.25 ? '#fbbf24' : '#f87171');
    ring.setAttribute('stroke-dasharray', RING_C.toFixed(1));
    ring.setAttribute('stroke-dashoffset', (RING_C * (1 - frac)).toFixed(1));
    var chip = $('qTimerChip'); chip.classList.toggle('bad', frac <= 0.25);
  }

  function lockOptions() {
    var btns = $('qOptions').children;
    for (var i = 0; i < btns.length; i++) btns[i].disabled = true;
  }

  function answer(idx) {
    if (quiz.locked) return;
    quiz.locked = true;
    stopTimer(); lockOptions();
    var item = quiz.list[quiz.idx];
    var chosen = item.opts[idx], btns = $('qOptions').children;
    for (var i = 0; i < item.opts.length; i++) {
      if (item.opts[i].ok) btns[i].classList.add('right');
      else if (i === idx) btns[i].classList.add('wrong');
    }
    if (chosen.ok) {
      quiz.correct++;
      $('qFeedback').innerHTML = '✅ 答对了！<span style="color:#9fb0c6">' + item.tip + '</span>';
      afterAnswer(false);
    } else {
      wrongStep('❌ 答错了。正确答案是「' + item.opts.filter(function (o) { return o.ok; })[0].t + '」。' + item.tip);
    }
  }

  function onTimeout() {
    if (quiz.locked) return;
    quiz.locked = true;
    stopTimer(); lockOptions();
    var item = quiz.list[quiz.idx];
    var btns = $('qOptions').children;
    for (var i = 0; i < item.opts.length; i++) if (item.opts[i].ok) btns[i].classList.add('right');
    $('qFeedback').innerHTML = '⏰ 时间到了！正确答案是「' + item.opts.filter(function (o) { return o.ok; })[0].t + '」。' + item.tip;
    wrongStep('');
  }

  function wrongStep(msg) {
    if (msg) $('qFeedback').innerHTML = msg;
    if (nowMs() < quiz.shieldUntil) {
      $('qFeedback').innerHTML += '<br>🛡️ 护盾生效，这一次答错被保护了！';
      afterAnswer(false);
      return;
    }
    quiz.wrong++;
    quiz.pollution = clamp(quiz.wrong / WRONG_LIMIT, 0, 1);
    renderEarth(quiz.pollution);
    updateHud();
    if (quiz.pollution >= 1) afterAnswer(true, true);
    else afterAnswer(false);
  }

  function afterAnswer(isWrong, isDead) {
    var delay = isDead ? 1200 : 1500;
    if (quiz.timeBonusQ > 0) quiz.timeBonusQ--;
    setTimeout(function () {
      if (isDead) return finish(false);
      quiz.answered++;
      checkMilestones();
      quiz.idx++;
      var a = quiz.answered;
      if (a > 0 && a % GAS_EVERY === 0) openGasGame();
      else if (a > 0 && a % POWER_EVERY === 0) openPowerPick();
      else nextQuestion();
    }, delay);
  }

  // 答对里程碑：赢一局（轮盘机会）+ 单车券
  function checkMilestones() {
    var w = Math.floor(quiz.correct / WIN_EVERY);
    if (w > quiz.wonRounds) {
      quiz.wonRounds = w; spinAvail = true; updateSpinBtn();
      toast('🎉 答对 ' + (w * WIN_EVERY) + ' 题，赢下一局！获得 1 次命运轮盘机会');
    }
    var b = Math.floor(quiz.correct / BIKE_EVERY);
    if (b > quiz.bikeEarned) {
      quiz.bikeTickets += (b - quiz.bikeEarned); quiz.bikeEarned = b;
      updateBikeHud();
      toast('🚲 答对 ' + (b * BIKE_EVERY) + ' 题，获得 1 张单车券！');
    }
  }

  /* ---- 护盾计时显示 ---- */
  var shieldTick = null;
  function grantShield(sec) {
    quiz.shieldUntil = nowMs() + sec * 1000;
    if (shieldTick) clearInterval(shieldTick);
    shieldTick = setInterval(updateShieldHud, 250);
    updateShieldHud();
  }
  function updateShieldHud() {
    var chip = $('qShieldChip');
    var left = Math.ceil((quiz.shieldUntil - nowMs()) / 1000);
    if (left <= 0) {
      if (shieldTick) { clearInterval(shieldTick); shieldTick = null; }
      if (chip) chip.style.display = 'none';
      return;
    }
    if (chip) { chip.style.display = ''; chip.innerHTML = '🛡️ 保护 <b>' + left + '</b>s'; }
  }

  /* ---- 每答 5 题：道具三选一 ---- */
  var POWERUPS = [
    { key: 'count',  icon: '➕', name: '答题倍增', desc: '已答题数立刻 +5（答对统计也一起 +5）。' },
    { key: 'shield', icon: '🛡️', name: '30 秒护盾', desc: '接下来 30 秒内，答错也不会让地球毁灭。' },
    { key: 'time',   icon: '⏱️', name: '时间延长', desc: '接下来 5 道题，每道作答时间 +10 秒。' },
    { key: 'heal',   icon: '🌱', name: '地球净化', desc: '抹掉一块黑雾，撤销最近一次答错。' }
  ];
  function openPowerPick() {
    var picks = shuffle(POWERUPS.slice()).slice(0, 3);
    var box = $('powerOptions');
    if (!box) { nextQuestion(); return; }
    box.innerHTML = '';
    picks.forEach(function (pu) {
      var b = document.createElement('button');
      b.className = 'pwCard';
      b.innerHTML = '<div class="pwIcon">' + pu.icon + '</div><div class="pwName">' + pu.name + '</div><div class="pwDesc">' + pu.desc + '</div>';
      b.onclick = function () { applyPower(pu.key); hide('powerScreen'); show('quizScreen'); nextQuestion(); };
      box.appendChild(b);
    });
    var sub = $('powerSub');
    if (sub) sub.textContent = '已答 ' + quiz.answered + ' 题 · 从下面 3 个里选 1 个带走';
    hide('quizScreen'); show('powerScreen');
  }
  function applyPower(key) {
    if (key === 'count') {
      quiz.answered += 5; quiz.correct += 5;
      updateHud(); checkMilestones(); toast('➕ 已答题数 +5');
    } else if (key === 'shield') {
      grantShield(30); toast('🛡️ 获得 30 秒护盾');
    } else if (key === 'time') {
      quiz.timeBonusQ += 5; toast('⏱️ 接下来 5 题作答时间 +10 秒');
    } else if (key === 'heal') {
      quiz.wrong = Math.max(0, quiz.wrong - 1);
      quiz.pollution = clamp(quiz.wrong / WRONG_LIMIT, 0, 1);
      renderEarth(quiz.pollution); updateHud();
      toast('🌱 地球净化了一块黑雾');
    }
  }

  /* ============================================================
     五、有害气体雨（每答 10 题触发一次的小游戏）
     场景：街头 + 工厂 + 车流 + 货车；球形有害气体从天上落下，
     不能让它掉到地上——点它收集。收集 10 个气体可种 1 棵树，
     树越多气体出现越慢；种满 50 棵树或坚持 5 分钟即完成挑战。
     ============================================================ */
  var GasGame = (function () {
    var cvs = null, ctx = null, raf = null, running = false;
    var gases = [], puffs = [], trees = 0, collected = 0, missed = 0;
    var totalTime = 300, timeLeft = 0, spawnAcc = 0, bikeLeft = 0;
    var W = 360, H = 220, last = 0, smokeAcc = 0;
    var cars = [
      { x: 40, s: 26, truck: false }, { x: 150, s: 34, truck: true },
      { x: 250, s: 22, truck: false }, { x: 320, s: 30, truck: true }
    ];
    var onDone = null;

    function sizeCanvas() {
      if (!cvs) return;
      var p = cvs.parentNode;
      W = (p && p.clientWidth) ? p.clientWidth : 360;
      H = Math.max(200, Math.min(300, Math.round(W * 0.6)));
      cvs.style.height = H + 'px';
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      cvs.width = Math.round(W * dpr); cvs.height = Math.round(H * dpr);
      if (ctx && ctx.setTransform) ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    function makeGas() {
      var r = 12 + rnd() * 8;
      var cols = ['#7bd389', '#a855f7', '#f59e0b', '#38bdf8'];
      return { x: 24 + rnd() * (W - 48), y: -r, r: r, vy: 26 + rnd() * 26 + (totalTime - timeLeft) * 0.05, c: pick(cols) };
    }
    function spawnInterval() {
      var base = 1150;
      var slow = 1 / (1 + trees * 0.07);                                        // 树越多 → 间隔越长（出现越慢）
      var fast = Math.max(0.35, 1 - (totalTime - timeLeft) / totalTime * 0.6);   // 越到后面越快
      var iv = base * slow * fast;
      if (bikeLeft > 0) iv *= 2;                                                // 单车模式：气体出现量 −50%
      return Math.max(220, iv);
    }
    function mmss(s) { s = Math.max(0, Math.ceil(s)); return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }
    function updateHud() {
      var c = $('gasCollected'); if (c) c.textContent = collected;
      var t = $('gasTrees'); if (t) t.textContent = trees;
      var tm = $('gasTimer'); if (tm) tm.textContent = mmss(timeLeft);
      var bk = $('gasBike'); if (bk) bk.textContent = quiz.bikeTickets;
      var bp = $('btnPlant'); if (bp) bp.disabled = collected < 10;
      var bb = $('btnBike'); if (bb) { bb.textContent = '🚲 用单车券（' + quiz.bikeTickets + '）'; bb.disabled = quiz.bikeTickets <= 0 || bikeLeft > 0; }
    }
    function collectAt(x, y) {
      for (var i = gases.length - 1; i >= 0; i--) {
        var g = gases[i], dx = x - g.x, dy = y - g.y;
        if (dx * dx + dy * dy <= (g.r + 16) * (g.r + 16)) { gases.splice(i, 1); collected++; updateHud(); return true; }
      }
      return false;
    }
    function plant() {
      if (collected < 10) { toast('还差 ' + (10 - collected) + ' 个气体才能种树'); return false; }
      collected -= 10; trees++; updateHud();
      if (trees >= 50) finish(true);
      return true;
    }
    function useBike() {
      if (quiz.bikeTickets <= 0 || bikeLeft > 0) return false;
      quiz.bikeTickets--; bikeLeft = 20; updateHud(); updateBikeHud();
      toast('🚲 全城骑上单车，气体出现量减半！');
      return true;
    }
    function loop(ts) {
      if (!running) return;
      var t = (typeof ts === 'number' && isFinite(ts) && ts > last) ? ts : nowMs();
      var dt = t - last; if (!isFinite(dt) || dt <= 0) dt = 16; if (dt > 100) dt = 100;
      last = t;
      var dts = dt / 1000;
      timeLeft -= dts; if (timeLeft < 0) timeLeft = 0;
      if (bikeLeft > 0) bikeLeft = Math.max(0, bikeLeft - dts);
      spawnAcc += dt; smokeAcc += dt;
      var iv = spawnInterval();
      while (spawnAcc >= iv && timeLeft > 0 && running) { spawnAcc -= iv; gases.push(makeGas()); }
      for (var i = gases.length - 1; i >= 0; i--) {
        var g = gases[i]; g.y += g.vy * dts;
        if (g.y >= H - 26) { puffs.push({ x: g.x, y: H - 30, r: g.r * 1.5, life: 1 }); gases.splice(i, 1); missed++; }
      }
      for (var p = puffs.length - 1; p >= 0; p--) { puffs[p].life -= dts * 0.7; if (puffs[p].life <= 0) puffs.splice(p, 1); }
      for (var c = 0; c < cars.length; c++) { var car = cars[c]; car.x += car.s * dts * (bikeLeft > 0 ? 0.6 : 1); if (car.x > W + 70) car.x = -70; }
      updateHud(); render();
      if (timeLeft <= 0) { finish(true); return; }
      raf = requestAnimationFrame(loop);
    }
    function finish(ok) {
      if (!running) return;
      running = false;
      if (raf) { try { cancelAnimationFrame(raf); } catch (e) {} raf = null; }
      var banner = $('gasBanner');
      if (banner) {
        banner.style.display = '';
        banner.textContent = trees >= 50
          ? '🌳 你种满 50 棵树，挑战完成！空气清新了。'
          : '⏱️ 你坚持了 5 分钟，挑战完成！继续答题吧。';
      }
      setTimeout(function () {
        if (banner) banner.style.display = 'none';
        hide('gasScreen'); show('quizScreen');
        if (onDone) onDone();
      }, 2200);
    }
    function stop() {
      running = false;
      if (raf) { try { cancelAnimationFrame(raf); } catch (e) {} raf = null; }
    }
    function start(done) {
      cvs = $('gasCanvas');
      if (cvs && cvs.getContext) { try { ctx = cvs.getContext('2d'); } catch (e) { ctx = null; } }
      onDone = done;
      gases = []; puffs = []; trees = 0; collected = 0; missed = 0;
      totalTime = 300; timeLeft = totalTime; spawnAcc = 0; bikeLeft = 0;
      running = true; sizeCanvas(); last = nowMs(); updateHud();
      var banner = $('gasBanner'); if (banner) banner.style.display = 'none';
      hide('quizScreen'); show('gasScreen');
      raf = requestAnimationFrame(loop);
    }
    function render() {
      if (!ctx) return;
      var g = ctx, road = H - 26;
      g.clearRect(0, 0, W, H);
      // 天空（越脏越暗）
      g.fillStyle = '#20293b'; g.fillRect(0, 0, W, road);
      g.fillStyle = bikeLeft > 0 ? '#2b4a63' : '#3a3346'; g.fillRect(0, 0, W, road * 0.5);
      // 工厂
      g.font = '30px serif'; g.textAlign = 'center';
      g.fillText('🏭', W * 0.16, road - 6);
      g.fillText('🏭', W * 0.82, road - 6);
      // 烟
      g.globalAlpha = 0.25; g.fillStyle = '#8fa3bd';
      for (var s = 0; s < 3; s++) {
        var sy = road - 40 - ((smokeAcc * 0.02 + s * 22) % 60);
        g.beginPath(); g.arc(W * 0.16, sy, 8 + s * 2, 0, 7); g.fill();
        g.beginPath(); g.arc(W * 0.82, road - 30 - ((smokeAcc * 0.018 + s * 20) % 60), 8 + s * 2, 0, 7); g.fill();
      }
      g.globalAlpha = 1;
      // 马路
      g.fillStyle = '#10151f'; g.fillRect(0, road, W, H - road);
      g.strokeStyle = '#6b7a90'; g.lineWidth = 3;
      if (g.setLineDash) g.setLineDash([14, 12]);
      g.beginPath(); g.moveTo(0, road + (H - road) / 2); g.lineTo(W, road + (H - road) / 2); g.stroke();
      if (g.setLineDash) g.setLineDash([]);
      // 树（沿人行道排开）
      g.font = '20px serif';
      var shownTrees = Math.min(trees, 22);
      for (var ti = 0; ti < shownTrees; ti++) g.fillText('🌳', 16 + (ti % 22) * ((W - 24) / 22), road - 2);
      // 车辆 / 单车
      for (var ci = 0; ci < cars.length; ci++) {
        var car = cars[ci];
        if (bikeLeft > 0) { g.font = '18px serif'; g.fillText('🚲', car.x, road + 20); }
        else {
          var cw = car.truck ? 40 : 26, ch = car.truck ? 22 : 16;
          g.fillStyle = car.truck ? '#e2e8f0' : '#93c5fd';
          g.fillRect(car.x, road + 6, cw, ch);
          g.fillStyle = '#0b0f16';
          g.beginPath(); g.arc(car.x + 7, road + ch + 7, 4, 0, 7); g.fill();
          g.beginPath(); g.arc(car.x + cw - 7, road + ch + 7, 4, 0, 7); g.fill();
        }
      }
      // 掉落的气体（球体）
      for (var i = 0; i < gases.length; i++) {
        var ga = gases[i];
        g.beginPath(); g.arc(ga.x, ga.y, ga.r, 0, 7); g.fillStyle = ga.c; g.fill();
        g.beginPath(); g.arc(ga.x - ga.r * 0.3, ga.y - ga.r * 0.3, ga.r * 0.35, 0, 7); g.fillStyle = 'rgba(255,255,255,.7)'; g.fill();
        g.strokeStyle = 'rgba(0,0,0,.25)'; g.lineWidth = 2; g.beginPath(); g.arc(ga.x, ga.y, ga.r, 0, 7); g.stroke();
      }
      // 落地污染
      for (var p = 0; p < puffs.length; p++) {
        var pf = puffs[p]; g.globalAlpha = Math.max(0, pf.life) * 0.6; g.fillStyle = '#111827';
        g.beginPath(); g.arc(pf.x, pf.y, pf.r, 0, 7); g.fill();
      }
      g.globalAlpha = 1;
    }
    return {
      start: start, stop: stop, collectAt: collectAt, plant: plant, useBike: useBike,
      _state: function () { return { running: running, gases: gases.length, trees: trees, collected: collected, missed: missed, timeLeft: timeLeft, bikeLeft: bikeLeft }; },
      _spawn: function () { gases.push(makeGas()); },
      _collectAt: function (x, y) { return collectAt(x, y); },
      _plant: function () { return plant(); },
      _bike: function () { return useBike(); },
      _addCollected: function (n) { collected += n; updateHud(); },
      _advance: function (sec) { timeLeft = Math.max(0, timeLeft - sec); updateHud(); if (timeLeft <= 0) finish(true); }
    };
  })();
  function openGasGame() { GasGame.start(function () { nextQuestion(); }); }

  /* ============================================================
     六、排行榜（本机记录：全部参与者的答题数 + 你的最高纪录）
     ============================================================ */
  var KEY_LB = 'airlife3d.leaderboard';
  var SEED_LB = [
    { name: '清风骑士', n: 96 },
    { name: '蓝天守护神', n: 72 },
    { name: '绿色先锋', n: 48 },
    { name: '环保学徒', n: 24 },
    { name: '初出茅庐的守护者', n: 12 }
  ];
  function loadLb() { try { var raw = localStorage.getItem(KEY_LB); return raw ? JSON.parse(raw) : {}; } catch (e) { return {}; } }
  function saveLb(o) { try { localStorage.setItem(KEY_LB, JSON.stringify(o)); } catch (e) {} }
  function recordRun(n) { var lb = loadLb(); if (n > (lb.best || 0)) { lb.best = n; saveLb(lb); } return loadLb(); }
  function renderBoard() {
    var lb = loadLb(), best = lb.best || 0;
    var rows = SEED_LB.concat([{ name: '你', n: best, me: true }]).sort(function (a, b) { return b.n - a.n; });
    var box = $('boardList');
    if (box) {
      box.innerHTML = '';
      rows.forEach(function (r, i) {
        var d = document.createElement('div');
        d.className = 'lbRow' + (r.me ? ' me' : '');
        d.innerHTML = '<span class="lbRank">' + (i + 1) + '</span><span class="lbName">' + r.name + '</span><span class="lbNum">' + r.n + ' 题</span>';
        box.appendChild(d);
      });
    }
    var mb = $('boardMyBest');
    if (mb) mb.textContent = best ? ('你的最高纪录：' + best + ' 题') : '你还没有完整记录，去答几题吧！';
  }
  var boardFrom = 'startScreen';
  function openBoard(from) { boardFrom = from; hide(from); show('boardScreen'); renderBoard(); }

  function titleFor(correct) {
    if (correct >= 60) return '永恒守护神 · 星球重生';
    if (correct >= 40) return '地球重塑者';
    if (correct >= 20) return '完美守护者 · 地球之心';
    if (correct >= 18) return '蓝天守护神';
    if (correct >= 16) return '清风骑士';
    if (correct >= 14) return '绿色先锋';
    if (correct >= 12) return '环保学徒';
    return '初出茅庐的守护者';
  }

  function finish(win) {
    stopTimer();
    GasGame.stop();
    updateShieldHud();
    if (win) spinAvail = true;
    recordRun(quiz.answered);
    $('resVerdict').textContent = win ? '🌍' : '🌫️';
    $('resTitle').textContent = win ? '你守住了地球！' : '地球被黑色吞噬了…';
    $('resSub').textContent = win
      ? '一轮旅途走完，地球还能自由地呼吸。'
      : '污染蔓延到了整颗星球，这一局到此为止——但你走过的每一步都算数。';
    $('resCorrect').textContent = quiz.correct;
    $('resWrong').textContent = quiz.wrong;
    $('resAnswered').textContent = quiz.answered;
    $('resTitleName').textContent = titleFor(quiz.correct);
    var sb = $('btnSpin'); if (sb) sb.style.display = spinAvail ? 'inline-flex' : 'none';
    var hint = $('resSpinHint');
    if (hint) hint.textContent = spinAvail
      ? '🏆 你有转动的机会，去试试运气吧！'
      : '答对每 20 题赢下一局，才有 1 次转动命运轮盘的机会。';
    ['quizScreen', 'powerScreen', 'gasScreen'].forEach(hide);
    show('resultScreen');
    refreshStartCounts();
  }

  /* ============================================================
     五、命运轮盘 & 奖牌册
     ============================================================ */
  function rollOutcome() {
    var total = 0; WHEEL_SLICES.forEach(function (s) { total += s.p; });
    var r = rnd() * total;
    for (var i = 0; i < WHEEL_SLICES.length; i++) { r -= WHEEL_SLICES[i].p; if (r <= 0) return WHEEL_SLICES[i].key; }
    return WHEEL_SLICES[WHEEL_SLICES.length - 1].key;
  }
  function sliceIndex(key) { for (var i = 0; i < WHEEL_SLICES.length; i++) if (WHEEL_SLICES[i].key === key) return i; return 0; }

  // 按概率算扇区角度（给极小概率一个最小可见角，避免 0.1% 看不见）
  var wheelSpans = [];
  function computeSpans(minDeg) {
    var min = minDeg * Math.PI / 180, raw = [], sum = 0;
    WHEEL_SLICES.forEach(function (s) { var a = Math.max(s.p / 100 * Math.PI * 2, min); raw.push(a); sum += a; });
    var k = Math.PI * 2 / sum, acc = 0;
    wheelSpans = raw.map(function (a) { var o = { start: acc, span: a * k }; acc += a * k; return o; });
  }
  function hexLum(hex) {
    var m = /^#?([0-9a-f]{6})$/i.exec(hex); if (!m) return 1;
    var n = parseInt(m[1], 16);
    return (0.299 * ((n >> 16) & 255) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255)) / 255;
  }
  function drawWheel(rot) {
    var cvs = $('wheel'); if (!cvs || !cvs.getContext) return;
    if (!wheelSpans.length) computeSpans(13);
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var size = cvs.clientWidth || 280;
    cvs.width = size * dpr; cvs.height = size * dpr;
    var g = cvs.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.clearRect(0, 0, size, size);
    var cx = size / 2, cy = size / 2, R = size / 2 - 10;
    WHEEL_SLICES.forEach(function (s, i) {
      var a0 = rot + wheelSpans[i].start, a1 = a0 + wheelSpans[i].span;
      g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, R, a0, a1); g.closePath();
      g.fillStyle = s.color; g.fill();
      g.strokeStyle = '#0b1220'; g.lineWidth = 1.5; g.stroke();
      var mid = (a0 + a1) / 2;
      g.save(); g.translate(cx, cy); g.rotate(mid);
      if (Math.cos(mid) < 0) g.rotate(Math.PI);
      g.textAlign = 'center'; g.textBaseline = 'middle';
      var dark = hexLum(s.color) > 0.6;
      g.fillStyle = dark ? '#0b1220' : '#ffffff';
      g.font = 'bold 13px -apple-system,"PingFang SC",sans-serif';
      g.fillText(s.label, R * 0.68, 0);
      g.font = '11px -apple-system,"PingFang SC",sans-serif';
      g.globalAlpha = 0.9; g.fillText(s.p + '%', R * 0.45, 0); g.globalAlpha = 1;
      g.restore();
    });
    g.beginPath(); g.arc(cx, cy, R * 0.24, 0, 7); g.fillStyle = '#0b1220'; g.fill();
    g.strokeStyle = '#22d3ee'; g.lineWidth = 3; g.stroke();
    // 顶部指针
    g.beginPath(); g.moveTo(cx, cy - R - 3); g.lineTo(cx - 9, cy - R + 13); g.lineTo(cx + 9, cy - R + 13); g.closePath();
    g.fillStyle = '#e8eef7'; g.strokeStyle = '#0b1220'; g.lineWidth = 2; g.fill(); g.stroke();
  }
  var wheelRot = 0;
  function spinWheel(key, cb) {
    if (!wheelSpans.length) computeSpans(13);
    var idx = sliceIndex(key);
    var mid = wheelSpans[idx].start + wheelSpans[idx].span / 2;
    var target = -Math.PI / 2 - mid + Math.PI * 2 * 5;   // 让指针落在该扇区正中
    var start = performance.now ? performance.now() : Date.now(), dur = 2900, from = wheelRot;
    function step() {
      var now = performance.now ? performance.now() : Date.now();
      var p = clamp((now - start) / dur, 0, 1), e = 1 - Math.pow(1 - p, 3);
      wheelRot = from + (target - from) * e;
      drawWheel(wheelRot);
      if (p < 1) requestAnimationFrame(step); else { wheelRot %= Math.PI * 2; cb(); }
    }
    requestAnimationFrame(step);
  }
  function revealMedal(key) {
    if (key === 'none') {
      $('medalResult').innerHTML =
        '<div class="medalCard" style="border-color:#475569">' +
        '<div class="medalIcon">🌫️</div>' +
        '<div class="medalRarity" style="color:#94a3b8">✖ 谢谢惠顾</div>' +
        '<div class="medalName" style="color:#94a3b8">这次没有奖牌</div>' +
        '<div class="medalDesc">雾霾把奖牌藏起来啦，回去再赢一局试试运气。</div></div>';
      return;
    }
    var m = pick(medalsOfRarity(key)), isNew = !owned.has(m.id), r = RARITIES[key];
    owned.add(m.id); saveAll();
    $('medalResult').innerHTML =
      '<div class="medalCard" style="border-color:' + r.color + '">' +
      '<div class="medalIcon">' + m.icon + '</div>' +
      '<div class="medalRarity" style="color:' + r.color + '">' + r.icon + ' ' + r.name + '</div>' +
      '<div class="medalName">' + m.name + '</div>' +
      '<div class="medalDesc">' + m.desc + '</div>' +
      '<div style="font-size:12px;color:var(--dim);margin-top:8px">' + (isNew ? '🎉 新奖牌！' : '（已拥有）') + '</div></div>';
    var note = document.createElement('div');
    note.style.cssText = 'color:#9fb0c6;font-size:12.5px;margin-top:6px;line-height:1.5';
    note.textContent = randomOutcome();
    $('medalResult').appendChild(note);
    refreshStartCounts();
  }
  var bookFilter = 'all', bookFrom = 'startScreen';
  function renderBook() {
    var grid = $('bookGrid'); if (!grid) return; grid.innerHTML = '';
    MEDALS.filter(function (m) { return bookFilter === 'all' || m.rarity === bookFilter; }).forEach(function (m) {
      var d = document.createElement('div'); d.className = 'gItem' + (owned.has(m.id) ? ' owned' : '');
      var r = RARITIES[m.rarity];
      d.innerHTML = '<span class="rn" style="color:' + r.color + '">' + r.icon + '</span><span class="gi">' + m.icon + '</span>' + (owned.has(m.id) ? m.name : '？？？');
      grid.appendChild(d);
    });
    $('bookProg').textContent = '已收集 ' + owned.size + ' / ' + MEDALS.length;
  }
  function buildFilters() {
    var box = $('bookFilters'); if (!box) return; box.innerHTML = '';
    [['all', '全部']].concat(RARITY_ORDER.map(function (k) { return [k, RARITIES[k].name]; })).forEach(function (d) {
      var b = document.createElement('button'); b.textContent = d[1];
      if (bookFilter === d[0]) b.className = 'on';
      b.onclick = function () { bookFilter = d[0]; buildFilters(); renderBook(); };
      box.appendChild(b);
    });
  }
  function openBook(from) { bookFrom = from; hide(from); show('bookScreen'); buildFilters(); renderBook(); }
  function refreshStartCounts() { var e = $('startCount'); if (e) e.textContent = owned.size; }

  /* ============================================================
     七、绑定 & 启动
     ============================================================ */
  var gachaFrom = 'quizScreen';
  function updateGacha() {
    var go = $('btnSpinGo');
    if (go) { go.disabled = !spinAvail || spinning; go.style.opacity = spinAvail ? '1' : '.45'; }
    var h = $('gachaHint');
    if (h) h.textContent = spinAvail ? '🏆 有 1 次机会，转动吧！' : '暂时没有机会，答对 20 题赢下一局再来。';
  }
  function openGacha(from) {
    gachaFrom = from; stopTimer();
    hide(from); show('gachaScreen');
    $('medalResult').innerHTML = ''; wheelRot = 0; drawWheel(0); updateGacha();
  }
  function closeGacha() {
    hide('gachaScreen'); show(gachaFrom);
    if (gachaFrom === 'quizScreen') resumeTimer();
    updateSpinBtn(); refreshStartCounts();
  }
  function bindButtons() {
    $('btnStart').onclick = function () { startQuiz(); };
    $('btnBook').onclick = function () { openBook('startScreen'); };
    $('btnBoard').onclick = function () { openBoard('startScreen'); };
    $('btnBook2').onclick = function () { openBook('resultScreen'); };
    $('btnBoard2').onclick = function () { openBoard('resultScreen'); };
    $('btnBook3').onclick = function () { openBook('gachaScreen'); };
    $('btnBookBack').onclick = function () { hide('bookScreen'); show(bookFrom); refreshStartCounts(); if (bookFrom === 'gachaScreen') updateGacha(); };
    $('btnBoardBack').onclick = function () { hide('boardScreen'); show(boardFrom); };
    $('btnSpin').onclick = function () { if (!spinAvail) return; openGacha('resultScreen'); };
    $('btnSpinInline').onclick = function () { if (!spinAvail) return; openGacha('quizScreen'); };
    $('btnSpinGo').onclick = function () {
      if (!spinAvail || spinning) return;
      spinning = true; spinAvail = false; updateGacha(); updateSpinBtn();
      var key = rollOutcome(); quiz.spinKey = key;
      spinWheel(key, function () { spinning = false; revealMedal(key); updateGacha(); });
    };
    $('btnGachaBack').onclick = function () { closeGacha(); };
    $('btnAgain1').onclick = function () { startQuiz(); };
    // 有害气体雨：底部三个选项
    $('btnPlant').onclick = function () { GasGame.plant(); };
    $('btnBike').onclick = function () { GasGame.useBike(); };
    $('btnGasEnd').onclick = function () { GasGame.stop(); hide('gasScreen'); show('quizScreen'); nextQuestion(); };
    var gc = $('gasCanvas');
    if (gc && gc.addEventListener) gc.addEventListener('pointerdown', function (e) {
      var x, y;
      if (typeof e.offsetX === 'number') { x = e.offsetX; y = e.offsetY; }
      else if (gc.getBoundingClientRect) {
        var r = gc.getBoundingClientRect();
        x = (e.clientX - r.left) * ((gc.clientWidth / r.width) || 1);
        y = (e.clientY - r.top) * ((gc.clientHeight / r.height) || 1);
      } else return;
      GasGame._collectAt(x, y);
    });
  }

  function boot() {
    owned = loadSet(KEY_COL);
    buildStains();
    bindButtons();
    refreshStartCounts();
    renderEarth(0);
    updateGacha(); updateBikeHud(); updateSpinBtn();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

  // 供无头测试使用
  window.__QUIZ__ = {
    getQuiz: function () { return quiz; },
    QUESTIONS: QUESTIONS, MEDALS: MEDALS, RARITIES: RARITIES, WHEEL_SLICES: WHEEL_SLICES, POWERUPS: POWERUPS,
    spinAvail: function () { return spinAvail; },
    bikeTickets: function () { return quiz.bikeTickets; },
    _start: function () { startQuiz(); },
    _answer: function (i) { answer(i); },
    _timeout: function () { onTimeout(); },
    _roll: function () { return rollOutcome(); },
    _reveal: function (k) { revealMedal(k); },
    _grantSpin: function () { spinAvail = true; updateGacha(); updateSpinBtn(); },
    _wheel: function () { return { rot: wheelRot, spans: wheelSpans }; },
    _openPower: function () { openPowerPick(); },
    _applyPower: function (k) { applyPower(k); },
    _openGas: function () { openGasGame(); },
    _gas: GasGame,
    _best: function () { return (loadLb().best || 0); },
    _record: function (n) { return recordRun(n); }
  };
})();
</script>
</body>
</html>
