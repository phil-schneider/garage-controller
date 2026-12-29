/* =====================================================================
 *  Garage-Controller – eigene Weboberfläche (ESPHome web_server v3)
 *
 *  Wird über `js_include: garage-web.js` in die Firmware eingebettet und
 *  vom ESP unter /0.js ausgeliefert. Kein Internet, keine Bibliotheken.
 *
 *  Daten:   Server-Sent Events  GET  /events          (state / log / ping)
 *  Befehle:                     POST /<domain>/<Name>/<aktion>?param=…
 *
 *  Menü:    Steuerung | Einstellungen | Info  (auf dem Handy unten als Leiste)
 *  Steuerung: dasselbe wie das Touch-Display (Torstatus, Klima, Auto,
 *           Lichtschranke, Tasten "Tor" und "Licht"), Einpark- und
 *           Hindernis-Ansicht schalten automatisch um.
 *  Einstellungen: alle Einstellungen, Simulation, Sicherung, Firmware-Update.
 *  Info: Übersicht (Version, neueste Version, Zustand der Bauteile), Netz, System, Log.
 *
 *  Demo:    Adresse mit ?demo öffnen (oder Datei lokal) -> Beispielwerte.
 *  Die Entitäts-NAMEN unten müssen zur YAML passen.
 * ===================================================================== */
