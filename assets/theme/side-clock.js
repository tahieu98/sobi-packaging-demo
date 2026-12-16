// Recheck the site-defined boundaries on open tabs and cached pages.
(() => {
  const data = document.getElementById('sobi-side-data');
  if (!data) return;
  const {events, default: fallback} = JSON.parse(data.textContent);
  let timer;
  function refresh() {
    clearTimeout(timer);
    const now = Date.now();
    const active = events.find(e => e.from * 1000 <= now && now < e.until * 1000);
    const url = active?.url || fallback;
    const image = url ? new URL(url, document.baseURI).href : '';
    document.body.style.setProperty('--sobi-side-art', image ? 'url(' + JSON.stringify(image) + ')' : 'none');
    const next = events.flatMap(e => [e.from, e.until]).find(t => t * 1000 > now);
    if (next) timer = setTimeout(refresh, Math.min(2147483000, next * 1000 - now + 50));
  }
  refresh();
  window.addEventListener('pageshow', refresh);
  document.addEventListener('visibilitychange', refresh);
})();
