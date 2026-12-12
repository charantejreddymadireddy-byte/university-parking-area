<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>University Parking Area</title>
<style>
:root{--navy:#10233f;--blue:#2563eb;--cyan:#20c5c7;--ink:#17243a;--muted:#64748b;--bg:#f4f7fb;--white:#fff}
*{box-sizing:border-box;scroll-behavior:smooth}
body{margin:0;font-family:Arial,Helvetica,sans-serif;background:var(--bg);color:var(--ink);line-height:1.6}
header{position:sticky;top:0;z-index:10;background:#fff;box-shadow:0 3px 18px #14233a12}
nav{max-width:1150px;margin:auto;padding:14px 22px;display:flex;align-items:center;justify-content:space-between;gap:18px}
.logo{font-weight:800;color:var(--navy);font-size:19px;text-decoration:none}
nav .links{display:flex;gap:18px;flex-wrap:wrap}
nav a{color:#40516b;text-decoration:none;font-size:14px;font-weight:600}
nav a:hover{color:var(--blue)}
.btn{display:inline-block;border:0;border-radius:9px;padding:12px 18px;background:var(--blue);color:#fff;text-decoration:none;font-weight:700;cursor:pointer}
.btn.secondary{background:#e8f0ff;color:var(--blue)}
.hero{background:linear-gradient(120deg,#10233f,#173f70 65%,#087e91);color:white;padding:92px 22px}
.hero-inner{max-width:1100px;margin:auto}
.eyebrow{color:#83e7e1;text-transform:uppercase;letter-spacing:2px;font-size:12px;font-weight:800}
h1{font-size:clamp(38px,6vw,65px);line-height:1.08;max-width:720px;margin:14px 0}
.hero p{font-size:18px;color:#dbeafe;max-width:660px}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:25px}
.hero .secondary{background:#ffffff1c;color:white;border:1px solid #ffffff55}
section{padding:70px 22px}
.container{max-width:1100px;margin:auto}
.section-tag{color:var(--blue);font-weight:800;text-transform:uppercase;letter-spacing:1.7px;font-size:12px}
h2{font-size:clamp(27px,4vw,39px);line-height:1.2;margin:8px 0 14px;color:var(--navy)}
.lead{color:var(--muted);max-width:760px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px;margin-top:28px}
.card{background:white;border:1px solid #e6ebf2;border-radius:16px;padding:23px;box-shadow:0 8px 28px #152b4810}
.card h3{margin:7px 0;color:var(--navy)}
.card p{margin:0;color:var(--muted)}
.symbol{font-size:27px}
.soft{background:#edf3fb}
.steps{counter-reset:step}
.step{position:relative;padding-left:62px}
.step:before{counter-increment:step;content:counter(step);position:absolute;left:0;top:0;width:42px;height:42px;border-radius:13px;background:#e8f0ff;color:var(--blue);display:grid;place-items:center;font-weight:800}
.dashboard{background:var(--navy);color:white}
.dashboard h2{color:white}
.dashboard .lead{color:#c5d2e5}
.dash-panel{background:white;color:var(--ink);border-radius:18px;padding:22px;margin-top:26px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px}
.stat{background:#f1f6ff;border-radius:12px;padding:15px}
.stat strong{display:block;font-size:28px;color:var(--blue)}
.parking-grid{display:grid;grid-template-columns:repeat(5,minmax(48px,1fr));gap:10px;margin:20px 0}
.slot{min-height:66px;border:2px solid #16a36a;background:#e8fff3;color:#087344;border-radius:10px;font-weight:800;cursor:pointer}
.slot.occupied{background:#fff0f0;border-color:#dc5555;color:#b42323}
.slot.ev{border-style:dashed}
.slot:focus{outline:3px solid #93c5fd}
.controls{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0}
.controls button{border:0;border-radius:8px;padding:10px 14px;font-weight:700;cursor:pointer;background:var(--blue);color:white}
.controls .gray{background:#e8edf5;color:#26364e}
.note{font-size:13px;color:#718096}
.calc{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px;margin-top:15px}
label{display:block;font-weight:700;font-size:13px;margin-bottom:5px}
input{width:100%;padding:11px;border:1px solid #ccd6e3;border-radius:8px;font-size:16px}
.result{margin-top:14px;padding:14px;border-radius:10px;background:#e8f5ff;font-weight:800;color:#1454a0}
.faq details{background:white;border:1px solid #e4eaf2;border-radius:10px;padding:15px 18px;margin:10px 0}
.faq summary{font-weight:700;cursor:pointer;color:var(--navy)}
footer{background:#0b1930;color:#d2dced;padding:42px 22px}
footer .container{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:25px}
footer a{color:#c8dcff;text-decoration:none}
footer p{color:#aebed2}
footer h3{color:white}
@media(max-width:700px){nav{align-items:flex-start;flex-direction:column}.links{gap:12px!important}.hero{padding:65px 20px}.parking-grid{gap:6px}.slot{min-height:55px;font-size:12px}}
</style>
</head>
<body>
<header>
<nav>
<a class="logo" href="#home">🅿️ PARKING AREA</a>
<div class="links">
<a href="#about">About</a><a href="#features">Features</a><a href="#working">Working</a>
<a href="#dashboard">Dashboard</a><a href="#applications">Applications</a><a href="#faq">FAQ</a><a href="#contact">Contact</a>
</div>
</nav>
</header>

<main>
<section class="hero" id="home">
<div class="hero-inner">
<div class="eyebrow">Smart campus mobility</div>
<h1>University Parking Area</h1>
<p>Transforming crowded campus parking into an intelligent, guided experience. Find available spaces faster and make campus travel easier.</p>
<div class="actions"><a class="btn" href="#dashboard">Try the Demo</a><a class="btn secondary" href="#features">Explore Technology</a></div>
</div>
</section>

<section id="about">
<div class="container">
<div class="section-tag">About the parking area</div>
<h2>A new generation of intelligent campus parking</h2>
<p class="lead">Students, staff and visitors often spend time searching for a free space. A smart parking system can show availability and guide drivers towards suitable spaces.</p>
<div class="grid">
<div class="card"><div class="symbol">🎯</div><h3>Objective</h3><p>Improve parking management and make slot availability easier to understand.</p></div>
<div class="card"><div class="symbol">🚀</div><h3>Mission</h3><p>Make campus parking faster, more organised and easier to manage.</p></div>
<div class="card"><div class="symbol">🌱</div><h3>Vision</h3><p>Support a less congested and more sustainable campus.</p></div>
</div>
</div>
</section>

<section class="soft" id="features">
<div class="container">
<div class="section-tag">Technology & features</div><h2>Monitor. Guide. Optimise.</h2>
<p class="lead">A connected parking concept combines sensors, a controller and a dashboard to help manage vehicle spaces.</p>
<div class="grid">
<div class="card"><div class="symbol">📡</div><h3>Slot sensors</h3><p>Detect whether individual parking spaces are occupied.</p></div>
<div class="card"><div class="symbol">🚦</div><h3>Entry monitoring</h3><p>Track vehicle movement near the parking entrance.</p></div>
<div class="card"><div class="symbol">🖥️</div><h3>Live dashboard</h3><p>Display available spaces and occupancy information.</p></div>
<div class="card"><div class="symbol">🔋</div><h3>EV parking</h3><p>Identify designated electric-vehicle charging spaces.</p></div>
</div>
</div>
</section>

<section id="working">
<div class="container">
<div class="section-tag">How it works</div><h2>From arrival to parked</h2>
<div class="grid">
<div class="card step"><h3>Vehicle arrives</h3><p>A gate sensor detects a vehicle entering the parking area.</p></div>
<div class="card step"><h3>Identity check</h3><p>The system can check a registered permit or visitor pass.</p></div>
<div class="card step"><h3>Slot assigned</h3><p>A suitable available space is identified.</p></div>
<div class="card step"><h3>Guidance</h3><p>Display boards or indicators can guide the driver.</p></div>
<div class="card step"><h3>Monitoring</h3><p>Parking status is shown on the dashboard.</p></div>
</div>
</div>
</section>

<section class="dashboard" id="dashboard">
<div class="container">
<div class="section-tag">Interactive demonstration</div><h2>Parking dashboard</h2>
<p class="lead">Tap a slot to change its status. This demonstration uses sample data and is not connected to real parking sensors.</p>
<div class="dash-panel">
<h3>Parking Block A <span class="note">· EV spaces are marked EV</span></h3>
<div class="stats">
<div class="stat">Total slots<strong id="total">20</strong></div>
<div class="stat">Free slots<strong id="free">14</strong></div>
<div class="stat">Occupied<strong id="occupied">6</strong></div>
<div class="stat">Occupancy<strong id="percent">30%</strong></div>
</div>
<div class="parking-grid" id="parkingGrid" aria-label="Parking spaces"></div>
<div class="note">🟩 Available &nbsp; 🟥 Occupied &nbsp; ⚡ EV charging space</div>
<div class="controls">
<button id="arrive">Car arrives</button><button id="leave">Car leaves</button><button class="gray" id="reset">Reset demo</button>
</div>
<p id="message" class="note" aria-live="polite">Select any space to park or free it.</p>
<hr style="border:0;border-top:1px solid #e4eaf2;margin:24px 0">
<h3>Parking fee calculator</h3><p class="note">Estimate the parking fee using your own values.</p>
<div class="calc">
<div><label for="hours">Hours parked</label><input id="hours" type="number" min="0" value="2"></div>
<div><label for="rate">Rate per hour (₹)</label><input id="rate" type="number" min="0" value="20"></div>
<div><label for="days">Days per month</label><input id="days" type="number" min="0" value="1"></div>
</div>
<div class="result" id="fee">Estimated total: ₹40</div>
</div>
</div>
</section>

<section id="applications">
<div class="container">
<div class="section-tag">Applications</div><h2>Small changes. Better campus.</h2>
<div class="grid">
<div class="card"><h3>Reduce search time</h3><p>Help drivers identify available parking spaces more quickly.</p></div>
<div class="card"><h3>Reduce congestion</h3><p>Improve vehicle movement around busy campus gates.</p></div>
<div class="card"><h3>Protect reserved spaces</h3><p>Make staff, visitor and accessible zones easier to manage.</p></div>
<div class="card"><h3>Support planning</h3><p>Use parking trends to plan future campus facilities.</p></div>
</div>
<h3 style="margin-top:32px">Future scope</h3>
<p class="lead">Mobile slot reservation, number-plate recognition, online payments, solar-powered EV charging and AI-based peak-hour predictions.</p>
</div>
</section>

<section class="soft faq" id="faq">
<div class="container">
<div class="section-tag">Frequently asked questions</div><h2>Common questions</h2>
<details><summary>What is a smart parking system?</summary><p>It is a system that uses sensors and software to monitor parking-space availability.</p></details>
<details><summary>Is this dashboard connected to real sensors?</summary><p>No. This is a front-end demonstration with simulated sample data.</p></details>
<details><summary>Can the system support electric vehicles?</summary><p>Yes. A real implementation can reserve spaces for EV charging.</p></details>
<details><summary>Can this be used in a university?</summary><p>Yes. It can be adapted to manage student, staff and visitor parking.</p></details>
</div>
</section>

<section id="contact">
<div class="container">
<div class="section-tag">Get in touch</div><h2>The future of campus parking is intelligent.</h2>
<p class="lead">Find a space faster. Park with less stress. Build a better campus.</p>
<a class="btn" href="mailto:yourteam@example.com">Contact the project team</a>
<p class="note">Replace the example email address with your team's email address.</p>
</div>
</section>
</main>

<footer>
<div class="container">
<div><h3>UNIVERSITY PARKING AREA</h3><p>Intelligent parking for a better campus.</p></div>
<div><h3>Quick links</h3><p><a href="#home">Home</a> · <a href="#about">About</a> · <a href="#features">Features</a> · <a href="#dashboard">Dashboard</a></p></div>
<div><h3>Technologies</h3><p>HTML, CSS, JavaScript, ESP32, ultrasonic sensors, IR sensors and Wi-Fi (for a future hardware version).</p></div>
</div>
<p style="text-align:center;margin:28px 0 0">© 2026 University Parking Area. Educational project demonstration.</p>
</footer>

<script>
const totalSlots = 20;
const initialOccupied = new Set([2,5,8,11,14,17]);
const evSlots = new Set([4,9,14,19]);
let occupiedSlots = new Set(initialOccupied);
const grid = document.getElementById('parkingGrid');

function renderSlots(){
  grid.innerHTML = '';
  for(let i=1;i<=totalSlots;i++){
    const isOccupied = occupiedSlots.has(i);
    const button = document.createElement('button');
    button.className = 'slot' + (isOccupied ? ' occupied' : '') + (evSlots.has(i) ? ' ev' : '');
    button.textContent = (evSlots.has(i) ? ' EV ' : 'P-') + i;
    button.setAttribute('aria-label', Slot ${i}, ${isOccupied ? 'occupied' : 'available'});
    button.title = 'Click to ' + (isOccupied ? 'free' : 'occupy') + ' this slot';
    button.addEventListener('click',()=>{
      if(isOccupied) occupiedSlots.delete(i); else occupiedSlots.add(i);
      document.getElementById('message').textContent = Slot ${i} is now ${occupiedSlots.has(i) ? 'occupied' : 'available'}.;
      renderSlots();
    });
    grid.appendChild(button);
  }
  const occupied = occupiedSlots.size;
  const free = totalSlots - occupied;
  document.getElementById('total').textContent = totalSlots;
  document.getElementById('free').textContent = free;
  document.getElementById('occupied').textContent = occupied;
  document.getElementById('percent').textContent = Math.round(occupied/totalSlots*100) + '%';
}
document.getElementById('arrive').addEventListener('click',()=>{
  const next = Array.from({length:totalSlots},(_,i)=>i+1).find(i=>!occupiedSlots.has(i));
  if(next===undefined){document.getElementById('message').textContent='Parking is full.';return;}
  occupiedSlots.add(next);
  document.getElementById('message').textContent=Vehicle arrived. Assigned slot ${next}.;
  renderSlots();
});
document.getElementById('leave').addEventListener('click',()=>{
  const first = [...occupiedSlots].sort((a,b)=>a-b)[0];
  if(first===undefined){document.getElementById('message').textContent='No vehicles are parked.';return;}
  occupiedSlots.delete(first);
  document.getElementById('message').textContent=Vehicle left. Slot ${first} is now available.;
  renderSlots();
});
document.getElementById('reset').addEventListener('click',()=>{
  occupiedSlots = new Set(initialOccupied);
  document.getElementById('message').textContent='Demo has been reset.';
  renderSlots();
});
function calculateFee(){
  const hours = Math.max(0,Number(document.getElementById('hours').value)||0);
  const rate = Math.max(0,Number(document.getElementById('rate').value)||0);
  const days = Math.max(0,Number(document.getElementById('days').value)||0);
  document.getElementById('fee').textContent='Estimated total: ₹'+(hours*rate*days).toLocaleString('en-IN',{maximumFractionDigits:2});
}
['hours','rate','days'].forEach(id=>document.getElementById(id).addEventListener('input',calculateFee));
renderSlots();
</script>
</body>
</html>