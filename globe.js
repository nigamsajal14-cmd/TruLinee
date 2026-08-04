/* ============================================================
   Animated call-routing globe
   globe.gl (three.js) with continuously spawning arcs + live ticker
   ============================================================ */
(function () {
  const el = document.getElementById('globe');
  if (!el) return;

  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Global "call center" hubs — [name, lat, lng, region]
  const CITIES = [
    ['New York',     40.71,  -74.01],
    ['São Paulo',   -23.55,  -46.63],
    ['London',       51.51,   -0.13],
    ['Berlin',       52.52,   13.40],
    ['Lagos',         6.52,    3.38],
    ['Dubai',        25.20,   55.27],
    ['Mumbai',       19.08,   72.88],
    ['Bengaluru',    12.97,   77.59],
    ['Manila',       14.60,  120.98],
    ['Singapore',     1.35,  103.82],
    ['Sydney',      -33.87,  151.21],
    ['Tokyo',        35.68,  139.69],
    ['Toronto',      43.65,  -79.38],
    ['Los Angeles',  34.05, -118.24],
    ['Mexico City',  19.43,  -99.13],
    ['Johannesburg',-26.20,   28.05],
    ['Cairo',        30.04,   31.24],
    ['Madrid',       40.42,   -3.70],
    ['Amsterdam',    52.37,    4.90],
    ['Chicago',      41.88,  -87.63],
    ['Dublin',       53.35,   -6.26],
    ['Nairobi',      -1.29,   36.82]
  ];

  const GOLD = '#F5B23D';
  const CYAN = '#35D6E7';

  function rnd(a) { return a[Math.floor(Math.random() * a.length)]; }

  // ---------- live ticker ----------
  const list = document.getElementById('ticker-list');
  const seen = [];
  function pushTicker(from, to) {
    if (!list) return;
    const row = document.createElement('div');
    row.className = 'ticker-row';
    row.innerHTML = `<span class="route">${from} <span class="to">→ ${to}</span></span><span class="st">connected</span>`;
    list.prepend(row);
    while (list.children.length > 4) list.removeChild(list.lastChild);
  }

  // ---------- fallback ----------
  function fallback() {
    el.style.background =
      'radial-gradient(760px 620px at 70% 45%, rgba(53,214,231,.16), transparent 60%),' +
      'radial-gradient(620px 520px at 32% 62%, rgba(245,178,61,.14), transparent 60%)';
    // still animate the ticker so the hero feels alive
    if (reduceMotion) { pushTicker('Mumbai', 'London'); return; }
    setInterval(() => {
      const a = rnd(CITIES), b = rnd(CITIES);
      if (a[0] !== b[0]) pushTicker(a[0], b[0]);
    }, 2200);
  }

  if (typeof Globe === 'undefined') { fallback(); return; }

  // ---------- build globe ----------
  let world;
  try {
    world = Globe()(el)
      .backgroundColor('rgba(0,0,0,0)')
      .globeImageUrl('https://cdn.jsdelivr.net/npm/three-globe/example/img/earth-night.jpg')
      .bumpImageUrl('https://cdn.jsdelivr.net/npm/three-globe/example/img/earth-topology.png')
      .atmosphereColor('#4aa6ff')
      .atmosphereAltitude(0.22)
      .arcColor('color')
      .arcAltitudeAutoScale(0.45)
      .arcStroke(0.5)
      .arcDashLength(0.45)
      .arcDashGap(0.12)
      .arcDashInitialGap(() => Math.random())
      .arcsTransitionDuration(0)
      .pointsData(CITIES.map(c => ({ lat: c[1], lng: c[2] })))
      .pointColor(() => GOLD)
      .pointAltitude(0.01)
      .pointRadius(0.22)
      .pointsMerge(true)
      .ringsData([])
      .ringColor(() => t => `rgba(53,214,231,${1 - t})`)
      .ringMaxRadius(3)
      .ringPropagationSpeed(2.2)
      .ringRepeatPeriod(700);
  } catch (e) {
    fallback();
    return;
  }

  // material / lighting tweaks once ready
  requestAnimationFrame(() => {
    try {
      const controls = world.controls();
      controls.enableZoom = false;
      controls.autoRotate = !reduceMotion;
      controls.autoRotateSpeed = 0.42;
      controls.enablePan = false;
      const mat = world.globeMaterial();
      if (mat) { mat.bumpScale = 8; }
      world.pointOfView({ lat: 18, lng: 12, altitude: 2.5 }, 0);
    } catch (e) {}
  });

  // ---------- responsive sizing ----------
  function size() {
    const r = el.getBoundingClientRect();
    world.width(r.width).height(r.height);
  }
  size();
  window.addEventListener('resize', size);

  // ---------- spawn arcs ----------
  const arcs = [];
  const MAX = 9;
  function spawn() {
    const a = rnd(CITIES);
    let b = rnd(CITIES);
    let guard = 0;
    while (b[0] === a[0] && guard++ < 6) b = rnd(CITIES);

    const arc = {
      startLat: a[1], startLng: a[2],
      endLat: b[1], endLng: b[2],
      color: [GOLD, CYAN]
    };
    arcs.push(arc);
    if (arcs.length > MAX) arcs.shift();
    world.arcsData([...arcs]);

    // ping ring at destination
    try {
      world.ringsData([{ lat: b[1], lng: b[2] }]);
      setTimeout(() => { try { world.ringsData([]); } catch (e) {} }, 900);
    } catch (e) {}

    pushTicker(a[0], b[0]);
  }

  if (reduceMotion) {
    // a few static arcs, no continuous motion
    for (let i = 0; i < 5; i++) spawn();
  } else {
    spawn();
    setInterval(spawn, 1700);
  }
})();