(() => {
  'use strict';

  const UI_VERSION = '1.4.3';
  const REPO_YAML = 'https://raw.githubusercontent.com/phil-schneider/garage-controller/main/firmware/garage-controller.yaml';
  const DEMO = !!window.GARAGE_DEMO || /[?&]demo\b/.test(location.search) || location.protocol === 'file:';

  // ---------------------------------------------------------------------
  //  Entitäten (Domain/Name wie in der YAML)
  // ---------------------------------------------------------------------
  const E = {
    door: 'cover/Garagentor',
    doorBtn: 'button/Tor Taste',
    status: 'text_sensor/Torstatus',
    temp: 'sensor/Temperatur',
    hum: 'sensor/Luftfeuchtigkeit',
    car: 'binary_sensor/Auto in Garage',
    beam: 'binary_sensor/Lichtschranke unterbrochen',
    fault: 'binary_sensor/Laser Fehler',
    light: 'switch/AUX Relais',
    park: 'sensor/Einparken Restabstand',
    obstacle: 'binary_sensor/Hindernis-Anzeige',
    parkFar: 'number/Parkanzeige Start',
    parkStop: 'number/Parkanzeige Stopp',
    uptime: 'sensor/Laufzeit',
    rssi: 'sensor/WLAN Signal',
    evGarage: 'event/Garage Ereignis',
    evKeys: 'event/Taster',
    sim: 'switch/Simulation',
    parts: 'text_sensor/Bauteile',
    fw: 'text_sensor/Firmware Version',
  };

  // Einstellungen (unten auf der Startseite). label = optionaler Anzeigename.
  const SETTINGS = [
    { title: 'Tor', icon: 'door', items: [
      { id: E.door, label: 'Tor fahren' },
      { id: 'select/Reaktion bei Hindernis' },
      { id: 'switch/Bei Laser-Ausfall wieder öffnen', hint: 'Fällt der Laser beim Schliessen aus, öffnet das Tor wieder.' },
      { id: 'switch/Warnton vor Schliessen' },
      { id: 'number/Lichtschranke Schwelle', hint: 'Freier Abstand quer durchs Tor. Kürzer = belegt.' },
      { id: 'button/Tor Impuls (wie Wandtaster)', label: 'Impuls wie Wandtaster', confirm: true },
    ] },
    { title: 'Licht & Präsenz', icon: 'bulb', items: [
      { id: E.light, label: 'Garagenlicht (AUX-Relais)' },
      { id: 'switch/Licht automatisch per Radar' },
      { id: 'number/Licht aus nach', hint: 'Nach so vielen Sekunden ohne Präsenz geht das Licht aus.' },
    ] },
    { title: 'Einparkhilfe', icon: 'car', items: [
      { id: 'switch/Parkanzeige automatisch' },
      { id: E.parkFar, hint: 'Ab diesem Abstand zur Rückwand startet die Anzeige.' },
      { id: E.parkStop, hint: 'Hier soll das Heck stehen bleiben.' },
      { id: 'number/Auto erkannt unter', hint: 'Laser an der Rückwand: kürzer = Auto steht in der Garage.' },
      { id: 'number/Motorhaube erkannt unter', hint: 'Nur mit Autosensor (VL53L1X) an der Torschiene. Er hat dann Vorrang.' },
    ] },
    { title: 'Beleuchtung', icon: 'sun', items: [
      { id: 'light/Display Beleuchtung' },
      { id: 'light/Taster Beleuchtung' },
      { id: 'light/LED Tor', label: 'LED Tor (Parkanzeige)' },
    ] },
    { title: 'LED-Rahmen', icon: 'sun', items: [
      { id: 'light/LED Gehäuse' },
      { id: 'switch/Torfahrt am Gehäuse', hint: 'Zeigt Öffnen und Schliessen am LED-Rahmen, auch wenn „LED Gehäuse“ aus ist.' },
      { id: 'select/Torfahrt Farbe Öffnen' },
      { id: 'select/Torfahrt Farbe Schliessen' },
      { id: 'switch/Warnblinken am Gehäuse', hint: 'Blinkt 4 s, bevor das Tor schliesst. Der Warnton ist eine eigene Option.' },
      { id: 'select/Warnblinken Farbe' },
      { id: 'switch/Einparken am Gehäuse', hint: 'Der Rahmen füllt sich beim Heranfahren, von Grün über Orange zu Rot. Am Stopp-Punkt blinkt er rot.' },
      { id: 'select/LED Gehäuse Farbfolge', hint: 'Nur ändern, wenn die Farben am Rahmen nicht stimmen (z. B. Grün statt Rot).' },
    ] },
    { title: 'Sensoren', icon: 'gauge', items: [
      { id: 'sensor/Temperatur' }, { id: 'sensor/Luftfeuchtigkeit' }, { id: 'sensor/Helligkeit' },
      { id: 'binary_sensor/Tor geschlossen' }, { id: 'binary_sensor/Tor ganz offen' },
      { id: 'binary_sensor/Antrieb fährt' }, { id: 'binary_sensor/Lichtschranke unterbrochen' },
      { id: 'sensor/Lichtschranke Distanz' }, { id: 'sensor/Abstand Motorhaube' }, { id: 'binary_sensor/Auto in Garage' },
      { id: 'sensor/Abstand Auto Rückwand' },
      { id: 'binary_sensor/Präsenz' }, { id: 'binary_sensor/Bewegung' },
      { id: 'binary_sensor/Stillstehende Person' }, { id: 'sensor/Radar Distanz' },
      { id: 'sensor/Radar Distanz Bewegung' }, { id: 'sensor/Radar Distanz Stillstand' },
    ] },
    { title: 'Ereignisse', icon: 'bell', items: [
      { id: E.evGarage, kind: 'events' }, { id: E.evKeys, kind: 'events' },
    ] },
    { title: 'Simulation', icon: 'play', items: [
      { id: E.sim, label: 'Simulation ein', hint: 'Relais sind gesperrt, das echte Tor bewegt sich nicht. Tor und Sensoren werden nachgespielt.' },
      { id: 'button/Sim Einparken abspielen', label: 'Einparken abspielen' },
      { id: 'button/Sim Funksender', label: 'Funksender drücken' },
      { id: 'switch/Sim Lichtschranke belegt', label: 'Lichtschranke belegt' },
      { id: 'switch/Sim Laser-Ausfall', label: 'Laser-Ausfall' },
      { id: 'switch/Sim Person', label: 'Person in der Garage' },
      { id: 'number/Sim Abstand Auto', label: 'Abstand Auto', hint: '0 = kein Auto' },
    ] },
    { title: 'Gerät', icon: 'chip', items: [
      { id: 'button/Neustart', label: 'Controller neu starten', confirm: true },
    ] },
  ];

  // Info-Seite
  const INFO = [
    { title: 'Firmware', icon: 'chip', items: [
      { id: 'text_sensor/Build-Zeit' },
      { id: 'text_sensor/ESPHome Version' },
      { id: '#ui', label: 'Weboberfläche' },
      { id: '#comment', label: 'Beschreibung' },
    ] },
    { title: 'Netzwerk', icon: 'wifi', items: [
      { id: 'text_sensor/Hostname', label: 'Lokaler Name', link: true },
      { id: 'text_sensor/IP-Adresse', link: true },
      { id: 'text_sensor/WLAN Name' },
      { id: 'sensor/WLAN Signal' },
      { id: 'text_sensor/WLAN Access Point' },
      { id: 'text_sensor/MAC-Adresse' },
    ] },
    { title: 'System', icon: 'gauge', items: [
      { id: E.uptime },
      { id: 'text_sensor/Neustart-Grund' },
      { id: 'sensor/ESP Temperatur' },
      { id: 'sensor/Freier Speicher' },
      { id: 'sensor/Freies PSRAM' },
      { id: 'sensor/Loop-Zeit' },
      { id: 'text_sensor/Geräteinfo', wide: true },
    ] },
    { title: 'Diagnose', icon: 'bell', items: [
      { id: 'binary_sensor/Laser Fehler', label: 'Laser vorne' },
      { id: 'sensor/Lichtschranke Signal' },
      { id: 'binary_sensor/Laser hinten Fehler', label: 'Laser hinten' },
      { id: 'sensor/Laser hinten Signal' },
      { id: 'text_sensor/Radar Firmware' },
      { id: 'sensor/Hindernisse gesamt' },
      { id: 'binary_sensor/Radar OUT' },
      { id: E.park },
      { id: E.obstacle },
    ] },
  ];

  // Anzeigetexte für An/Aus-Sensoren: [an, aus]
  const BIN_TXT = {
    'Tor geschlossen': ['ja', 'nein'], 'Tor ganz offen': ['ja', 'nein'],
    'Antrieb fährt': ['fährt', 'steht'], 'Lichtschranke unterbrochen': ['belegt', 'frei'],
    'Auto in Garage': ['da', 'weg'], 'Präsenz': ['erkannt', 'niemand'], 'Bewegung': ['ja', 'nein'],
    'Stillstehende Person': ['ja', 'nein'],
    'Laser Fehler': ['FEHLER', 'ok'], 'Laser hinten Fehler': ['FEHLER', 'ok'], 'Radar OUT': ['an', 'aus'], 'Hindernis-Anzeige': ['aktiv', '–'],
  };
  const BIN_BAD = new Set(['Laser Fehler', 'Laser hinten Fehler', 'Hindernis-Anzeige']);

  const EV_TXT = {
    hindernis: 'Hindernis beim Schliessen – Tor öffnet wieder',
    schliessen_blockiert: 'Schliessen abgebrochen (Schranke belegt / Laser-Fehler)',
    laser_ausfall: 'Laser beim Schliessen ausgefallen – Tor öffnet wieder',
    fehler: 'Fehler: Tor trotz Hindernis geschlossen!',
  };
  const evText = (t) => EV_TXT[t] || t.replace(/^taste(\d)_(kurz|doppelt|lang)$/, (_, n, k) =>
    `Taste ${n} ${k === 'kurz' ? 'kurz gedrückt' : k === 'doppelt' ? 'doppelt gedrückt' : 'lang gedrückt'}`);

  const DOOR_TXT = { 'öffnet': 'Tor öffnet', schliesst: 'Tor schliesst', geschlossen: 'Tor zu', offen: 'Tor offen', 'teilweise offen': 'Tor halb offen' };

  // ---------------------------------------------------------------------
  //  Kleine Helfer
  // ---------------------------------------------------------------------
  const $ = (sel, root = document) => root.querySelector(sel);
  function h(tag, attrs, ...kids) {
    const el = document.createElement(tag);
    if (attrs) for (const [k, v] of Object.entries(attrs)) {
      if (v == null || v === false) continue;
      if (k === 'class') el.className = v;
      else if (k.startsWith('on')) el.addEventListener(k.slice(2), v);
      else if (k === 'html') el.innerHTML = v;
      else el.setAttribute(k, v === true ? '' : v);
    }
    for (const c of kids.flat()) if (c != null && c !== false) el.append(c.nodeType ? c : document.createTextNode(c));
    return el;
  }
  // Eigene Geräte (Laser, Bewegungsmelder …): ESPHome liefert „domain/Gerät/Name“. Die Seite rechnet
  // überall mit „domain/Name“ und merkt sich den vollen Pfad für Befehle.
  const PATH = new Map();
  function shortId(id) { const a = id.split('/'); if (a.length < 3) return id; const k = a[0] + '/' + a.slice(2).join('/'); PATH.set(k, a); return k; }
  const split = (id) => { const i = id.indexOf('/'); return [id.slice(0, i), id.slice(i + 1)]; };
  const num = (v) => (v === null || v === undefined || v === '' || v === 'NA' || v === 'NaN') ? NaN : Number(v);
  const decimalsOf = (s) => { const m = /^-?\d+\.(\d+)/.exec(String(s || '')); return m ? m[1].length : 0; };
  const fmt = (v, d = 0) => isNaN(v) ? '–' : Number(v).toFixed(d);
  const time = (d = new Date()) => d.toLocaleTimeString('de-CH', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
  function fmtDuration(sec) {
    if (isNaN(sec)) return '–';
    sec = Math.floor(sec);
    const d = Math.floor(sec / 86400), hh = Math.floor(sec % 86400 / 3600), mm = Math.floor(sec % 3600 / 60), ss = sec % 60;
    if (d) return `${d} ${d === 1 ? 'Tag' : 'Tage'}, ${hh} Std. ${mm} Min.`;
    if (hh) return `${hh} Std. ${mm} Min.`;
    return `${mm} Min. ${ss} s`;
  }
  const fmtBytes = (b) => isNaN(b) ? '–' : b >= 1048576 ? (b / 1048576).toFixed(2) + ' MB' : Math.round(b / 1024) + ' KB';

  const ICONS = {
    door: '<path d="M3 21V9l9-6 9 6v12"/><path d="M6 21V11h12v10"/><path d="M6 14h12M6 17h12"/>',
    bulb: '<path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/>',
    car: '<path d="M5 17h14v-5l-2-5H7l-2 5z"/><circle cx="7.5" cy="17.5" r="1.5"/><circle cx="16.5" cy="17.5" r="1.5"/><path d="M5 12h14"/>',
    sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
    gauge: '<path d="M4 18a8 8 0 1 1 16 0"/><path d="M12 18l4-6"/>',
    bell: '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    chip: '<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>',
    wifi: '<path d="M2 9a15 15 0 0 1 20 0M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0"/><circle cx="12" cy="19" r="1"/>',
    therm: '<path d="M14 14.8V5a2 2 0 0 0-4 0v9.8a4 4 0 1 0 4 0z"/>',
    drop: '<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>',
    beam: '<path d="M3 12h18"/><path d="M3 8v8M21 8v8"/>',
    eye: '<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    x: '<path d="M6 6l12 12M18 6L6 18"/>',
    sliders: '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
    info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
    pause: '<path d="M8 5v14M16 5v14"/>', play: '<path d="M7 5l12 7-12 7z"/>', trash: '<path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/>',
  };
  const icon = (n, cls = '') => h('span', { class: 'ic ' + cls, html: `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${ICONS[n] || ''}</svg>` });

  // ---------------------------------------------------------------------
  //  Zustand + Abonnements
  // ---------------------------------------------------------------------
  const S = new Map();            // id -> letzter JSON-Stand (zusammengeführt)
  const subs = new Map();         // id -> Set(fn)
  const anySubs = new Set();
  function on(id, fn) { if (!subs.has(id)) subs.set(id, new Set()); subs.get(id).add(fn); if (S.has(id)) fn(S.get(id), null); }
  function apply(msg) {
    if (!msg || !msg.id) return;
    const id = msg.id = shortId(msg.id);
    const prev = S.get(id);
    const cur = Object.assign({}, prev || {}, msg);
    // Neues Ereignis = Zustandsmeldung ohne "domain" (die Komplettliste beim Verbinden hat eine)
    cur._fresh = 'event_type' in msg && !('domain' in msg);
    S.set(id, cur);
    (subs.get(id) || []).forEach((fn) => { try { fn(cur, prev); } catch (e) { console.error(e); } });
    anySubs.forEach((fn) => fn(cur, prev));
  }
  const get = (id) => S.get(id);
  const isOn = (id) => { const o = S.get(id); return !!o && (o.value === true || o.state === 'ON'); };
  const val = (id) => { const o = S.get(id); return o ? num(o.value) : NaN; };

  // ---------------------------------------------------------------------
  //  Befehle an den ESP
  // ---------------------------------------------------------------------
  async function act(id, action, params) {
    if (DEMO) return demoAct(id, action, params || {});
    const name = split(id)[1];
    const qs = params ? '?' + new URLSearchParams(params).toString() : '';
    try {
      const r = await fetch('/' + (PATH.get(id) || split(id)).map(encodeURIComponent).join('/') + `/${action}${qs}`, { method: 'POST' });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      return true;
    } catch (e) {
      toast(`„${name}“ hat nicht geklappt (${e.message})`, true);
      return false;
    }
  }

  // ---------------------------------------------------------------------
  //  Seite aufbauen
  // ---------------------------------------------------------------------
  function headSetup() {
    const add = (attrs) => document.head.append(h('meta', attrs));
    add({ name: 'viewport', content: 'width=device-width, initial-scale=1, viewport-fit=cover' });
    add({ name: 'theme-color', content: '#0b0f13' });
    add({ name: 'apple-mobile-web-app-capable', content: 'yes' });
    add({ name: 'mobile-web-app-capable', content: 'yes' });
    add({ name: 'apple-mobile-web-app-status-bar-style', content: 'black-translucent' });
    document.title = 'Garage';
    const ic = document.querySelector('link[rel=icon]') || h('link', { rel: 'icon' });
    ic.href = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><rect width="24" height="24" rx="5" fill="#3D6FA3"/><g fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${ICONS.door}</g></svg>`);
    document.head.append(ic);
    document.head.append(h('style', null, CSS));
  }

  let simBar, screenEl, settingsEl, infoEl, connEl, parkOv, obstOv, toastEl, logEl;

  function build() {
    const app = h('div', { class: 'app' },
      h('header', { class: 'top' },
        h('div', { class: 'brand' }, icon('door', 'brand-ic'), h('span', { id: 'title' }, 'Garage')),
        h('nav', { class: 'tabs' }, PAGES.map((pg) =>
          h('a', { href: '#' + pg.hash, 'data-page': pg.id }, icon(pg.icon), h('span', null, pg.label)))),
        h('button', { class: 'wake', id: 'wake', title: 'Bildschirm anlassen', onclick: toggleWake }, icon('sun')),
        connEl = h('div', { class: 'conn', title: 'Verbindung zum Controller' }, h('i'), h('span', null, 'verbinde…'))),
      simBar = h('button', { class: 'simbar', hidden: true, onclick: () => act(E.sim, 'turn_off') }, 'SIMULATION – das echte Tor bewegt sich nicht. Tippen zum Beenden.'),
      h('main', null,
        h('section', { id: 'page-home' },
          screenEl = buildScreen()),
        h('section', { id: 'page-settings', hidden: true },
          settingsEl = h('div', { class: 'grid' })),
        h('section', { id: 'page-info', hidden: true },
          infoEl = h('div', { class: 'grid' }),
          buildLogCard())),
      parkOv = buildPark(),
      obstOv = buildObstacle(),
      toastEl = h('div', { class: 'toast' }),
      DEMO ? buildDemoBar() : null);
    document.body.append(app);
    if (DEMO) document.body.classList.add('demo');
    on(E.sim, (o) => { simBar.hidden = !o.value; });
    infoEl.append(buildOverview());
    SETTINGS.forEach((c) => settingsEl.append(buildCard(c)));
    settingsEl.append(buildBackupCard(), buildUpdateCard());
    INFO.forEach((c) => infoEl.append(buildCard(c, true)));
    settingsEl.append(extraCard('Weitere', 'extra-set'));
    infoEl.append(extraCard('Weitere Werte', 'extra-info'));
    window.addEventListener('hashchange', route);
    route();
  }

  // Menü: Steuerung (#), Einstellungen (#einstellungen), Info (#info)
  const PAGES = [
    { id: 'home', hash: '', label: 'Steuerung', icon: 'door' },
    { id: 'settings', hash: 'einstellungen', label: 'Einstellungen', icon: 'sliders' },
    { id: 'info', hash: 'info', label: 'Info', icon: 'info' },
  ];
  function route() {
    const want = location.hash.replace('#', '');
    const cur = (PAGES.find((pg) => pg.hash === want) || PAGES[0]).id;
    PAGES.forEach((pg) => { $('#page-' + pg.id).hidden = pg.id !== cur; });
    document.querySelectorAll('.tabs a').forEach((a) => a.classList.toggle('active', a.dataset.page === cur));
    document.body.dataset.page = cur;
    if (cur === 'info') checkLatest();
    window.scrollTo(0, 0);
  }

  // ---------- Display-Spiegel (wie LVGL main_page) ----------
  function buildScreen() {
    const doorLbl = h('div', { class: 'scr-title' }, 'Tor');
    const doorPic = h('div', { class: 'door-pic' }, h('div', { class: 'door-panel' }));
    const tempLbl = h('span', null, '-- °C'), humLbl = h('span', null, '-- %');
    const carLbl = h('div', { class: 'scr-line' }, 'Auto: --');
    const beamLbl = h('div', { class: 'scr-line' }, 'Schranke: --');
    const faultLbl = h('div', { class: 'scr-fault' });
    const doorHint = h('small', null, '');
    const doorBtn = h('button', { class: 'big-btn door-btn', onclick: () => { haptic(); act(E.doorBtn, 'press'); } },
      h('span', { class: 'bb-main' }, 'Tor'), doorHint);
    const lightTxt = h('span', null, 'Licht');
    const lightBtn = h('button', { class: 'big-btn light-btn', onclick: () => { haptic(); act(E.light, 'toggle'); } },
      icon('bulb', 'bulb'), lightTxt);

    const scr = h('div', { class: 'screen' },
      h('div', { class: 'scr-row' }, h('span', { class: 'kv' }, icon('therm'), tempLbl), h('span', { class: 'kv' }, icon('drop'), humLbl)),
      h('div', { class: 'scr-head' }, doorPic, doorLbl),
      h('div', { class: 'scr-lines' }, h('span', { class: 'kv dim' }, icon('car'), carLbl), h('span', { class: 'kv dim' }, icon('beam'), beamLbl)),
      faultLbl,
      h('div', { class: 'scr-spacer' }),
      doorBtn, lightBtn);

    const doorUpdate = () => {
      const st = get(E.status) ? String(get(E.status).value) : '';
      doorLbl.textContent = DOOR_TXT[st] || (st ? 'Tor ' + st : 'Tor');
      const moving = st === 'öffnet' || st === 'schliesst';
      scr.dataset.door = st === 'geschlossen' ? 'closed' : st === 'offen' ? 'open' : moving ? (st === 'öffnet' ? 'opening' : 'closing') : st ? 'half' : '';
      doorHint.textContent = !st ? '' : st === 'geschlossen' ? 'öffnen' : moving ? 'anhalten' : 'schliessen';
    };
    on(E.status, doorUpdate);
    on(E.temp, (o) => { const v = num(o.value); tempLbl.textContent = isNaN(v) ? '-- °C' : v.toFixed(1) + ' °C'; });
    on(E.hum, (o) => { const v = num(o.value); humLbl.textContent = isNaN(v) ? '-- %' : v.toFixed(0) + ' %'; });
    on(E.car, (o) => { carLbl.textContent = o.value ? 'Auto: da' : 'Auto: weg'; });
    on(E.beam, (o) => { beamLbl.textContent = o.value ? 'Schranke: belegt' : 'Schranke: frei'; beamLbl.parentNode.classList.toggle('warn', !!o.value); });
    on(E.fault, (o) => { faultLbl.textContent = o.value ? 'LASER FEHLER!' : ''; });
    on(E.light, (o) => { lightTxt.textContent = o.value ? 'Licht aus' : 'Licht an'; lightBtn.classList.toggle('on', !!o.value); });
    return scr;
  }

  // ---------- Einparken (wie LVGL park_page) ----------
  let parkDismissed = false;
  function buildPark() {
    const big = h('div', { class: 'park-num' }, '--');
    const unit = h('div', { class: 'park-unit' }, 'cm');
    const bar = h('div', { class: 'park-bar' }, h('i'));
    const ov = h('div', { class: 'overlay park', hidden: true },
      h('button', { class: 'ov-close', title: 'Ausblenden', onclick: () => { parkDismissed = true; ov.hidden = true; releaseAutoWake(); } }, icon('x')),
      h('div', { class: 'park-title' }, 'Einparken'), big, unit, bar);
    on(E.park, (o) => {
      const r = num(o.value);
      if (isNaN(r)) { parkDismissed = false; ov.hidden = true; releaseAutoWake(); return; }
      if (!parkDismissed) { ov.hidden = false; autoWake(); }
      big.textContent = r <= 0 ? 'STOP' : r.toFixed(0);
      unit.style.visibility = r <= 0 ? 'hidden' : '';
      ov.dataset.c = r > 100 ? 'g' : r > 30 ? 'y' : 'r';
      ov.classList.toggle('stop', r <= 0);
      const far = val(E.parkFar), stop = val(E.parkStop);
      const span = (!isNaN(far) && !isNaN(stop) && far > stop) ? far - stop : 340;
      bar.firstChild.style.width = Math.max(0, Math.min(100, 100 * (1 - r / span))) + '%';
      if (r <= 0 && !ov.hidden) haptic(80);
    });
    return ov;
  }

  // ---------- Hindernis (wie LVGL obstacle_page) ----------
  function buildObstacle() {
    let obTitle;
    const ov = h('div', { class: 'overlay obst', hidden: true },
      h('div', { class: 'obst-mark' }, '!'), obTitle = h('div', { class: 'obst-title' }, 'HINDERNIS'), h('div', { class: 'obst-sub' }, 'Tor öffnet wieder'));
    let timer;
    const show = (ms) => { ov.hidden = false; haptic([200, 100, 200]); clearTimeout(timer); if (ms) timer = setTimeout(() => { ov.hidden = true; }, ms); };
    on(E.obstacle, (o) => { if (o.value) show(0); else { clearTimeout(timer); ov.hidden = true; obTitle.textContent = 'HINDERNIS'; } });
    on(E.evGarage, (o) => { if (o._fresh && o.event_type === 'laser_ausfall') obTitle.textContent = 'LASER-AUSFALL'; });
    on(E.evGarage, (o) => { if (o._fresh && o.event_type === 'hindernis' && !get(E.obstacle)) show(10000); });
    ov.addEventListener('click', () => { ov.hidden = true; });
    return ov;
  }

  // ---------- Karten / Steuerelemente ----------
  const placed = new Set([E.status, E.temp, E.hum, E.car, E.beam, E.fault, E.doorBtn, E.park, E.obstacle, E.parts, E.fw]);
  const extraIgnore = new Set();

  function buildCard(c, isInfo) {
    const body = h('div', { class: 'card-body' });
    const card = h('div', { class: 'card' }, h('h3', null, icon(c.icon), c.title), body);
    for (const it of c.items) {
      placed.add(it.id);
      const slot = h('div', { class: 'slot' + (it.wide ? ' wide' : '') });
      body.append(slot);
      if (it.id === '#ui') { slot.append(row(it.label, h('span', { class: 'val' }, `${UI_VERSION}${DEMO ? ' (Demo)' : ''}`))); continue; }
      if (it.id === '#comment') { slot.append(row(it.label, metaComment = h('span', { class: 'val' }, '–'))); continue; }
      let made = false;
      on(it.id, (o) => { if (!made && o.domain) { made = true; slot.append(control(o, it, isInfo)); } });
    }
    return card;
  }
  let metaComment;

  function extraCard(title, cls) {
    const body = h('div', { class: 'card-body' });
    const card = h('div', { class: 'card ' + cls, hidden: true }, h('h3', null, icon('gauge'), title), body);
    anySubs.add((o) => {
      if (!o.domain || placed.has(o.id) || extraIgnore.has(o.id)) return;
      const diag = o.entity_category === 2;
      if ((cls === 'extra-info') !== diag) return;
      placed.add(o.id);
      card.hidden = false;
      const slot = h('div', { class: 'slot' });
      body.append(slot);
      slot.append(control(o, { id: o.id }, diag));
    });
    return card;
  }

  // ---------- Info: Übersicht (Version, Aktualität, Zustand der Bauteile) ----------
  let latestEl, latest = null, latestBusy = false, latestAt = 0;
  const verNum = (v) => { const m = /(\d+)\.(\d+)\.(\d+)/.exec(String(v || '')); return m ? m[1] * 1e6 + m[2] * 1e3 + +m[3] : 0; };
  function showLatest() {
    if (!latestEl) return;
    const have = get(E.fw) ? String(get(E.fw).value || '') : '';
    let cls = '', t = 'wird geprüft …';
    if (latest === false) t = 'nicht prüfbar (kein Internet)';
    else if (latest && have) {
      const a = verNum(have), b = verNum(latest);
      if (a === b) { t = latest + ' · aktuell'; cls = 'good'; }
      else if (a < b) { t = latest + ' · Update verfügbar'; cls = 'upd'; }
      else { t = latest + ' · installiert ist neuer'; cls = 'good'; }
    }
    latestEl.textContent = t; latestEl.className = 'val ' + cls;
  }
  async function checkLatest() {
    if (latestBusy || (latest && Date.now() - latestAt < 600000)) return;
    latestBusy = true;
    try {
      if (DEMO) latest = UI_VERSION;
      else {
        const r = await fetch(REPO_YAML, { cache: 'no-store' });
        const m = r.ok && /^\s*fw_version:\s*"([\d.]+)"/m.exec(await r.text());
        latest = m ? m[1] : false;
      }
    } catch (e) { latest = false; }
    latestAt = Date.now(); latestBusy = false; showLatest();
  }
  function buildOverview() {
    const have = h('span', { class: 'val' }, '–');
    latestEl = h('span', { class: 'val' }, '–');
    const sum = h('span', { class: 'val' }, '–');
    const list = h('div', { class: 'parts' });
    on(E.fw, (o) => { have.textContent = o.value || '–'; showLatest(); });
    on(E.parts, (o) => {
      const it = String(o.value || '').split(';').filter(Boolean).map((x) => { const i = x.indexOf('='); return [x.slice(0, i), x.slice(i + 1)]; });
      const bad = it.filter(([, z]) => z !== 'ok' && !/optional/.test(z)).length;
      sum.textContent = !it.length ? '–' : bad ? `${bad} ohne Signal` : 'alle ok';
      sum.className = 'val ' + (bad ? 'bad' : it.length ? 'good' : '');
      list.replaceChildren(...it.map(([n, z]) => h('div', { class: 'part ' + (z === 'ok' ? 'ok' : /optional/.test(z) ? 'opt' : 'no') }, h('i'), h('span', null, n), h('b', null, z))));
    });
    return h('div', { class: 'card' }, h('h3', null, icon('info'), 'Übersicht'),
      h('div', { class: 'card-body' },
        h('div', { class: 'slot' }, row('Installierte Firmware', have)),
        h('div', { class: 'slot' }, row('Neueste Firmware (GitHub)', latestEl)),
        h('div', { class: 'slot' }, row('Bauteile', sum)), list));
  }

  // ---------- Einstellungen sichern und laden ----------
  const BACKUP_TYPE = 'garage-einstellungen', BACKUP_KEY = 'garage.sicherung';
  const BACKUP = [
    'select/Reaktion bei Hindernis', 'switch/Bei Laser-Ausfall wieder öffnen', 'switch/Warnton vor Schliessen',
    'number/Lichtschranke Schwelle', 'switch/Licht automatisch per Radar', 'number/Licht aus nach',
    'switch/Torfahrt am Gehäuse', 'select/Torfahrt Farbe Öffnen', 'select/Torfahrt Farbe Schliessen',
    'switch/Einparken am Gehäuse', 'switch/Warnblinken am Gehäuse', 'select/Warnblinken Farbe', 'select/LED Gehäuse Farbfolge',
    'switch/Parkanzeige automatisch', E.parkFar, E.parkStop, 'number/Auto erkannt unter', 'number/Motorhaube erkannt unter',
  ];
  let offerEl;
  function curVal(id) {
    const o = get(id); if (!o) return undefined;
    const d = split(id)[0];
    if (d === 'switch') return isOn(id);
    if (d === 'number') { const v = num(o.value); return isNaN(v) ? undefined : v; }
    return o.value == null ? undefined : String(o.value);
  }
  function makeBackup() {
    const werte = {};
    BACKUP.forEach((id) => { const v = curVal(id); if (v !== undefined) werte[id] = v; });
    if (!Object.keys(werte).length) return null;
    return { typ: BACKUP_TYPE, version: 1, erstellt: new Date().toISOString(), firmware: get(E.fw) ? String(get(E.fw).value) : '', werte };
  }
  const lsGet = () => { try { return JSON.parse(localStorage.getItem(BACKUP_KEY) || 'null'); } catch (e) { return null; } };
  const lsSet = (b) => { try { localStorage.setItem(BACKUP_KEY, JSON.stringify(b)); } catch (e) { /* privat */ } };
  function saveFile(b) {
    const a = h('a', { href: URL.createObjectURL(new Blob([JSON.stringify(b, null, 2)], { type: 'application/json' })), download: `garage-einstellungen-${b.erstellt.slice(0, 16).replace('T', '_').replace(':', '')}.json` });
    document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
  }
  function diffBackup(b) {
    return BACKUP.filter((id) => {
      const v = b.werte[id], c = curVal(id);
      return c !== undefined && typeof v === typeof c && (typeof v === 'number' ? Math.abs(v - c) > 1e-6 : v !== c);
    });
  }
  async function loadBackup(b, ask) {
    if (!b || b.typ !== BACKUP_TYPE || !b.werte) { toast('Das ist keine Sicherung der Garage', true); return; }
    const d = diffBackup(b);
    if (!d.length) { toast('Alles ist schon so eingestellt'); return; }
    if (ask && !confirm(`Sicherung laden? ${d.length} Einstellung(en) ändern sich:\n` + d.map((id) => '· ' + split(id)[1]).join('\n'))) return;
    let ok = 0;
    for (const id of d) {
      const v = b.werte[id], dom = split(id)[0];
      const res = await (dom === 'switch' ? act(id, v ? 'turn_on' : 'turn_off') : act(id, 'set', dom === 'number' ? { value: v } : { option: v }));
      if (res !== false) ok++;
    }
    toast(`${ok} von ${d.length} Einstellungen übernommen`, ok < d.length);
  }
  // Nach einem Update: weichen Einstellungen von der Sicherung ab, Wiederherstellen anbieten
  function checkAfterUpdate() {
    const b = lsGet();
    if (!b || !b.vorUpdate || fwBusy || !BACKUP.every((id) => !(id in b.werte) || curVal(id) !== undefined)) return;
    const d = diffBackup(b);
    delete b.vorUpdate; lsSet(b);
    if (d.length && offerEl) {
      offerEl.replaceChildren(h('div', { class: 'offer' }, `Nach dem Update weichen ${d.length} Einstellung(en) von der Sicherung ab.`,
        h('button', { class: 'btn', onclick: () => { offerEl.replaceChildren(); loadBackup(b, true); } }, 'Wiederherstellen')));
      location.hash = '#einstellungen';
    }
  }
  function filePick(accept, fn) {
    const i = h('input', { type: 'file', accept, class: 'filein' });
    i.addEventListener('change', () => { const f = i.files[0]; i.value = ''; if (f) fn(f); });
    return i;
  }
  function buildBackupCard() {
    const pick = filePick('.json,application/json', async (f) => {
      let b; try { b = JSON.parse(await f.text()); } catch (e) { toast('Die Datei ist keine gültige Sicherung', true); return; }
      loadBackup(b, true);
    });
    return h('div', { class: 'card' }, h('h3', null, icon('sliders'), 'Einstellungen sichern'), h('div', { class: 'card-body' },
      offerEl = h('div'),
      h('div', { class: 'slot' }, row('Als Datei speichern', h('button', { class: 'btn', onclick: () => { const b = makeBackup(); if (!b) return toast('Noch keine Daten vom Gerät', true); lsSet(b); saveFile(b); } }, 'Sichern'))),
      h('div', { class: 'slot' }, row('Aus Datei laden', h('button', { class: 'btn', onclick: () => pick.click() }, 'Laden')), pick)));
  }

  // ---------- Firmware-Update im Browser (ESPHome web_server OTA, POST /update) ----------
  let fwBusy = false;
  function buildUpdateCard() {
    const bar = h('div', { class: 'park-bar fwbar', hidden: true }, h('i'));
    const pick = filePick('.bin', upload);
    function upload(f) {
      if (fwBusy) return;
      if (!/\.bin$/i.test(f.name)) { toast('Bitte eine .bin-Datei wählen', true); return; }
      if (/factory/i.test(f.name)) { alert('Das ist das „Factory format“ für das erste Flashen per USB.\n\nFür das Update hier in ESPHome „OTA format“ herunterladen (Datei …ota.bin).'); return; }
      const st = get(E.status) ? String(get(E.status).value) : '';
      if (st === 'öffnet' || st === 'schliesst') { toast('Das Tor fährt gerade – Update danach starten', true); return; }
      if (!confirm(`Firmware „${f.name}“ (${Math.round(f.size / 1024)} KB) hochladen?\n\nDie Einstellungen werden vorher gesichert. Der Controller startet danach neu. Während des Updates das Tor nicht fahren und den Strom nicht trennen.`)) return;
      const b = makeBackup();
      if (b) { b.vorUpdate = true; lsSet(b); saveFile(b); }
      if (DEMO) { toast('Demo: Update würde jetzt starten'); return; }
      fwBusy = true; bar.hidden = false; bar.firstChild.style.width = '0%';
      const fd = new FormData(); fd.append('update', f, f.name);
      const x = new XMLHttpRequest();
      const done = (msg, bad) => { fwBusy = false; bar.hidden = true; toast(msg, bad); };
      x.open('POST', '/update');
      x.upload.onprogress = (e) => { if (e.lengthComputable) bar.firstChild.style.width = (100 * e.loaded / e.total) + '%'; };
      x.onload = () => {
        if (x.status === 200 && /Successful/i.test(x.responseText)) { S.clear(); done('Update erfolgreich – Controller startet neu …'); }
        else done('Update fehlgeschlagen: ' + (x.responseText || 'HTTP ' + x.status), true);
      };
      x.onerror = () => done('Update fehlgeschlagen: keine Verbindung', true);
      x.send(fd);
    }
    return h('div', { class: 'card' }, h('h3', null, icon('chip'), 'Firmware-Update'), h('div', { class: 'card-body' },
      h('div', { class: 'slot' }, row('Datei im OTA-Format (…ota.bin)', h('button', { class: 'btn', onclick: () => pick.click() }, 'Auswählen'), 'In ESPHome: Installieren → Manueller Download → OTA format'), pick, bar)));
  }

  const row = (label, right, hint) => h('div', { class: 'row' }, h('div', { class: 'lbl' }, label, hint ? h('small', null, hint) : null), right);

  function control(o, it, isInfo) {
    const label = it.label || o.name;
    switch (o.domain) {
      case 'switch': return ctlSwitch(o, label, it);
      case 'number': return ctlNumber(o, label, it);
      case 'select': return ctlSelect(o, label);
      case 'button': return ctlButton(o, label, it);
      case 'light': return ctlLight(o, label);
      case 'cover': return ctlCover(o, label);
      case 'event': return ctlEvent(o, label);
      default: return ctlValue(o, label, it);
    }
  }

  function ctlSwitch(o, label, it) {
    const inp = h('input', { type: 'checkbox', role: 'switch' });
    inp.addEventListener('change', () => act(o.id, inp.checked ? 'turn_on' : 'turn_off'));
    on(o.id, (s) => { inp.checked = !!s.value; });
    return row(label, h('label', { class: 'tgl' }, inp, h('i')), it.hint);
  }

  function ctlNumber(o, label, it) {
    const min = num(o.min_value), max = num(o.max_value), step = num(o.step) || 1, d = decimalsOf(o.step);
    const uom = o.uom || '';
    const out = h('output', { class: 'val' });
    const rng = h('input', { type: 'range', min, max, step });
    let editUntil = 0, timer;
    const show = (v) => { out.textContent = fmt(v, d) + (uom ? ' ' + uom : ''); };
    const send = (v) => { editUntil = Date.now() + 1500; clearTimeout(timer); timer = setTimeout(() => act(o.id, 'set', { value: Number(v).toFixed(d) }), 350); };
    const clamp = (v) => Math.min(max, Math.max(min, Math.round(v / step) * step));
    rng.addEventListener('input', () => { editUntil = Date.now() + 5000; show(rng.value); });
    rng.addEventListener('change', () => send(rng.value));
    const nudge = (dir) => { const v = clamp(Number(rng.value) + dir * step); rng.value = v; show(v); send(v); };
    on(o.id, (s) => { if (Date.now() < editUntil) return; const v = num(s.value); if (!isNaN(v)) { rng.value = v; show(v); } });
    return h('div', { class: 'num' },
      row(label, out, it.hint),
      h('div', { class: 'num-ctl' },
        h('button', { class: 'step', onclick: () => nudge(-1), 'aria-label': 'weniger' }, '−'), rng,
        h('button', { class: 'step', onclick: () => nudge(1), 'aria-label': 'mehr' }, '+')));
  }

  function ctlSelect(o, label) {
    const sel = h('select', null, (o.option || []).map((x) => h('option', { value: x }, x)));
    sel.addEventListener('change', () => act(o.id, 'set', { option: sel.value }));
    on(o.id, (s) => { if (document.activeElement !== sel) sel.value = s.value; });
    return h('div', { class: 'sel' }, h('div', { class: 'lbl' }, label), sel);
  }

  function ctlButton(o, label, it) {
    const b = h('button', { class: 'btn' + (it.confirm ? ' danger' : '') }, it.confirm ? 'Auslösen' : 'Drücken');
    let armed = 0;
    b.addEventListener('click', () => {
      if (it.confirm && Date.now() > armed) { armed = Date.now() + 3000; b.textContent = 'Wirklich?'; b.classList.add('armed'); setTimeout(() => { b.textContent = 'Auslösen'; b.classList.remove('armed'); }, 3000); return; }
      armed = 0; b.textContent = it.confirm ? 'Auslösen' : 'Drücken'; b.classList.remove('armed');
      act(o.id, 'press');
    });
    return row(label, b);
  }

  function ctlCover(o, label) {
    const mk = (t, a, cls) => h('button', { class: 'btn ' + cls, onclick: () => { haptic(); act(o.id, a); } }, t);
    const st = h('span', { class: 'val' });
    on(o.id, (s) => {
      const op = s.current_operation;
      st.textContent = op === 'OPENING' ? 'öffnet …' : op === 'CLOSING' ? 'schliesst …' : s.state === 'CLOSED' ? 'zu' : num(s.value) >= 1 ? 'offen' : 'halb offen';
    });
    return h('div', null, row(label, st), h('div', { class: 'cover-btns' }, mk('Auf', 'open', 'g'), mk('Stopp', 'stop', 'r'), mk('Zu', 'close', 'b')));
  }

  function ctlLight(o, label) {
    const inp = h('input', { type: 'checkbox', role: 'switch' });
    inp.addEventListener('change', () => act(o.id, inp.checked ? 'turn_on' : 'turn_off'));
    const swatch = h('span', { class: 'swatch' });
    const more = h('div', { class: 'light-more', hidden: true });
    const head = h('div', { class: 'row light-head' },
      h('button', { class: 'lbl linkish', onclick: () => { more.hidden = !more.hidden; head.classList.toggle('open', !more.hidden); } }, swatch, label, h('span', { class: 'chev' }, '›')),
      h('label', { class: 'tgl' }, inp, h('i')));
    const bri = h('input', { type: 'range', min: 1, max: 255, step: 1 });
    const briOut = h('output', { class: 'val' });
    let briEdit = 0;
    bri.addEventListener('input', () => { briEdit = Date.now() + 4000; briOut.textContent = Math.round(bri.value / 2.55) + ' %'; });
    bri.addEventListener('change', () => { briEdit = Date.now() + 1500; act(o.id, 'turn_on', { brightness: bri.value }); });
    more.append(h('div', { class: 'sub' }, h('div', { class: 'lbl' }, 'Helligkeit'), briOut), bri);
    let col, eff;
    if (o.color_mode && /rgb/.test(o.color_mode)) {
      col = h('input', { type: 'color' });
      col.addEventListener('change', () => { const c = col.value; act(o.id, 'turn_on', { r: parseInt(c.substr(1, 2), 16), g: parseInt(c.substr(3, 2), 16), b: parseInt(c.substr(5, 2), 16) }); });
      more.append(h('div', { class: 'sub' }, h('div', { class: 'lbl' }, 'Farbe'), col));
    }
    if (o.effects && o.effects.length > 1) {
      eff = h('select', null, o.effects.map((x) => h('option', { value: x }, x === 'None' ? 'kein Effekt' : x)));
      eff.addEventListener('change', () => act(o.id, 'turn_on', { effect: eff.value }));
      more.append(h('div', { class: 'sub' }, h('div', { class: 'lbl' }, 'Effekt'), eff));
    }
    on(o.id, (s) => {
      const isOnL = s.state === 'ON' || s.value === 'ON';
      inp.checked = isOnL;
      if (Date.now() > briEdit && s.brightness != null) { bri.value = s.brightness; briOut.textContent = Math.round(s.brightness / 2.55) + ' %'; }
      const c = s.color && s.color.r != null ? s.color : null;
      const hex = c ? '#' + [c.r, c.g, c.b].map((x) => Math.round(x).toString(16).padStart(2, '0')).join('') : '#ffd27a';
      if (col && document.activeElement !== col && c) col.value = hex;
      if (eff && document.activeElement !== eff && s.effect) eff.value = s.effect;
      swatch.style.background = isOnL ? hex : 'transparent';
      swatch.classList.toggle('off', !isOnL);
    });
    return h('div', { class: 'light' }, head, more);
  }

  const evLists = new Map();
  function ctlEvent(o, label) {
    const list = h('ul', { class: 'evlist' }, h('li', { class: 'dim' }, 'Noch nichts seit dem Öffnen der Seite.'));
    evLists.set(o.id, list);
    on(o.id, (s) => {
      if (!s._fresh || !s.event_type) return;
      if (list.firstChild && list.firstChild.classList.contains('dim')) list.firstChild.remove();
      const bad = s.event_type in EV_TXT;
      list.prepend(h('li', { class: bad ? 'bad' : '' }, h('time', null, time()), evText(s.event_type)));
      while (list.children.length > 8) list.lastChild.remove();
      if (bad && o.id === E.evGarage && s.event_type !== 'hindernis') toast(evText(s.event_type), true);
    });
    return h('div', { class: 'ev' }, h('div', { class: 'lbl' }, label), list);
  }

  function ctlValue(o, label, it) {
    const v = h('span', { class: 'val' });
    const isLink = it.link;
    let uptimeBase = null;
    on(o.id, (s) => {
      let t, bad = false;
      if (o.domain === 'binary_sensor') {
        const txt = BIN_TXT[o.name] || ['an', 'aus'];
        t = s.value ? txt[0] : txt[1];
        bad = !!s.value && BIN_BAD.has(o.name);
        v.classList.toggle('on', !!s.value);
      } else if (o.domain === 'sensor') {
        const n = num(s.value);
        if (o.name === 'Laufzeit') { uptimeBase = isNaN(n) ? null : [n, Date.now()]; t = fmtDuration(n); }
        else if (o.name === 'Freier Speicher' || o.name === 'Freies PSRAM') t = fmtBytes(n);
        else if (o.name === 'WLAN Signal') { t = isNaN(n) ? '–' : `${n.toFixed(0)} dBm · ${n > -60 ? 'sehr gut' : n > -70 ? 'gut' : n > -80 ? 'mässig' : 'schwach'}`; v.dataset.bars = isNaN(n) ? 0 : n > -60 ? 4 : n > -70 ? 3 : n > -80 ? 2 : 1; }
        else t = isNaN(n) ? '–' : fmt(n, decimalsOf(s.state)) + (o.uom ? ' ' + o.uom : '');
      } else {
        t = s.value == null || s.value === '' ? '–' : String(s.value);
        if (it.wide) t = t.split('|').map((x) => x.trim()).join('\n');
      }
      v.classList.toggle('bad', bad);
      if (isLink && t !== '–') { v.textContent = ''; v.append(h('a', { href: 'http://' + t + '/' }, t)); }
      else v.textContent = t;
    });
    if (o.name === 'Laufzeit') setInterval(() => { if (uptimeBase && !document.hidden) v.textContent = fmtDuration(uptimeBase[0] + (Date.now() - uptimeBase[1]) / 1000); }, 1000);
    if (o.name === 'WLAN Signal') v.classList.add('rssi');
    return it.wide ? h('div', { class: 'row wide' }, h('div', { class: 'lbl' }, label), v) : row(label, v);
  }

  // ---------- Live-Log (Info-Seite) ----------
  let logPaused = false;
  function buildLogCard() {
    logEl = h('pre', { class: 'log' });
    const pauseBtn = h('button', { class: 'icon-btn', title: 'Anhalten', onclick: () => { logPaused = !logPaused; pauseBtn.replaceChildren(icon(logPaused ? 'play' : 'pause')); } }, icon('pause'));
    return h('div', { class: 'card log-card' },
      h('h3', null, icon('chip'), 'Live-Log', h('span', { class: 'grow' }), pauseBtn,
        h('button', { class: 'icon-btn', title: 'Leeren', onclick: () => logEl.replaceChildren() }, icon('trash'))),
      logEl);
  }
  function addLog(line) {
    if (logPaused || !logEl) return;
    // eslint-disable-next-line no-control-regex
    const clean = String(line).replace(/\x1b\[[0-9;]*m/g, '');
    const lvl = (/^\[(\w)\]/.exec(clean) || [])[1] || '';
    const stick = logEl.scrollTop + logEl.clientHeight >= logEl.scrollHeight - 8;
    logEl.append(h('div', { class: 'l-' + lvl }, clean));
    while (logEl.childElementCount > 300) logEl.firstChild.remove();
    if (stick) logEl.scrollTop = logEl.scrollHeight;
  }

  // ---------- Hinweise ----------
  let toastTimer;
  function toast(msg, bad) {
    toastEl.textContent = msg;
    toastEl.classList.toggle('bad', !!bad);
    toastEl.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove('show'), 3500);
  }
  function haptic(p = 15) { try { navigator.vibrate && navigator.vibrate(p); } catch (e) { /* egal */ } }

  // ---------------------------------------------------------------------
  //  Bildschirm anlassen (Auto: Telefon in der Halterung)
  //  Wake-Lock gibt es nur über HTTPS – sonst ein stummes Mini-Video.
  // ---------------------------------------------------------------------
  let wakeLock = null, wakeVideo = null, wakeWanted = false, wakeAuto = false;
  const NOSLEEP_MP4 = 'AAAAIGZ0eXBpc29tAAACAGlzb21pc28yYXZjMW1wNDEAAAMpbW9vdgAAAGxtdmhkAAAAAAAAAAAAAAAAAAAD6AAAB9AAAQAAAQAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAgAAAlN0cmFrAAAAXHRraGQAAAADAAAAAAAAAAAAAAABAAAAAAAAB9AAAAAAAAAAAAAAAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAABAAAAAABAAAAAQAAAAAAAkZWR0cwAAABxlbHN0AAAAAAAAAAEAAAfQAAAAAAABAAAAAAHLbWRpYQAAACBtZGhkAAAAAAAAAAAAAAAAAABAAAAAgABVxAAAAAAALWhkbHIAAAAAAAAAAHZpZGUAAAAAAAAAAAAAAABWaWRlb0hhbmRsZXIAAAABdm1pbmYAAAAUdm1oZAAAAAEAAAAAAAAAAAAAACRkaW5mAAAAHGRyZWYAAAAAAAAAAQAAAAx1cmwgAAAAAQAAATZzdGJsAAAAtnN0c2QAAAAAAAAAAQAAAKZhdmMxAAAAAAAAAAEAAAAAAAAAAAAAAAAAAAAAABAAEABIAAAASAAAAAAAAAABFUxhdmM2MC4zMS4xMDIgbGlieDI2NAAAAAAAAAAAAAAAGP//AAAALGF2Y0MBQsAK/+EAFWdCwAraewEQAAADABAAAAMAIPEiagEABGjOPIAAAAAQcGFzcAAAAAEAAAABAAAAFGJ0cnQAAAAAAAAKZAAACmQAAAAYc3R0cwAAAAAAAAABAAAAAgAAQAAAAAAUc3RzcwAAAAAAAAABAAAAAQAAABxzdHNjAAAAAAAAAAEAAAABAAAAAgAAAAEAAAAcc3RzegAAAAAAAAAAAAAAAgAAApAAAAAJAAAAFHN0Y28AAAAAAAAAAQAAA1kAAABidWR0YQAAAFptZXRhAAAAAAAAACFoZGxyAAAAAAAAAABtZGlyYXBwbAAAAAAAAAAAAAAAAC1pbHN0AAAAJal0b28AAAAdZGF0YQAAAAEAAAAATGF2ZjYwLjE2LjEwMAAAAAhmcmVlAAACoW1kYXQAAAJ6BgX//3bcRem95tlIt5Ys2CDZI+7veDI2NCAtIGNvcmUgMTY0IHIzMTA4IDMxZTE5ZjkgLSBILjI2NC9NUEVHLTQgQVZDIGNvZGVjIC0gQ29weWxlZnQgMjAwMy0yMDIzIC0gaHR0cDovL3d3dy52aWRlb2xhbi5vcmcveDI2NC5odG1sIC0gb3B0aW9uczogY2FiYWM9MCByZWY9MSBkZWJsb2NrPTE6MDowIGFuYWx5c2U9MHgxOjB4MSBtZT1oZXggc3VibWU9MiBwc3k9MSBwc3lfcmQ9MS4wMDowLjAwIG1peGVkX3JlZj0wIG1lX3JhbmdlPTE2IGNocm9tYV9tZT0xIHRyZWxsaXM9MCA4eDhkY3Q9MCBjcW09MCBkZWFkem9uZT0yMSwxMSBmYXN0X3Bza2lwPTEgY2hyb21hX3FwX29mZnNldD0wIHRocmVhZHM9MSBsb29rYWhlYWRfdGhyZWFkcz0xIHNsaWNlZF90aHJlYWRzPTAgbnI9MCBkZWNpbWF0ZT0xIGludGVybGFjZWQ9MCBibHVyYXlfY29tcGF0PTAgc3RpdGNoYWJsZT0xIGNvbnN0cmFpbmVkX2ludHJhPTAgYmZyYW1lcz0wIHdlaWdodHA9MCBrZXlpbnQ9MjUwIGtleWludF9taW49MSBzY2VuZWN1dD00MCBpbnRyYV9yZWZyZXNoPTAgcmNfbG9va2FoZWFkPTEwIHJjPWNyZiBtYnRyZWU9MSBjcmY9MjMuMCBxY29tcD0wLjYwIHFwbWluPTAgcXBtYXg9NjkgcXBzdGVwPTQgaXBfcmF0aW89MS40MCBhcT0xOjEuMDAAgAAAAA5liIQGf///D0UAAU9/gAAAAAVBmiAY9Q==', NOSLEEP_WEBM = 'GkXfo59ChoEBQveBAULygQRC84EIQoKEd2VibUKHgQJChYECGFOAZwEAAAAAAAH9EU2bdLpNu4tTq4QVSalmU6yBoU27i1OrhBZUrmtTrIHYTbuMU6uEElTDZ1OsggEeTbuMU6uEHFO7a1OsggHn7AEAAAAAAABZAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAVSalmsirXsYMPQkBNgI1MYXZmNjAuMTYuMTAwV0GNTGF2ZjYwLjE2LjEwMESJiECfQAAAAAAAFlSua8GuAQAAAAAAADjXgQFzxYhFsJPDtvC8/pyBACK1nIN1bmSIgQCGhVZfVlA4g4EBI+ODhDuaygDgibCBELqBEJqBAhJUw2f8c3OgY8CAZ8iaRaOHRU5DT0RFUkSHjUxhdmY2MC4xNi4xMDBzc9ZjwItjxYhFsJPDtvC8/mfIoUWjh0VOQ09ERVJEh5RMYXZjNjAuMzEuMTAyIGxpYnZweGfIoUWjiERVUkFUSU9ORIeTMDA6MDA6MDIuMDAwMDAwMDAwAB9DtnXD54EAo6OBAACAEAIAnQEqEAAQAABHCIWFiJmEiAICAAwNYAD+/6tQgKOZgQPoALEBAAEQEAAYADA/9AwAAAD+/6tQgBxTu2uRu4+zgQC3iveBAfGCAZ/wgQM=';
  async function wakeOn() {
    try {
      if ('wakeLock' in navigator && window.isSecureContext) { wakeLock = await navigator.wakeLock.request('screen'); return true; }
    } catch (e) { /* weiter mit Video */ }
    if (!wakeVideo) {
      wakeVideo = h('video', { playsinline: true, muted: true, loop: true, class: 'nosleep', 'aria-hidden': 'true' },
        h('source', { src: 'data:video/webm;base64,' + NOSLEEP_WEBM, type: 'video/webm' }),
        h('source', { src: 'data:video/mp4;base64,' + NOSLEEP_MP4, type: 'video/mp4' }));
      wakeVideo.muted = true;
      document.body.append(wakeVideo);
    }
    try { await wakeVideo.play(); return true; } catch (e) { return false; }
  }
  function wakeOff() {
    if (wakeLock) { wakeLock.release().catch(() => {}); wakeLock = null; }
    if (wakeVideo) wakeVideo.pause();
  }
  function setWakeUi() { $('#wake').classList.toggle('on', wakeWanted || wakeAuto); }
  async function toggleWake() {
    wakeWanted = !wakeWanted;
    try { localStorage.setItem('garage.wake', wakeWanted ? '1' : '0'); } catch (e) { /* privat */ }
    if (wakeWanted) { const ok = await wakeOn(); toast(ok ? 'Bildschirm bleibt an, solange die Seite offen ist' : 'Bildschirm anlassen wird von diesem Browser nicht unterstützt', !ok); }
    else if (!wakeAuto) wakeOff();
    setWakeUi();
  }
  function autoWake() { if (!wakeAuto) { wakeAuto = true; wakeOn(); setWakeUi(); } }
  function releaseAutoWake() { if (wakeAuto) { wakeAuto = false; if (!wakeWanted) wakeOff(); setWakeUi(); } }
  function restoreWake() {
    let saved = '0';
    try { saved = localStorage.getItem('garage.wake') || '0'; } catch (e) { /* privat */ }
    if (saved !== '1') return;
    wakeWanted = true; setWakeUi();
    const kick = () => { wakeOn(); document.removeEventListener('pointerdown', kick); };
    wakeOn().then((ok) => { if (!ok) document.addEventListener('pointerdown', kick); });
  }
  document.addEventListener('visibilitychange', () => { if (!document.hidden && (wakeWanted || wakeAuto)) wakeOn(); });

  // ---------------------------------------------------------------------
  //  Verbindung (Server-Sent Events)
  // ---------------------------------------------------------------------
  let es = null, lastMsg = 0, retryMs = 1000, retryTimer = null;
  function setConn(state, txt) {
    connEl.dataset.s = state;
    connEl.lastChild.textContent = txt;
  }
  function connect() {
    clearTimeout(retryTimer);
    if (es) { es.close(); es = null; }
    setConn('wait', 'verbinde…');
    es = new EventSource('/events');
    const alive = () => { lastMsg = Date.now(); if (connEl.dataset.s !== 'ok') { setConn('ok', 'verbunden'); retryMs = 1000; } };
    es.addEventListener('open', () => { alive(); setTimeout(checkAfterUpdate, 4000); });
    es.addEventListener('ping', (e) => {
      alive();
      if (!e.data) return;
      try {
        const cfg = JSON.parse(e.data);
        if (cfg.title) { $('#title').textContent = cfg.title; document.title = cfg.title; }
        if (metaComment && cfg.comment) metaComment.textContent = cfg.comment;
        if (cfg.uptime != null && !S.has(E.uptime)) apply({ id: E.uptime, value: cfg.uptime, state: cfg.uptime + ' s' });
      } catch (err) { /* kein JSON */ }
    });
    es.addEventListener('state', (e) => { alive(); try { apply(JSON.parse(e.data)); } catch (err) { console.warn(err); } });
    es.addEventListener('log', (e) => { alive(); addLog(e.data); });
    es.onerror = () => {
      setConn('bad', 'getrennt');
      es.close(); es = null;
      retryTimer = setTimeout(connect, retryMs);
      retryMs = Math.min(retryMs * 2, 10000);
    };
  }
  // Ohne Lebenszeichen (z. B. WLAN gewechselt) neu verbinden
  setInterval(() => { if (!DEMO && es && lastMsg && Date.now() - lastMsg > 25000) connect(); }, 5000);
  document.addEventListener('visibilitychange', () => {
    if (DEMO || document.hidden) return;
    if (!es || Date.now() - lastMsg > 8000) connect();   // zurück aus dem Hintergrund: sofort frisch
  });

  // ---------------------------------------------------------------------
  //  Demo-Modus (Vorschau ohne Controller)
  // ---------------------------------------------------------------------
  const D = {};
  function demoEntities() {
    const ent = (domain, name, extra) => apply(Object.assign({ id: `${domain}/${name}`, domain, name, entity_category: 0 }, extra));
    const sens = (name, v, uom, d = 0, cat = 0) => ent('sensor', name, { value: v, state: isNaN(v) ? 'NA' : `${Number(v).toFixed(d)}${uom ? ' ' + uom : ''}`, uom, entity_category: cat });
    const bin = (name, v, cat = 0) => ent('binary_sensor', name, { value: v, state: v ? 'ON' : 'OFF', entity_category: cat });
    const txt = (name, v, cat = 0) => ent('text_sensor', name, { value: v, state: v, entity_category: cat });
    const sw = (name, v, cat = 0) => ent('switch', name, { value: v, state: v ? 'ON' : 'OFF', entity_category: cat });
    const nb = (name, v, min, max, step, uom) => ent('number', name, { value: String(v), state: `${v} ${uom}`, min_value: String(min), max_value: String(max), step: String(step), uom, mode: 0, entity_category: 1 });
    const li = (name, on, bri, mode, color, effects, cat = 0) => ent('light', name, { value: on ? 'ON' : 'OFF', state: on ? 'ON' : 'OFF', brightness: bri, color_mode: mode, color: color || {}, effect: 'None', effects: effects || ['None'], entity_category: cat });
    ent('cover', 'Garagentor', { value: 0, state: 'CLOSED', current_operation: 'IDLE' });
    txt('Torstatus', 'geschlossen');
    ent('button', 'Tor Taste', {});
    sens('Temperatur', 8.4, '°C', 1); sens('Luftfeuchtigkeit', 61, '%', 0); sens('Helligkeit', 42, 'lx', 1);
    bin('Auto in Garage', false); bin('Lichtschranke unterbrochen', false); bin('Laser Fehler', false, 2);
    sw('AUX Relais', false);
    sens('Einparken Restabstand', NaN, 'cm', 0, 2); bin('Hindernis-Anzeige', false, 2);
    ent('select', 'Reaktion bei Hindernis', { value: 'Doppelimpuls (Stopp, dann Auf)', state: 'Doppelimpuls (Stopp, dann Auf)', option: ['Impuls (Antrieb reversiert)', 'Doppelimpuls (Stopp, dann Auf)', 'Stopp-Kontakt + Impuls'], entity_category: 1 });
    const farben = ['Orange', 'Rot', 'Gelb', 'Grün', 'Türkis', 'Blau', 'Violett', 'Weiss'];
    ent('select', 'Torfahrt Farbe Öffnen', { value: 'Grün', state: 'Grün', option: farben, entity_category: 1 });
    ent('select', 'Torfahrt Farbe Schliessen', { value: 'Orange', state: 'Orange', option: farben, entity_category: 1 });
    ent('select', 'Warnblinken Farbe', { value: 'Orange', state: 'Orange', option: farben, entity_category: 1 });
    ent('select', 'LED Gehäuse Farbfolge', { value: 'RGB', state: 'RGB', option: ['RGB', 'GRB', 'BGR', 'BRG', 'RBG', 'GBR'], entity_category: 1 });
    sw('Torfahrt am Gehäuse', true, 1); sw('Warnblinken am Gehäuse', true, 1); sw('Einparken am Gehäuse', true, 1);
    sw('Bei Laser-Ausfall wieder öffnen', true, 1); sw('Warnton vor Schliessen', true, 1); sw('Licht automatisch per Radar', true, 1); sw('Parkanzeige automatisch', true, 1);
    nb('Lichtschranke Schwelle', 280, 50, 800, 5, 'cm'); nb('Licht aus nach', 120, 10, 1800, 10, 's');
    nb('Parkanzeige Start', 400, 100, 800, 10, 'cm'); nb('Parkanzeige Stopp', 60, 10, 300, 5, 'cm');
    nb('Auto erkannt unter', 300, 50, 600, 10, 'cm'); nb('Motorhaube erkannt unter', 230, 50, 350, 5, 'cm');
    sw('Simulation', false); sw('Sim Lichtschranke belegt', false); sw('Sim Laser-Ausfall', false); sw('Sim Person', false);
    nb('Sim Abstand Auto', 0, 0, 650, 1, 'cm'); ent('button', 'Sim Einparken abspielen', {}); ent('button', 'Sim Funksender', {});
    sens('Abstand Motorhaube', 312, 'cm'); sens('Radar Distanz Stillstand', 0, 'cm'); bin('Laser hinten Fehler', false, 2);
    sens('Lichtschranke Signal', 1840, '', 0, 2); sens('Laser hinten Signal', 960, '', 0, 2); txt('Radar Firmware', 'V2.44.24073110', 2);
    txt('Bauteile', 'Laser vorne=ok;Laser hinten=ok;Bewegungsmelder=ok;Autosensor=kein Wert (optional);Klima=ok;Lichtsensor=ok;Touch=ok;Port-Expander=ok;', 2);
    ent('button', 'Tor Impuls (wie Wandtaster)', { entity_category: 1 }); ent('button', 'Neustart', { entity_category: 1 });
    li('Display Beleuchtung', true, 153, 'brightness', null, ['None'], 1);
    li('Taster Beleuchtung', true, 255, 'rgb', { r: 0, g: 255, b: 40 }, ['None', 'Status', 'Rainbow']);
    li('LED Gehäuse', false, 200, 'rgb', { r: 255, g: 140, b: 40 }, ['None', 'Rainbow', 'Color Wipe', 'Pulse', 'Warnblinken', 'Strobe weiss', 'Twinkle', 'Scan']);
    li('LED Tor', false, 178, 'rgb', { r: 0, g: 255, b: 0 }, ['None', 'Parkposition', 'Rainbow', 'Color Wipe', 'Strobe']);
    bin('Tor geschlossen', true); bin('Tor ganz offen', false); bin('Antrieb fährt', false);
    sens('Lichtschranke Distanz', 312, 'cm'); sens('Abstand Auto Rückwand', 552, 'cm');
    bin('Präsenz', false); bin('Bewegung', false); bin('Stillstehende Person', false);
    sens('Radar Distanz', 0, 'cm'); sens('Radar Distanz Bewegung', 0, 'cm');
    bin('Radar OUT', false, 2);
    ent('event', 'Garage Ereignis', { event_types: ['hindernis', 'schliessen_blockiert', 'fehler'] });
    ent('event', 'Taster', { event_types: [] });
    sens('WLAN Signal', -63, 'dBm', 0, 2); sens('Laufzeit', 273845, 's', 0, 2); sens('ESP Temperatur', 41.3, '°C', 1, 2);
    sens('Freier Speicher', 182344, 'B', 0, 2); sens('Freies PSRAM', 8123456, 'B', 0, 2); sens('Loop-Zeit', 9, 'ms', 0, 2);
    sens('Hindernisse gesamt', 3, '', 0, 2);
    txt('Firmware Version', '1.2.1', 2); txt('Build-Zeit', '2026-12-25 10:00:00 +0100', 2); txt('ESPHome Version', '2026.12.2 (config hash 0x5d1c2e7a)', 2);
    txt('Hostname', 'garage-controller.local', 2); txt('IP-Adresse', '192.168.1.57', 2); txt('WLAN Name', 'Schneider-Home', 2);
    txt('WLAN Access Point', 'A4:2B:B0:11:7C:E2', 2); txt('MAC-Adresse', '7C:DF:A1:E3:40:18', 2);
    txt('Neustart-Grund', 'Power on reset', 2);
    txt('Geräteinfo', '16384KB Flash|PSRAM: 8192KB|Chip: ESP32-S3 Features:WIFI_BGN,BLE, Cores:2 Revision:0.2|CPU Frequency: 240 MHz|ESP-IDF: v5.5.1|EFuse MAC: 7C:DF:A1:E3:40:18|Reset: Power On', 2);
    if (metaComment) metaComment.textContent = 'Garage-Controller v1.2.1 – Chamberlain ML1000EV';
    setConn('ok', 'Demo');
    D.door = 'geschlossen';
  }
  const dset = (id, patch) => apply(Object.assign({ id }, patch));
  const dbin = (name, v) => dset('binary_sensor/' + name, { value: v, state: v ? 'ON' : 'OFF' });
  function demoDoor(target) {
    clearTimeout(D.doorT);
    const moving = target === 'offen' ? 'öffnet' : 'schliesst';
    D.door = moving;
    dset(E.status, { value: moving, state: moving });
    dset(E.door, { current_operation: moving === 'öffnet' ? 'OPENING' : 'CLOSING', state: 'OPEN' });
    dbin('Antrieb fährt', true); dbin('Tor geschlossen', false); dbin('Tor ganz offen', false);
    demoLog('I', 'cover', `'Garagentor' - ${moving === 'öffnet' ? 'Opening' : 'Closing'}`);
    D.doorT = setTimeout(() => {
      D.door = target;
      dset(E.status, { value: target, state: target });
      dset(E.door, { current_operation: 'IDLE', state: target === 'offen' ? 'OPEN' : 'CLOSED', value: target === 'offen' ? 1 : 0 });
      dbin('Antrieb fährt', false); dbin(target === 'offen' ? 'Tor ganz offen' : 'Tor geschlossen', true);
    }, 6000);
  }
  function demoStop() {
    clearTimeout(D.doorT); D.door = 'teilweise offen';
    dset(E.status, { value: D.door, state: D.door }); dset(E.door, { current_operation: 'IDLE', state: 'OPEN', value: 0.5 }); dbin('Antrieb fährt', false);
  }
  function demoAct(id, action, p) {
    const o = get(id); if (!o) return;
    const moving = D.door === 'öffnet' || D.door === 'schliesst';
    if (id === E.doorBtn) { if (D.door === 'geschlossen') demoDoor('offen'); else if (moving) demoStop(); else demoDoor('geschlossen'); return; }
    if (id === E.door) { if (action === 'open') demoDoor('offen'); else if (action === 'close') demoDoor('geschlossen'); else if (moving) demoStop(); return; }
    if (o.domain === 'switch') { const v = action === 'toggle' ? !o.value : action === 'turn_on'; dset(id, { value: v, state: v ? 'ON' : 'OFF' }); return; }
    if (o.domain === 'number') { dset(id, { value: p.value, state: `${p.value} ${o.uom || ''}` }); return; }
    if (o.domain === 'select') { dset(id, { value: p.option, state: p.option }); return; }
    if (o.domain === 'light') {
      const on = action === 'toggle' ? o.state !== 'ON' : action === 'turn_on';
      const patch = { state: on ? 'ON' : 'OFF', value: on ? 'ON' : 'OFF' };
      if (p.brightness) patch.brightness = Number(p.brightness);
      if (p.r != null) patch.color = { r: +p.r, g: +p.g, b: +p.b };
      if (p.effect) patch.effect = p.effect;
      dset(id, patch); return;
    }
    if (o.domain === 'button') { toast(`Demo: „${o.name}“ gedrückt`); demoLog('I', 'button', `'${o.name}' Pressed.`); }
  }
  function demoPark() {
    if (D.parkT) return;
    if (D.door === 'geschlossen') demoDoor('offen');
    dbin('Präsenz', true); dbin('Bewegung', true);
    let r = 330;
    setTimeout(() => {
      D.parkT = setInterval(() => {
        r -= r > 120 ? 14 : r > 40 ? 7 : 3;
        dset(E.park, { value: Math.max(r, -2), state: Math.max(r, -2) + ' cm' });
        dset('sensor/Abstand Auto Rückwand', { value: Math.max(r, -2) + 60, state: (Math.max(r, -2) + 60) + ' cm' });
        if (r <= -2) {
          clearInterval(D.parkT);
          setTimeout(() => {
            dset(E.park, { value: null, state: 'NA' }); D.parkT = null;
            dbin('Auto in Garage', true); dbin('Bewegung', false);
          }, 3500);
        }
      }, 300);
    }, 1200);
  }
  function demoObstacle() {
    if (D.door === 'geschlossen') { toast('Demo: erst Tor öffnen, dann schliessen lassen'); return; }
    demoDoor('geschlossen');
    setTimeout(() => {
      dbin('Lichtschranke unterbrochen', true);
      dset(E.evGarage, { event_type: 'hindernis' }); dbin('Hindernis-Anzeige', true);
      demoLog('W', 'garage', 'HINDERNIS beim Schliessen (143 cm) -> Reaktion');
      const n = val('sensor/Hindernisse gesamt') + 1; dset('sensor/Hindernisse gesamt', { value: n, state: String(n) });
      demoDoor('offen');
      setTimeout(() => dbin('Lichtschranke unterbrochen', false), 1500);
      setTimeout(() => dbin('Hindernis-Anzeige', false), 10000);
    }, 2500);
  }
  function demoLog(l, tag, msg) { addLog(`[${l}][${tag}:123]: ${msg}`); }
  function buildDemoBar() {
    return h('div', { class: 'demobar' }, h('b', null, 'DEMO'),
      h('button', { onclick: demoPark }, 'Einparken'),
      h('button', { onclick: demoObstacle }, 'Hindernis'),
      h('button', { onclick: () => { const v = !get(E.fault).value; dbin('Laser Fehler', v); } }, 'Laser-Fehler'));
  }
  function demoRun() {
    demoEntities();
    setInterval(() => {
      const t = val(E.temp) + (Math.random() - 0.5) * 0.2;
      dset(E.temp, { value: t, state: t.toFixed(1) + ' °C' });
      const w = Math.round(-60 - Math.random() * 8); dset(E.rssi, { value: w, state: w + ' dBm' });
    }, 4000);
    const lines = [['D', 'ld2410', 'Target: still 0cm, moving 0cm'], ['D', 'sensor', "'Lichtschranke Distanz': Sending state 312 cm"], ['I', 'api', 'Accepted connection from Home Assistant'], ['D', 'sht4x', 'Temperature 8.4°C, Humidity 61%']];
    let i = 0; setInterval(() => { const x = lines[i++ % lines.length]; demoLog(x[0], x[1], x[2]); }, 2500);
    demoLog('I', 'app', 'Running through setup()...'); demoLog('I', 'wifi', 'Connected, IP 192.168.1.57');
  }


  // =====================================================================
  //  Aussehen (Farben wie auf dem Display: 0x101418 / 0x2A3440 / 0x3D6FA3)
  // =====================================================================
  const CSS = `
:root{--bg:#0b0f13;--card:#141a21;--line:#232c36;--txt:#e8edf2;--dim:#8b97a4;--acc:#3D6FA3;--acc2:#3d8bd9;--btn:#2A3440;
--ok:#2fbf71;--warn:#f2b83a;--bad:#ff5a52;color-scheme:dark}
*{box-sizing:border-box}
[hidden]{display:none!important}
.simbar{display:block;width:100%;border:0;padding:10px 14px;background:#f2b83a;color:#1a1300;font-weight:700;text-align:center}
.val.good{color:var(--ok)}.val.upd{color:var(--warn)}
.parts{padding:6px 0 4px}.part{display:flex;align-items:center;gap:10px;padding:5px 0}
.part i{width:10px;height:10px;border-radius:50%;background:var(--bad);flex:none}.part span{flex:1}.part b{font-weight:400;color:var(--dim)}
.part.ok i{background:var(--ok)}.part.opt i{background:var(--line)}.part.no b{color:var(--bad)}
.filein{display:none}.park-bar.fwbar{position:static;margin:10px 0 4px;background:var(--line)}.fwbar i{background:var(--acc2)}
.offer{display:flex;gap:10px;align-items:center;justify-content:space-between;padding:10px 0;color:var(--warn)}
html,body{margin:0;background:var(--bg);color:var(--txt)}
body{font:16px/1.4 system-ui,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;-webkit-tap-highlight-color:transparent;-webkit-text-size-adjust:100%}
esp-app{display:none}
button,input,select{font:inherit;color:inherit}
button{cursor:pointer}
.app{max-width:1120px;margin:0 auto;padding:0 14px calc(28px + env(safe-area-inset-bottom))}
body.demo .app{padding-bottom:96px}
.ic{display:inline-flex;flex:none}.ic svg{width:1.15em;height:1.15em}
/* Kopfzeile */
.top{position:sticky;top:0;z-index:5;display:flex;align-items:center;gap:10px;padding:calc(10px + env(safe-area-inset-top)) 2px 10px;
background:linear-gradient(var(--bg) 75%,rgba(11,15,19,0))}
.brand{display:flex;align-items:center;gap:8px;font-weight:700;font-size:19px;letter-spacing:.01em}
.brand-ic{color:var(--acc2)}
.tabs{margin-left:auto;display:flex;background:var(--card);border:1px solid var(--line);border-radius:999px;padding:3px}
.tabs a{display:flex;align-items:center;gap:7px;padding:6px 14px;border-radius:999px;color:var(--dim);text-decoration:none;font-weight:600;font-size:14px}
.tabs a .ic{display:none}
.tabs a.active{background:var(--btn);color:var(--txt)}
@media (max-width:640px){
 .tabs{position:fixed;left:0;right:0;bottom:0;z-index:12;margin:0;border-radius:0;border:0;border-top:1px solid var(--line);
  background:rgba(14,19,24,.96);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);padding:6px 6px calc(6px + env(safe-area-inset-bottom))}
 .tabs a{flex:1;flex-direction:column;gap:3px;padding:6px 0 4px;border-radius:12px;font-size:11.5px;font-weight:600}
 .tabs a .ic{display:inline-flex}.tabs a .ic svg{width:24px;height:24px}
 .tabs a.active{background:none;color:#9cd3ff}
 .wake{margin-left:auto}
 .app{padding-bottom:calc(84px + env(safe-area-inset-bottom))}
 body.demo .app{padding-bottom:calc(150px + env(safe-area-inset-bottom))}
}
.wake{width:36px;height:36px;border-radius:50%;border:1px solid var(--line);background:var(--card);color:var(--dim);display:grid;place-items:center;padding:0}
.wake.on{color:#ffd27a;background:#3a3020;border-color:#5a4a28}
.conn{display:flex;align-items:center;gap:6px;font-size:12px;color:var(--dim)}
.conn i{width:9px;height:9px;border-radius:50%;background:var(--warn);animation:pulse 1.2s infinite}
.conn[data-s=ok] i{background:var(--ok);animation:none;box-shadow:0 0 8px rgba(47,191,113,.6)}
.conn[data-s=bad] i{background:var(--bad);animation:none}
@media (max-width:520px){.conn span{display:none}}
@media (max-width:350px){.brand span:last-child{display:none}}
@keyframes pulse{50%{opacity:.35}}
/* Display-Spiegel */
.screen{width:100%;background:#101418;border:1px solid #222b35;border-radius:28px;padding:22px 20px 18px;display:flex;flex-direction:column;
min-height:min(calc(100svh - 84px),760px);max-width:460px;margin:4px auto 0;
box-shadow:0 24px 60px rgba(0,0,0,.5),inset 0 1px 0 rgba(255,255,255,.04)}
.scr-head{display:flex;flex-direction:column;align-items:center;gap:14px;margin-top:22px}
.scr-title{font-weight:700;font-size:clamp(30px,9vw,40px);color:#fff;text-align:center;line-height:1.1}
.screen[data-door=opening] .scr-title,.screen[data-door=closing] .scr-title{color:#ffcf5c;animation:pulse 1.4s infinite}
.door-pic{width:84px;height:62px;border:3px solid #4a5563;border-bottom:0;border-radius:10px 10px 0 0;position:relative;overflow:hidden;background:#07090c}
.door-panel{position:absolute;left:0;right:0;top:0;height:100%;background:repeating-linear-gradient(#5d6b7a 0 10px,#3f4a56 10px 12px);transition:height 1s ease}
.screen[data-door=open] .door-panel{height:8%}
.screen[data-door=half] .door-panel{height:50%}
.screen[data-door=opening] .door-panel{height:10%;transition:height 9s linear}
.screen[data-door=closing] .door-panel{height:100%;transition:height 9s linear}
.screen[data-door=open] .door-pic{box-shadow:0 0 0 2px rgba(242,184,58,.25)}
.kv{display:inline-flex;align-items:center;gap:8px}.kv .ic{color:#6c7a89}
.scr-row{display:flex;justify-content:space-between;margin-top:0;font-size:clamp(23px,6.5vw,28px);color:#ddd;font-variant-numeric:tabular-nums}
.scr-lines{display:flex;flex-direction:column;gap:12px;margin-top:20px;font-size:clamp(19px,5.4vw,23px);color:#aaa}
.scr-lines .warn{color:var(--warn)}
.scr-fault{color:#ff4040;font-weight:700;font-size:22px;margin-top:14px}
.scr-fault:empty{display:none}
.scr-spacer{flex:1;min-height:20px}
.big-btn{width:100%;border:0;border-radius:18px;background:var(--btn);color:#fff;margin-top:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;
box-shadow:inset 0 1px 0 rgba(255,255,255,.07),0 4px 0 #19202a;transition:transform .08s,background .15s,box-shadow .08s;user-select:none;-webkit-user-select:none;touch-action:manipulation}
.big-btn:active{background:var(--acc);transform:translateY(3px);box-shadow:inset 0 1px 0 rgba(255,255,255,.1),0 1px 0 #19202a}
.door-btn{height:76px}.door-btn .bb-main{font-weight:600;font-size:26px;line-height:1}
.door-btn small{font-size:14px;color:#9fb0c2;margin-top:6px;font-weight:500;letter-spacing:.03em}
.light-btn{height:76px;flex-direction:row;gap:12px;font-size:26px;font-weight:600}
.light-btn .bulb{color:#6c7a89}.light-btn .bulb svg{width:30px;height:30px}
.light-btn.on .bulb{color:#ffd27a;filter:drop-shadow(0 0 10px rgba(255,184,77,.8))}
/* Einstellungen */
.sec{font-size:13px;font-weight:600;text-transform:uppercase;letter-spacing:.12em;color:var(--dim);margin:30px 4px 12px}
.grid{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));align-items:start}
@media (min-width:980px){
 #page-home .screen{min-height:680px;margin-top:8px}
}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:4px 16px 6px}
.card h3{display:flex;align-items:center;gap:9px;font-size:15px;font-weight:650;margin:12px 0 8px;color:#d4dde6}
.card h3 .ic{color:var(--acc2)}.card h3 .grow{flex:1}
.card-body{display:flex;flex-direction:column}
.slot{border-top:1px solid var(--line)}.slot:empty{display:none}
.row{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:11px 0;min-height:30px}
.lbl{flex:1 1 40%;font-size:15px;min-width:0}.lbl small{display:block;color:var(--dim);font-size:12.5px;margin-top:2px;line-height:1.3}
.val{flex:0 1 auto;min-width:0;overflow-wrap:anywhere;color:#dfe6ee;font-variant-numeric:tabular-nums;text-align:right;font-size:15px}
.val.on{color:#9cd3ff}.val.bad{color:var(--bad);font-weight:700}
.val a{color:#8fc1f2;text-decoration:none}
.row.wide{flex-direction:column;align-items:stretch;gap:6px}
.row.wide .val{text-align:left;white-space:pre-line;color:var(--dim);font-size:13px;line-height:1.5;word-break:break-word}
.rssi::before{content:"";display:inline-block;width:18px;height:12px;margin-right:8px;vertical-align:-1px;
background:linear-gradient(90deg,currentColor 0 3px,transparent 3px 5px,currentColor 5px 8px,transparent 8px 10px,currentColor 10px 13px,transparent 13px 15px,currentColor 15px 18px);
-webkit-mask:linear-gradient(to top left,#000 50%,transparent 50%);mask:linear-gradient(to top left,#000 50%,transparent 50%);opacity:.9}
.rssi[data-bars="1"]{color:var(--bad)}.rssi[data-bars="2"]{color:var(--warn)}.rssi[data-bars="3"],.rssi[data-bars="4"]{color:var(--ok)}
/* Schalter */
.tgl{position:relative;width:50px;height:30px;flex:none}
.tgl input{position:absolute;inset:0;margin:0;opacity:0;z-index:1;cursor:pointer}
.tgl i{position:absolute;inset:0;background:#36414d;border-radius:999px;transition:background .2s}
.tgl i::after{content:"";position:absolute;left:3px;top:3px;width:24px;height:24px;border-radius:50%;background:#fff;transition:transform .2s;box-shadow:0 1px 3px rgba(0,0,0,.4)}
.tgl input:checked+i{background:var(--acc2)}.tgl input:checked+i::after{transform:translateX(20px)}
.tgl input:focus-visible+i{outline:2px solid #9cd3ff;outline-offset:2px}
/* Zahlen */
.num .row{padding-bottom:4px}
.num-ctl{display:flex;align-items:center;gap:10px;padding:2px 0 13px}
.step{width:36px;height:36px;border-radius:50%;border:0;background:var(--btn);font-size:20px;line-height:1;flex:none;touch-action:manipulation}
.step:active{background:var(--acc)}
input[type=range]{-webkit-appearance:none;appearance:none;flex:1;width:100%;height:6px;border-radius:99px;background:#2a3440;outline:none;margin:10px 0}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:24px;height:24px;border-radius:50%;background:#fff;border:4px solid var(--acc2);box-shadow:0 1px 4px rgba(0,0,0,.5)}
input[type=range]::-moz-range-thumb{width:16px;height:16px;border-radius:50%;background:#fff;border:4px solid var(--acc2)}
input[type=range]::-moz-range-progress{background:var(--acc2);height:6px;border-radius:99px}
/* Auswahl, Tasten */
.sel{padding:11px 0}
select{width:100%;margin-top:8px;background:#0f141a url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%238b97a4' stroke-width='2'/%3E%3C/svg%3E") no-repeat right 14px center;
border:1px solid var(--line);border-radius:12px;padding:10px 36px 10px 12px;font-size:15px;-webkit-appearance:none;appearance:none}
.btn{background:var(--btn);border:0;border-radius:12px;padding:9px 16px;font-weight:600;font-size:14px;touch-action:manipulation;transition:background .15s}
.btn:active{background:var(--acc)}
.btn.danger{color:#ffb3ad}.btn.armed{background:#9b2019;color:#fff}
.cover-btns{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;padding:0 0 13px}
.cover-btns .btn{padding:12px 0;font-size:15px}
.btn.g{background:#1d4a32}.btn.r{background:#5a2020}.btn.b{background:#1e3557}
/* Licht */
.linkish{background:none;border:0;padding:0;text-align:left;display:flex;align-items:center;gap:10px}
.swatch{width:14px;height:14px;border-radius:50%;border:2px solid #4a5563;flex:none}
.swatch:not(.off){border-color:rgba(255,255,255,.35);box-shadow:0 0 8px currentColor}
.chev{color:var(--dim);transition:transform .2s;font-size:20px;line-height:1;margin-left:2px}
.light-head.open .chev{transform:rotate(90deg)}
.light-more{padding:0 0 12px}
.light-more .sub{display:flex;justify-content:space-between;align-items:center;padding:8px 0 2px}
.light-more select{margin-top:0;width:60%}
input[type=color]{width:56px;height:34px;border:1px solid var(--line);border-radius:10px;background:#0f141a;padding:3px}
/* Ereignisse */
.ev{padding:11px 0}
.evlist{list-style:none;margin:6px 0 0;padding:0}
.evlist li{font-size:13.5px;padding:4px 0;display:flex;gap:10px;color:#cdd6df}
.evlist time{color:var(--dim);font-variant-numeric:tabular-nums;flex:none}
.evlist li.bad{color:#ff9a93}.evlist li.dim{color:var(--dim)}
/* Log */
.log-card{margin-top:14px}
.log{background:#070a0d;border-radius:12px;padding:10px 12px;height:340px;overflow:auto;margin:0 0 10px;
font:12px/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;white-space:pre-wrap;word-break:break-word}
.l-E{color:#ff6b6b}.l-W{color:#f2c94c}.l-I{color:#7ee2a8}.l-C{color:#7ee2a8}.l-D{color:#8fb8e6}.l-V,.l-VV{color:#b39ddb}
.icon-btn{width:32px;height:32px;border:0;border-radius:10px;background:var(--btn);display:inline-grid;place-items:center;margin-left:6px;padding:0}
/* Vollbild: Einparken / Hindernis */
.overlay{position:fixed;inset:0;z-index:20;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center;
padding:env(safe-area-inset-top) 16px env(safe-area-inset-bottom);user-select:none;-webkit-user-select:none}
.park{background:#0A6B2A;transition:background .25s}
.park[data-c=y]{background:#B08A00}.park[data-c=r]{background:#B00000}
.park.stop{animation:flash .45s infinite alternate}
@keyframes flash{to{background:#4a0000}}
.park-title{position:absolute;top:calc(26px + env(safe-area-inset-top));font-weight:700;font-size:clamp(28px,7vw,46px)}
.park-num{font-weight:800;font-size:clamp(130px,44vw,320px);line-height:.95;letter-spacing:-.04em;font-variant-numeric:tabular-nums}
.park.stop .park-num{font-size:clamp(100px,30vw,260px);letter-spacing:.02em}
.park-unit{font-weight:700;font-size:clamp(30px,8vw,52px);opacity:.92;margin-top:6px}
.park-bar{position:absolute;left:8%;right:8%;bottom:calc(44px + env(safe-area-inset-bottom));height:14px;background:rgba(0,0,0,.25);border-radius:99px;overflow:hidden}
.park-bar i{display:block;height:100%;width:0;background:#fff;border-radius:99px;transition:width .3s}
.ov-close{position:absolute;top:calc(18px + env(safe-area-inset-top));right:16px;width:46px;height:46px;border-radius:50%;border:0;background:rgba(0,0,0,.25);color:#fff;display:grid;place-items:center;padding:0}
.ov-close svg{width:24px;height:24px}
.obst{background:#B00000;animation:obst 1s infinite alternate}
@keyframes obst{to{background:#7a0000}}
.obst-mark{font-weight:800;font-size:clamp(150px,46vw,300px);line-height:1}
.obst-title{font-weight:800;font-size:clamp(36px,10vw,64px);letter-spacing:.06em}
.obst-sub{font-size:22px;opacity:.92;margin-top:10px}
/* Hinweis, Demo, Video */
.toast{position:fixed;left:50%;bottom:calc(22px + env(safe-area-inset-bottom));transform:translate(-50%,30px);opacity:0;pointer-events:none;z-index:30;
background:#24303c;padding:12px 18px;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.5);font-size:14px;max-width:90vw;transition:transform .25s,opacity .25s}
.toast.show{transform:translate(-50%,0);opacity:1}.toast.bad{background:#6a2220}
body.demo .toast{bottom:calc(84px + env(safe-area-inset-bottom))}
.demobar{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(14px + env(safe-area-inset-bottom));z-index:15;display:flex;gap:6px;align-items:center;
background:rgba(20,26,33,.94);border:1px solid var(--line);border-radius:999px;padding:6px;box-shadow:0 10px 30px rgba(0,0,0,.5);white-space:nowrap}
.demobar b{font-size:11px;color:#ffcf5c;letter-spacing:.12em;padding:0 6px 0 8px}
.demobar button{background:var(--btn);border:0;border-radius:999px;padding:8px 12px;font-size:13px}
.nosleep{position:fixed;left:0;bottom:0;width:1px;height:1px;opacity:.01;pointer-events:none}
@media (max-width:640px){
 .screen{min-height:min(calc(100svh - 148px),760px)}
 body.demo .screen{min-height:min(calc(100svh - 214px),760px)}
 .toast{bottom:calc(86px + env(safe-area-inset-bottom))}
 body.demo .toast{bottom:calc(140px + env(safe-area-inset-bottom))}
 .demobar{bottom:calc(78px + env(safe-area-inset-bottom))}
}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
`;

  // ---------------------------------------------------------------------
  //  Start
  // ---------------------------------------------------------------------
  headSetup();
  build();
  restoreWake();
  if (DEMO) demoRun(); else connect();

})();
