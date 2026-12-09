"""Premium landing page for the existing Streamlit interview application."""

import streamlit as st
import streamlit.components.v1 as components


LANDING_HTML = r"""
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>MyInterview AI</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    :root {
      --blue:#00F05A; --blue-dark:#00D94F; --navy:#F5F7F5;
      --blue-50:#151A17; --slate:#929A94; --line:#252C27;
      --soft:#090B0A; --white:#151A17; --lime:#00F05A;
    }
    * { box-sizing:border-box; }
    html { scroll-behavior:smooth; }
    body { margin:0; padding-top:76px; font-family:"Inter",Arial,sans-serif; color:var(--navy); background:var(--soft); -webkit-font-smoothing:antialiased; }
    a { color:inherit; text-decoration:none; }
    button { font:inherit; }
    .container { width:min(1180px, calc(100% - 48px)); margin-inline:auto; }
    .nav { position:fixed; top:0; left:0; right:0; z-index:50; height:76px; border-bottom:1px solid rgba(220,231,220,.9); background:rgba(255,255,255,.96); backdrop-filter:blur(14px); }
    .nav-inner { height:100%; display:grid; grid-template-columns:1fr auto 1fr; align-items:center; }
    .brand { display:inline-flex; align-items:center; gap:10px; font-size:18px; font-weight:800; letter-spacing:-.4px; }
    .brand-mark { width:36px; height:36px; border-radius:10px; background:var(--blue); display:grid; place-items:center; box-shadow:0 8px 20px rgba(24,61,50,.18); }
    .brand-mark svg { width:20px; height:20px; }
    .brand-copy { display:grid; gap:3px; line-height:1.15; }
    .brand-copy strong { font-size:16px; }
    .brand-copy small { color:var(--slate); font-size:8px; font-weight:700; letter-spacing:0; }
    .nav-links { display:flex; align-items:center; gap:32px; font-size:14px; font-weight:700; color:#4e6256; }
    .nav-links a { transition:.2s ease; }
    .nav-links a:hover { color:var(--blue); }
    .nav-action { justify-self:end; display:flex; align-items:center; gap:9px; }
    .btn { min-height:48px; border-radius:9px; display:inline-flex; align-items:center; justify-content:center; gap:9px; padding:0 20px; border:1px solid transparent; font-weight:800; font-size:14px; cursor:pointer; transition:transform .18s ease, box-shadow .18s ease, background .18s ease; }
    .btn:hover { transform:translateY(-2px); }
    .btn-primary { color:#102a24; background:var(--lime); box-shadow:0 10px 24px rgba(105,151,59,.2); }
    .btn-primary:hover { background:#c4f783; box-shadow:0 14px 28px rgba(105,151,59,.26); }
    .btn-secondary { background:white; border-color:var(--line); color:var(--navy); }
    .btn-secondary:hover { border-color:#a9c5a9; box-shadow:0 10px 24px rgba(16,42,36,.08); }
    .menu-button { display:none; width:44px; height:44px; border:1px solid var(--line); border-radius:9px; background:white; align-items:center; justify-content:center; cursor:pointer; }
    .hero { overflow:hidden; background:radial-gradient(ellipse at 86% 30%,rgba(183,243,107,.13),transparent 30%),linear-gradient(180deg,#fff 0%,#fff 65%,#f7f8f3 100%); }
    .hero-inner { min-height:690px; display:grid; grid-template-columns:.92fr 1.08fr; gap:54px; align-items:center; padding-top:56px; padding-bottom:68px; }
    .badge { display:inline-flex; align-items:center; gap:9px; height:34px; padding:0 12px; border:1px solid #dce7dc; border-radius:999px; background:var(--blue-50); color:var(--blue); font-size:11px; font-weight:800; letter-spacing:.08em; }
    .badge-dot { width:7px; height:7px; border-radius:50%; background:var(--lime); box-shadow:0 0 0 4px rgba(183,243,107,.26); }
    h1 { margin:22px 0 22px; max-width:620px; font-size:64px; line-height:1.02; letter-spacing:-3.5px; font-weight:800; }
    h1 span { color:var(--blue); }
    .hero-copy { max-width:590px; margin:0; color:var(--slate); font-size:18px; line-height:1.75; }
    .hero-actions { display:flex; gap:12px; margin-top:30px; }
    .support { margin:16px 0 0; color:#78887d; font-size:12px; line-height:1.6; }
    .mock-shell { position:relative; }
    .mock-shell::before { content:""; position:absolute; width:420px; height:420px; border-radius:50%; background:var(--blue-50); right:-60px; bottom:-80px; z-index:-1; }
    .browser { border:1px solid var(--line); border-radius:16px; background:white; box-shadow:0 28px 70px rgba(16,42,36,.14), 0 4px 12px rgba(16,42,36,.05); overflow:hidden; }
    .browser-bar { height:54px; border-bottom:1px solid var(--line); display:flex; align-items:center; justify-content:space-between; padding:0 16px; background:#fbfcf9; }
    .browser-title { display:flex; align-items:center; gap:9px; font-size:12px; font-weight:800; }
    .window-dots { display:flex; gap:5px; }
    .window-dots i { width:7px; height:7px; border-radius:50%; background:#c6d2c7; }
    .timer { color:var(--blue); font-size:11px; font-weight:800; background:var(--blue-50); border:1px solid var(--line); border-radius:6px; padding:7px 9px; }
    .session { display:grid; grid-template-columns:1fr 1fr; gap:10px; padding:12px; background:var(--soft); }
    .video-panel { height:230px; border-radius:10px; border:1px solid var(--line); background:#102a24; position:relative; overflow:hidden; }
    .video-panel.ai { background:linear-gradient(145deg,#183d32,#102a24); }
    .video-panel.ai::after { content:""; position:absolute; width:170px; height:170px; border-radius:50%; left:50%; bottom:-95px; transform:translateX(-50%); background:#315246; }
    .avatar-head { position:absolute; width:66px; height:66px; border-radius:50%; background:#e8f3e8; left:50%; top:54px; transform:translateX(-50%); z-index:2; }
    .avatar-head::before { content:""; position:absolute; width:42px; height:42px; border:5px solid #b7f36b; border-bottom:0; border-radius:50% 50% 20% 20%; left:7px; top:-18px; }
    .avatar-head::after { content:""; position:absolute; width:9px; height:9px; border-radius:50%; background:#183d32; left:18px; top:28px; box-shadow:21px 0 #183d32; }
    .video-label { position:absolute; left:10px; bottom:9px; z-index:3; color:white; font-size:9px; font-weight:800; background:rgba(16,42,36,.78); border-radius:5px; padding:5px 7px; }
    .candidate-view { background:linear-gradient(145deg,#d9e3d8,#a9b9aa); }
    .candidate-view::before { content:""; position:absolute; width:58px; height:58px; border-radius:50%; background:#e8f3e8; left:50%; top:64px; transform:translateX(-50%); }
    .candidate-view::after { content:""; position:absolute; width:150px; height:100px; border-radius:50% 50% 0 0; background:#718778; left:50%; bottom:-45px; transform:translateX(-50%); }
    .question-card { margin:0 12px 12px; border:1px solid var(--line); border-radius:10px; padding:13px 14px; background:white; }
    .question-card small { color:var(--blue); font-weight:800; }
    .question-card p { margin:7px 0 0; font-size:11px; line-height:1.55; font-weight:700; }
    .mode-row { display:flex; align-items:center; justify-content:space-between; padding:0 12px 12px; }
    .mode-toggle { display:flex; background:#eef2f7; border-radius:7px; padding:3px; font-size:9px; font-weight:800; }
    .mode-toggle span { padding:6px 9px; border-radius:5px; }
    .mode-toggle .active { background:white; color:var(--blue); box-shadow:0 1px 4px rgba(15,23,42,.08); }
    .live { display:flex; align-items:center; gap:6px; color:var(--slate); font-size:9px; font-weight:800; }
    .live i { width:7px; height:7px; border-radius:50%; background:var(--lime); box-shadow:0 0 0 3px var(--blue-50); }
    .score-float { position:absolute; right:-28px; bottom:-30px; width:190px; border:1px solid var(--line); border-radius:12px; background:white; padding:12px; box-shadow:0 18px 40px rgba(16,42,36,.14); }
    .score-float small { color:var(--blue); font-size:9px; font-weight:800; letter-spacing:.06em; text-transform:uppercase; }
    .score-float strong { display:block; margin-top:5px; font-size:13px; }
    .value-strip { border-top:1px solid var(--line); border-bottom:1px solid var(--line); background:#fff; }
    .values { min-height:88px; display:grid; grid-template-columns:repeat(4,1fr); align-items:center; }
    .value { display:flex; align-items:center; justify-content:center; gap:10px; min-height:38px; border-right:1px solid var(--line); font-size:13px; font-weight:800; }
    .value:last-child { border-right:0; }
    .value svg { width:18px; height:18px; color:var(--blue); }
    section { scroll-margin-top:92px; }
    .section { padding:112px 0; }
    .section-alt { background:var(--soft); }
    .section-head { max-width:720px; margin:0 auto 50px; text-align:center; }
    .section-head h2 { margin:0 0 14px; font-size:44px; line-height:1.12; letter-spacing:-2.2px; }
    .section-head p { margin:0; color:var(--slate); font-size:17px; line-height:1.7; }
    .problem-grid, .feature-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:18px; }
    .card { border:1px solid var(--line); border-radius:13px; background:white; padding:28px; transition:.22s ease; }
    .card:hover { transform:translateY(-5px); border-color:#b6cbb7; box-shadow:0 16px 36px rgba(16,42,36,.07); }
    .icon-box { width:44px; height:44px; border-radius:10px; background:var(--blue-50); color:var(--blue); display:grid; place-items:center; margin-bottom:22px; }
    .icon-box svg { width:21px; height:21px; }
    .card h3 { margin:0 0 10px; font-size:18px; letter-spacing:-.4px; }
    .card p { margin:0; color:var(--slate); line-height:1.7; font-size:14px; }
    .process { position:relative; display:grid; grid-template-columns:repeat(3,1fr); gap:28px; }
    .process::before { content:""; position:absolute; height:1px; background:#dce7dc; left:16.66%; right:16.66%; top:52px; }
    .step { position:relative; z-index:2; }
    .step-num { width:104px; height:104px; margin:0 auto 24px; border:1px solid var(--line); border-radius:50%; background:white; display:grid; place-items:center; box-shadow:0 0 0 8px var(--soft); }
    .step-num strong { width:58px; height:58px; border-radius:50%; background:var(--lime); color:#102a24; display:grid; place-items:center; font-size:17px; }
    .step-copy { text-align:center; min-height:145px; }
    .step-copy small { color:var(--blue); font-size:11px; font-weight:800; letter-spacing:.08em; }
    .step-copy h3 { margin:8px 0 10px; font-size:20px; }
    .step-copy p { margin:0; color:var(--slate); font-size:14px; line-height:1.68; }
    .step-visual { height:238px; border:1px solid var(--line); border-radius:13px; background:white; padding:18px; box-shadow:0 12px 30px rgba(15,23,42,.05); }
    .upload-ui { height:100%; border:1.5px dashed #b6cbb7; border-radius:10px; background:#fbfcf9; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
    .pdf-icon { width:50px; height:58px; border:1px solid var(--line); border-radius:7px; background:white; display:grid; place-items:center; color:var(--blue); box-shadow:0 8px 18px rgba(24,61,50,.08); }
    .upload-ui strong { margin-top:12px; font-size:12px; }
    .upload-ui span { margin-top:5px; color:#78887d; font-size:10px; }
    .upload-success { margin-top:11px; color:#183d32; background:#e8f3e8; border-radius:6px; padding:6px 8px; font-size:9px; font-weight:800; }
    .compact-interview { height:100%; display:flex; flex-direction:column; }
    .compact-head { height:32px; display:flex; justify-content:space-between; align-items:center; border-bottom:1px solid var(--line); color:var(--slate); font-size:9px; font-weight:800; }
    .compact-body { flex:1; display:grid; grid-template-columns:90px 1fr; gap:10px; padding-top:10px; }
    .compact-avatar { border-radius:8px; background:linear-gradient(145deg,#183d32,#102a24); position:relative; }
    .compact-avatar::after { content:""; position:absolute; width:36px; height:36px; border-radius:50%; background:#e8f3e8; left:50%; top:32px; transform:translateX(-50%); }
    .compact-question { border:1px solid var(--line); border-radius:8px; padding:11px; font-size:9px; line-height:1.5; }
    .compact-question b { display:block; color:var(--blue); margin-bottom:5px; }
    .mini-score { height:100%; }
    .mini-score-head { display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid var(--line); padding-bottom:10px; }
    .mini-score-head strong { font-size:10px; }
    .mini-row { display:grid; grid-template-columns:1fr 1fr; gap:7px; margin-top:9px; }
    .mini-box { border:1px solid var(--line); border-radius:7px; padding:8px; font-size:8px; line-height:1.5; }
    .mini-box b { display:block; color:var(--navy); font-size:9px; margin-bottom:4px; }
    .feature-grid { grid-template-columns:repeat(3,1fr); }
    .feature-grid .card { min-height:205px; }
    .score-section { background:linear-gradient(180deg,#e8f3e8,#fff); }
    .score-layout { display:grid; grid-template-columns:.82fr 1.18fr; gap:80px; align-items:center; }
    .score-copy h2 { margin:0 0 18px; font-size:44px; line-height:1.12; letter-spacing:-2.1px; }
    .score-copy > p { color:var(--slate); line-height:1.75; font-size:16px; }
    .check-list { list-style:none; padding:0; margin:24px 0 30px; }
    .check-list li { display:flex; align-items:center; gap:10px; margin:12px 0; font-size:14px; font-weight:700; }
    .check { width:20px; height:20px; border-radius:50%; background:#e8f3e8; color:var(--blue); display:grid; place-items:center; font-size:11px; }
    .dashboard-card { border:1px solid var(--line); border-radius:16px; background:white; padding:18px; box-shadow:0 24px 60px rgba(16,42,36,.10); }
    .demo-label { display:inline-flex; margin-bottom:10px; padding:5px 8px; border-radius:5px; background:#e8f3e8; color:var(--blue); font-size:9px; font-weight:800; }
    .dashboard-head { display:flex; align-items:flex-end; justify-content:space-between; border-bottom:1px solid var(--line); padding:4px 0 14px; }
    .dashboard-head h3 { margin:0; font-size:16px; }
    .overall { display:flex; align-items:center; gap:8px; }
    .metrics { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:8px; margin:12px 0; }
    .metric { border:1px solid var(--line); border-radius:8px; padding:10px; }
    .metric span { display:block; color:var(--slate); font-size:8px; }
    .metric strong { display:block; margin-top:4px; font-size:10px; line-height:1.5; }
    .answer-feedback { border:1px solid var(--line); border-radius:8px; padding:12px; }
    .answer-feedback h4, .recommendation h4 { margin:0 0 7px; font-size:10px; }
    .answer-feedback b { display:block; font-size:9px; margin-bottom:5px; }
    .answer-feedback p { margin:0; color:var(--slate); font-size:9px; line-height:1.55; }
    .lower-grid { display:grid; grid-template-columns:.72fr 1.28fr; gap:10px; margin-top:10px; }
    .skills { border:1px solid var(--line); border-radius:8px; padding:12px; }
    .skills h4 { margin:0 0 8px; font-size:10px; }
    .tags { display:flex; flex-wrap:wrap; gap:5px; }
    .tags span { border-radius:5px; background:#e8f3e8; color:#183d32; padding:5px 7px; font-size:8px; font-weight:800; }
    .recommendation { border:1px solid #dce7dc; border-radius:8px; background:#f7f8f3; padding:12px; }
    .recommendation strong { display:block; font-size:9px; }
    .recommendation p { margin:5px 0 0; color:var(--slate); font-size:8px; line-height:1.5; }
    .comparison-grid { display:grid; grid-template-columns:1fr 1fr; gap:18px; max-width:900px; margin:0 auto; }
    .comparison { border:1px solid var(--line); border-radius:13px; padding:28px; background:#fff; }
    .comparison.traditional { background:#fafafa; }
    .comparison.ai { border-color:#b6cbb7; box-shadow:0 16px 40px rgba(24,61,50,.08); }
    .comparison h3 { margin:0 0 18px; font-size:17px; }
    .comparison ul { list-style:none; margin:0; padding:0; }
    .comparison li { display:flex; align-items:flex-start; gap:10px; padding:10px 0; border-bottom:1px solid #e8eee8; color:var(--slate); font-size:13px; }
    .comparison li:last-child { border-bottom:0; }
    .comparison.ai li { color:#354b3d; }
    .comparison li::before { content:""; width:7px; height:7px; border-radius:50%; background:#a9b8aa; margin-top:6px; flex:none; }
    .comparison.ai li::before { background:var(--lime); box-shadow:0 0 0 3px #e8f3e8; }
    .final-cta { padding:84px 0 100px; background:white; }
    .cta-box { position:relative; overflow:hidden; border-radius:18px; background:radial-gradient(ellipse at 80% 10%,rgba(183,243,107,.18),transparent 35%),linear-gradient(135deg,#102a24 0%,#183d32 70%,#254b3b 100%); min-height:330px; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; color:white; padding:48px 24px; }
    .cta-box::before, .cta-box::after { content:""; position:absolute; border:1px solid rgba(255,255,255,.12); border-radius:50%; }
    .cta-box::before { width:280px; height:280px; right:-120px; top:-150px; }
    .cta-box::after { width:220px; height:220px; left:-120px; bottom:-150px; }
    .cta-box h2 { margin:0 0 14px; max-width:780px; font-size:46px; line-height:1.1; letter-spacing:-2px; position:relative; z-index:2; }
    .cta-box p { margin:0 0 24px; max-width:650px; color:#e0ede0; line-height:1.7; position:relative; z-index:2; }
    .cta-box .btn-primary { background:var(--lime); color:#102a24; box-shadow:0 14px 30px rgba(16,42,36,.24); position:relative; z-index:2; }
    .cta-support { margin:14px 0 0; color:#d5e5d4; font-size:11px; position:relative; z-index:2; }
    footer { border-top:1px solid var(--line); background:#fbfcf9; }
    .footer-main { min-height:150px; display:flex; align-items:center; justify-content:space-between; }
    .footer-brand p { margin:8px 0 0; color:var(--slate); font-size:12px; }
    .footer-links { display:flex; gap:28px; color:#4e6256; font-size:13px; font-weight:700; }
    .footer-bottom { height:62px; border-top:1px solid var(--line); display:flex; align-items:center; color:#78887d; font-size:11px; }
    .reveal { opacity:0; transform:translateY(14px); transition:opacity .55s ease, transform .55s ease; }
    .reveal.visible { opacity:1; transform:none; }
    @media (prefers-reduced-motion:reduce) { html { scroll-behavior:auto; } .reveal { opacity:1; transform:none; transition:none; } .btn,.card { transition:none; } }
    @media (max-width:980px) {
      .container { width:min(100% - 36px, 900px); }
      .nav-inner { grid-template-columns:1fr auto; }
      .nav-links { display:none; position:absolute; left:18px; right:18px; top:68px; background:white; border:1px solid var(--line); border-radius:12px; padding:16px; box-shadow:0 16px 40px rgba(15,23,42,.10); flex-direction:column; gap:0; align-items:stretch; }
      .nav-links.open { display:flex; }
      .nav-links a { padding:13px 8px; }
      .nav-action { display:none; }
      .menu-button { display:flex; }
      .hero-inner { grid-template-columns:1fr; padding-top:48px; }
      h1 { max-width:760px; font-size:58px; }
      .hero-copy { max-width:680px; }
      .mock-shell { max-width:680px; width:100%; margin:10px auto 0; }
      .values { grid-template-columns:repeat(2,1fr); padding:12px 0; }
      .value:nth-child(2) { border-right:0; }
      .problem-grid,.feature-grid { grid-template-columns:repeat(2,1fr); }
      .score-layout { grid-template-columns:1fr; gap:44px; }
      .score-copy { max-width:650px; }
    }
    @media (max-width:700px) {
      .container { width:calc(100% - 32px); }
      body { padding-top:68px; }
      .nav { height:68px; }
      section { scroll-margin-top:84px; }
      .brand { font-size:16px; }
      .brand-mark { width:34px; height:34px; }
      .hero-inner { min-height:auto; gap:38px; padding-top:38px; padding-bottom:52px; }
      h1 { font-size:43px; line-height:1.06; letter-spacing:-2.2px; }
      .hero-copy { font-size:16px; }
      .hero-actions { flex-direction:column; }
      .hero-actions .btn { width:100%; }
      .mock-shell { width:calc(100% - 12px); }
      .score-float { right:-12px; bottom:-40px; }
      .session { grid-template-columns:1fr 1fr; }
      .video-panel { height:180px; }
      .value { justify-content:flex-start; padding-left:20px; border-right:0; border-bottom:1px solid var(--line); }
      .value:nth-last-child(2) { border-bottom:0; }
      .value:last-child { border-bottom:0; }
      .section { padding:78px 0; }
      .section-head { margin-bottom:34px; }
      .section-head h2,.score-copy h2 { font-size:34px; letter-spacing:-1.5px; }
      .section-head p { font-size:15px; }
      .problem-grid,.feature-grid,.process { grid-template-columns:1fr; }
      .process { gap:30px; }
      .process::before { width:1px; height:calc(100% - 150px); top:52px; bottom:98px; left:50%; right:auto; }
      .step-num { width:88px; height:88px; box-shadow:0 0 0 7px var(--soft); }
      .step-num strong { width:50px; height:50px; }
      .step-copy { min-height:auto; margin-bottom:18px; }
      .step-visual { max-width:420px; margin:0 auto; }
      .comparison-grid { grid-template-columns:1fr; }
      .dashboard-card { padding:12px; }
      .metrics { grid-template-columns:1fr; }
      .metric { display:flex; align-items:center; justify-content:space-between; }
      .metric strong { margin:0; }
      .lower-grid { grid-template-columns:1fr; }
      .cta-box { min-height:360px; }
      .cta-box h2 { font-size:36px; }
      .footer-main { min-height:190px; flex-direction:column; align-items:flex-start; justify-content:center; gap:24px; }
      .footer-links { flex-wrap:wrap; gap:18px; }
    }
    body { color:#F5F7F5; background:#090B0A; }
    .nav { background:rgba(9,11,10,.96); border-color:#252C27; }
    .nav-links, .footer-links { color:#929A94; }
    .brand-copy small, .hero-copy, .support, .section-head p, .card p,
    .step-copy p, .score-copy > p, .comparison li, .footer-brand p,
    .footer-bottom, .live { color:#929A94; }
    .brand-mark { background:#00F05A; box-shadow:none; }
    .brand-mark svg path, .brand-mark svg circle { stroke:#090B0A; fill:#090B0A; }
    .hero, .section, .section-alt, .score-section, .final-cta { background:#090B0A; }
    .hero-inner { background:#090B0A; }
    .badge, .timer, .icon-box, .check, .demo-label, .tags span {
      color:#00F05A; background:#151A17; border-color:#252C27;
    }
    .badge-dot, .live i { background:#00F05A; box-shadow:0 0 0 3px rgba(0,240,90,.12); }
    h1 span, .step-copy small, .question-card small, .score-float small,
    .value svg, .pdf-icon, .compact-question b { color:#00F05A; }
    .btn-primary, .step-num strong { color:#090B0A; background:#00F05A; }
    .btn-primary:hover { color:#090B0A; background:#00D94F; box-shadow:none; }
    .btn-secondary, .menu-button { color:#F5F7F5; background:#151A17; border-color:#252C27; }
    .btn-secondary:hover, .menu-button:hover { color:#F5F7F5; background:#202922; border-color:#3A473E; }
    .browser, .browser-bar, .question-card, .score-float, .card, .step-num,
    .step-visual, .dashboard-card, .dashboard-head, .metric, .answer-feedback,
    .skills, .recommendation, .comparison, .upload-ui, .pdf-icon, .mini-box {
      color:#F5F7F5; background:#151A17; border-color:#252C27; box-shadow:none;
    }
    .browser-bar, .question-card, .dashboard-head { border-bottom-color:#252C27; }
    .session { background:#101713; }
    .video-panel.ai, .compact-avatar { background:#101713; }
    .video-panel.ai::after { background:#202922; }
    .avatar-head { background:#151A17; }
    .avatar-head::before { border-color:#00F05A; }
    .avatar-head::after { background:#00F05A; box-shadow:21px 0 #00F05A; }
    .candidate-view { background:#202922; }
    .candidate-view::before { background:#151A17; }
    .candidate-view::after { background:#101713; }
    .value-strip, footer { background:#101713; border-color:#252C27; }
    .value { border-color:#252C27; }
    .value svg { stroke:currentColor; }
    .section-head h2, .card h3, .step-copy h3, .score-copy h2,
    .comparison h3, .dashboard-head h3, .mini-box b, .recommendation strong,
    .answer-feedback h4, .recommendation h4, .metric strong { color:#F5F7F5; }
    .process::before { background:#252C27; }
    .step-num { box-shadow:0 0 0 8px #090B0A; }
    .step-num strong { box-shadow:none; }
    .upload-ui { background:#101713; border-color:#3A473E; }
    .upload-success { color:#00F05A; background:#202922; }
    .metric span { color:#929A94; }
    .tags span { color:#00F05A; }
    .comparison.ai { border-color:#3A473E; }
    .comparison.ai li { color:#F5F7F5; }
    .comparison li::before { background:#555F58; }
    .comparison.ai li::before { background:#00F05A; box-shadow:0 0 0 3px rgba(0,240,90,.12); }
    .cta-box { color:#F5F7F5; background:#101713; border:1px solid #252C27; }
    .cta-box p, .cta-support { color:#929A94; }
    .footer-bottom { border-color:#252C27; }
    .card:hover { transform:translateY(-3px); border-color:#3A473E; box-shadow:none; }
    @media (max-width:980px) {
      .nav-links { background:#151A17; border-color:#252C27; box-shadow:none; }
    }
    @media (prefers-reduced-motion:reduce) {
      .card, .btn { transition:none; }
    }
  </style>
</head>
<body>
  <header class="nav">
    <div class="container nav-inner">
      <a class="brand" href="#home" aria-label="MyInterview AI home">
        <span class="brand-mark">
          <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/><path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/><circle cx="12" cy="12" r="2" fill="white"/></svg>
        </span>
        <span class="brand-copy"><strong>MyInterview AI</strong><small>Your Personal AI Interview Partner</small></span>
      </a>
      <nav class="nav-links" id="navLinks" aria-label="Main navigation">
        <a href="#home">Home</a>
        <a href="#how">How It Works</a>
        <a href="#features">Features</a>
        <a href="#why">Why MyInterview AI</a>
      </nav>
      <div class="nav-action">
        <button class="btn btn-secondary login-link">Log in</button>
        <button class="btn btn-primary demo-link">Try Demo <span>→</span></button>
      </div>
      <button class="menu-button" id="menuButton" aria-label="Open navigation" aria-expanded="false">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 7h16M4 12h16M4 17h16" stroke="#183d32" stroke-width="2" stroke-linecap="round"/></svg>
      </button>
    </div>
  </header>

  <main>
    <section class="hero" id="home">
      <div class="container hero-inner">
        <div class="hero-content reveal">
          <div class="badge"><span class="badge-dot"></span> AI-POWERED MOCK INTERVIEWS</div>
          <h1>Practice with <span>AI Mock Interviews.</span></h1>
          <p class="hero-copy">Your Personal AI Interview Partner. Upload your resume, get role-specific questions, practice in video or text, and receive clear feedback to help you prepare with confidence.</p>
          <div class="hero-actions">
            <button class="btn btn-primary interview-link">Start Free Interview <span>→</span></button>
            <a class="btn btn-secondary" href="#how">How It Works</a>
          </div>
          <p class="support">5-minute AI-powered interviews. Personalized feedback. A clearer path to your dream job.</p>
        </div>
        <div class="mock-shell reveal" aria-label="MyInterview AI product preview">
          <div class="browser">
            <div class="browser-bar">
              <div class="browser-title"><span class="window-dots"><i></i><i></i><i></i></span> AI Interview Session</div>
              <div class="timer">04:32</div>
            </div>
            <div class="session">
              <div class="video-panel ai"><div class="avatar-head"></div><span class="video-label">MyInterview AI</span></div>
              <div class="video-panel candidate-view"><span class="video-label">Candidate</span></div>
            </div>
            <div class="question-card"><small>QUESTION 2 OF 3</small><p>Tell me about a challenging project you've worked on.</p></div>
            <div class="mode-row">
              <div class="live"><i></i> Interview in progress</div>
              <div class="mode-toggle"><span class="active">Video</span><span>Text</span></div>
            </div>
          </div>
          <div class="score-float"><small>Personalized assessment</small><strong>Feedback from your interview</strong></div>
        </div>
      </div>
    </section>

    <div class="value-strip">
      <div class="container values">
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><path d="M6 3h9l3 3v15H6V3Z" stroke="currentColor" stroke-width="1.7"/><path d="M15 3v4h4M9 12h6M9 16h5" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>Resume-Based Questions</div>
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><rect x="3" y="6" width="13" height="12" rx="2" stroke="currentColor" stroke-width="1.7"/><path d="m16 10 5-3v10l-5-3" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>Video &amp; Text Interviews</div>
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><path d="M4 13h4l2-6 4 10 2-4h4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>Instant AI Feedback</div>
        <div class="value"><svg viewBox="0 0 24 24" fill="none"><path d="M5 20V8l7-4 7 4v12M9 20v-7h6v7" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M12 13v7" stroke="currentColor" stroke-width="1.7"/></svg>Personalized Learning Roadmap</div>
      </div>
    </div>

    <section class="section" id="why">
      <div class="container">
        <div class="section-head reveal">
          <h2>Preparing for Interviews Shouldn't Feel Like Guesswork.</h2>
          <p>Knowing your skills isn't the same as knowing how to communicate them. Most students struggle to identify their weaknesses, practice relevant questions, and understand what to improve.</p>
        </div>
        <div class="problem-grid">
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="9" y="3" width="6" height="11" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M9 21h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Lack of Real Practice</h3><p>Reading interview questions isn't enough. You need an opportunity to practice answering questions in a realistic interview environment.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="6" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 5 5M11 8v6M8 11h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Unclear Skill Gaps</h3><p>Without personalized analysis, it's difficult to understand which important skills your resume is missing for your target role.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><path d="m16 8-2.5 5.5L8 16l2.5-5.5L16 8Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></div><h3>No Clear Next Step</h3><p>Generic advice doesn't tell you what to do next. You need specific feedback and practical projects that help you improve.</p></article>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="how">
      <div class="container">
        <div class="section-head reveal"><h2>From Resume to Interview-Ready in 5 Minutes.</h2><p>Three simple steps to understand your strengths, improve your answers, and prepare for your next opportunity.</p></div>
        <div class="process">
          <article class="step reveal">
            <div class="step-num"><strong>01</strong></div>
            <div class="step-copy"><small>UPLOAD YOUR RESUME</small><h3>Start With Your Resume</h3><p>Enter your name and target job role, then upload your resume. MyInterview AI uses your background and target role to personalize your interview experience.</p></div>
            <div class="step-visual"><div class="upload-ui"><div class="pdf-icon"><svg width="22" height="22" viewBox="0 0 24 24" fill="none"><path d="M6 3h8l4 4v14H6V3Z" stroke="currentColor" stroke-width="1.7"/><path d="M14 3v5h4M9 14h6M9 17h4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg></div><strong>Resume.pdf</strong><span>PDF • 842 KB</span><div class="upload-success">✓ Upload successful</div></div></div>
          </article>
          <article class="step reveal">
            <div class="step-num"><strong>02</strong></div>
            <div class="step-copy"><small>TAKE YOUR AI INTERVIEW</small><h3>Meet Your AI Interview Partner</h3><p>Take a focused 5-minute mock interview through video or text. Answer role-relevant questions designed around your experience and career goals.</p></div>
            <div class="step-visual"><div class="compact-interview"><div class="compact-head"><span>AI Interview Session</span><span>03:18</span></div><div class="compact-body"><div class="compact-avatar"></div><div class="compact-question"><b>Question 2 of 3</b>Describe a challenging project and explain your individual contribution.</div></div></div></div>
          </article>
          <article class="step reveal">
            <div class="step-num"><strong>03</strong></div>
            <div class="step-copy"><small>GET YOUR PERSONALIZED SCORECARD</small><h3>Discover How to Improve</h3><p>Receive an AI-generated scorecard with feedback on every answer, missing skills identified from your resume, and one recommended project to help you grow.</p></div>
            <div class="step-visual"><div class="mini-score"><div class="mini-score-head"><strong>Personalized interview insights</strong></div><div class="mini-row"><div class="mini-box"><b>Answer Feedback</b>Evidence-based observations from each response.</div><div class="mini-box"><b>Resume Skill Gaps</b>Role-relevant skills to strengthen.</div></div></div></div>
          </article>
        </div>
      </div>
    </section>

    <section class="section" id="features">
      <div class="container">
        <div class="section-head reveal"><h2>Everything You Need to Prepare With Confidence.</h2><p>More than a list of interview questions. A personalized preparation experience designed to help you understand where you stand.</p></div>
        <div class="feature-grid">
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M6 3h9l3 3v15H6V3Z" stroke="currentColor" stroke-width="1.8"/><path d="M15 3v4h4M9 12h6M9 16h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Resume Analysis</h3><p>Share your resume and target role to prepare a personalized interview around your experience.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="4" y="5" width="16" height="14" rx="3" stroke="currentColor" stroke-width="1.8"/><path d="M9 10h6M9 14h4M8 19v2M16 19v2" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>AI-Generated Questions</h3><p>Get three role-relevant questions generated from your resume and the job role you choose.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><rect x="3" y="6" width="13" height="12" rx="2" stroke="currentColor" stroke-width="1.8"/><path d="m16 10 5-3v10l-5-3" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg></div><h3>Video &amp; Text Interview Modes</h3><p>Choose between video-based and text-based interviews depending on how you prefer to practice.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M5 4h14v12H9l-4 4V4Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M9 8h6M9 12h4" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Answer-by-Answer Feedback</h3><p>Understand what worked, what could be improved, and how to communicate your answers more effectively.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="6" stroke="currentColor" stroke-width="1.8"/><path d="m16 16 5 5M11 8v6M8 11h6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Missing Skills Detection</h3><p>Identify important skills that are missing from your resume compared with your target job role.</p></article>
          <article class="card reveal"><div class="icon-box"><svg viewBox="0 0 24 24" fill="none"><path d="M9 18h6M10 21h4M8 14c-1.2-1-2-2.5-2-4a6 6 0 1 1 12 0c0 1.5-.8 3-2 4-.7.6-1 1.3-1 2H9c0-.7-.3-1.4-1-2Z" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></div><h3>Personalized Project Recommendation</h3><p>Get one practical project recommendation to help develop relevant skills and strengthen your portfolio.</p></article>
        </div>
      </div>
    </section>

    <section class="section score-section">
      <div class="container score-layout">
        <div class="score-copy reveal">
          <h2>Don't Just Finish an Interview. Understand Your Performance.</h2>
          <p>Every interview ends with a personalized AI-generated scorecard that turns your answers into actionable insights.</p>
          <ul class="check-list">
            <li><span class="check">✓</span> Understand your overall interview performance</li>
            <li><span class="check">✓</span> Receive feedback on every answer</li>
            <li><span class="check">✓</span> Identify skills missing from your resume</li>
            <li><span class="check">✓</span> Discover what to improve next</li>
          </ul>
          <button class="btn btn-primary interview-link">Start Free Interview <span>→</span></button>
        </div>
        <div class="dashboard-card reveal">
          <span class="demo-label">ASSESSMENT PREVIEW</span>
          <div class="dashboard-head"><h3>Your interview report</h3></div>
          <div class="metrics"><div class="metric"><span>Interview score</span><strong>Calculated from your answers</strong></div><div class="metric"><span>Resume fit</span><strong>Compared with your target role</strong></div></div>
          <div class="answer-feedback"><h4>Question-by-question feedback</h4><b>Personalized to each response</b><p>Review your answer summaries and the points the evaluation identified for improvement.</p></div>
          <div class="lower-grid"><div class="skills"><h4>Resume skill gaps</h4><p>Role-relevant skills identified from your resume.</p></div><div class="recommendation"><h4>Project suggestion</h4><strong>Tailored to your interview results</strong><p>Explore a practical next step selected to support your development.</p></div></div>
        </div>
      </div>
    </section>

    <section class="section section-alt" id="comparison">
      <div class="container">
        <div class="section-head reveal"><h2>A Smarter Way to Prepare for Your Next Interview.</h2></div>
        <div class="comparison-grid">
          <article class="comparison traditional reveal"><h3>Traditional Preparation</h3><ul><li>Generic interview questions.</li><li>Limited personalized practice.</li><li>Difficult to identify skill gaps.</li><li>Feedback is often unavailable.</li><li>No clear recommended next project.</li></ul></article>
          <article class="comparison ai reveal"><h3>MyInterview AI</h3><ul><li>Resume-based personalized questions.</li><li>Focused 5-minute interview sessions.</li><li>AI-powered answer-by-answer feedback.</li><li>Resume skill-gap identification.</li><li>One practical project recommendation.</li></ul></article>
        </div>
      </div>
    </section>

    <section class="final-cta">
      <div class="container">
        <div class="cta-box reveal">
          <h2>Your Next Interview Could Be Your Best One Yet.</h2>
          <p>Stop guessing what interviewers expect. Start practicing, discover your gaps, and take the next step toward becoming job-ready.</p>
          <button class="btn btn-primary interview-link">Start Free Interview <span>→</span></button>
          <div class="cta-support">Upload your resume. Choose your role. Take your first 5-minute AI interview.</div>
        </div>
      </div>
    </section>
  </main>

  <footer>
    <div class="container footer-main">
      <div class="footer-brand"><a class="brand" href="#home"><span class="brand-mark"><svg viewBox="0 0 24 24" fill="none"><path d="M7.5 7.5h9v9h-9z" stroke="white" stroke-width="1.7"/><path d="M12 3v4.5M12 16.5V21M3 12h4.5M16.5 12H21" stroke="white" stroke-width="1.7" stroke-linecap="round"/><circle cx="12" cy="12" r="2" fill="white"/></svg></span><span class="brand-copy"><strong>MyInterview AI</strong><small>Your Personal AI Interview Partner</small></span></a><p>Practice smarter. Interview better. Grow faster.</p></div>
      <nav class="footer-links" aria-label="Footer navigation"><a href="#home">Home</a><a href="#how">How It Works</a><a href="#features">Features</a><button class="login-link" style="border:0;background:none;padding:0;color:inherit;font:inherit;font-weight:700;cursor:pointer">Log in</button></nav>
    </div>
    <div class="container footer-bottom">© 2026 MyInterview AI. All rights reserved.</div>
  </footer>

  <script>
    const menuButton = document.getElementById('menuButton');
    const navLinks = document.getElementById('navLinks');
    menuButton.addEventListener('click', () => {
      const open = navLinks.classList.toggle('open');
      menuButton.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.querySelectorAll('a[href^="#"]').forEach(link => {
      link.addEventListener('click', event => {
        const target = document.querySelector(link.getAttribute('href'));
        if (!target) return;
        event.preventDefault();
        navLinks.classList.remove('open');
        menuButton.setAttribute('aria-expanded', 'false');
        const scrollMargin = parseFloat(window.getComputedStyle(target).scrollMarginTop) || 0;
        const targetPosition = target.getBoundingClientRect().top + window.scrollY - scrollMargin;
        window.scrollTo({
          top: Math.max(targetPosition, 0),
          behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth',
        });
      });
    });
    function fitFrameToViewport() {
      if (window.frameElement) {
        window.frameElement.style.height = `${window.parent.innerHeight}px`;
      }
    }
    fitFrameToViewport();
    window.addEventListener('resize', fitFrameToViewport);
    function navigateTo(view, demo) {
        const url = new URL(window.top.location.href);
        url.searchParams.set('view', view);
        if (demo) {
          url.searchParams.set('demo', '1');
        } else {
          url.searchParams.delete('demo');
        }
        // Streamlit's sandbox blocks top-level navigation but permits user-opened tabs.
        window.open(url.toString(), '_blank', 'noopener,noreferrer');
    }
    document.querySelectorAll('.interview-link').forEach(button => {
      button.addEventListener('click', () => navigateTo('signup', false));
    });
    document.querySelectorAll('.login-link').forEach(button => {
      button.addEventListener('click', () => navigateTo('login', false));
    });
    document.querySelectorAll('.demo-link').forEach(button => {
      button.addEventListener('click', () => navigateTo('interview', true));
    });
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold:0.12 });
    document.querySelectorAll('.reveal').forEach(element => observer.observe(element));
  </script>
</body>
</html>
"""


def render_landing():
    """Render the marketing landing page in an isolated HTML component."""
    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] > .main { padding: 0; }
        [data-testid="stMainBlockContainer"] { max-width: none; padding: 0; }
        [data-testid="stHeader"], [data-testid="stToolbar"], footer { display: none; }
        .block-container { padding: 0 !important; max-width: none !important; }
        iframe { width: 100% !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    components.html(LANDING_HTML, height=900, scrolling=True)
