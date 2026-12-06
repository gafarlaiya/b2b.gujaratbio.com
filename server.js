// Zero-dependency static server: clean URLs, 301 redirects, 404 page, caching.
const http = require('http'), https = require('https'), crypto = require('crypto'), fs = require('fs'), path = require('path'), zlib = require('zlib');
const GZ = new Map();  // in-memory gzip cache
const ROOT = __dirname, PORT = process.env.PORT || 3000;
const MIME = {'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'application/javascript; charset=utf-8','.svg':'image/svg+xml','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg','.xml':'application/xml','.txt':'text/plain; charset=utf-8','.json':'application/json','.ico':'image/x-icon'};
const REDIRECTS = {
"/sugarcane": "/crops/sugarcane",
"/sugarcane1": "/crops/sugarcane",
"/sugarcane-farming": "/crops/sugarcane",
"/sugarcane-farming1": "/crops/sugarcane",
"/sugarcane-hindi": "/crops/sugarcane",
"/sugarcane-gujarati": "/crops/sugarcane",
"/sugarcane-cultivation-guide": "/crops/sugarcane",
"/sugarcane-special": "/crops/sugarcane",
"/immunity-sugarcane-special": "/crops/sugarcane",
"/best-fertilizer-for-sugarcane-farming": "/crops/sugarcane",
"/sugarcane-production-in-india-current-scenario-and-way-ahead": "/crops/sugarcane",
"/sugarcane-blog-gujarati": "/crops/sugarcane",
"/sugarcane-blog-english": "/crops/sugarcane",
"/potato": "/crops/potato",
"/potato-copy": "/crops/potato",
"/potato-hindi-lp": "/crops/potato",
"/potato-farming-solution": "/crops/potato",
"/potato-cultivation-guide": "/crops/potato",
"/best-fertilizer-for-potato-farming": "/crops/potato",
"/blog-maximizing-potato-tuber-production": "/crops/potato",
"/immunity-potato-special-organic-fertilizer-1l": "/crops/potato",
"/mango": "/crops/mango",
"/mango-special": "/crops/mango",
"/mango-fertilizer-schedule": "/crops/mango",
"/best-fertilizer-for-mango-farming": "/crops/mango",
"/immunity-mango-special-organic-fertilizer-1l": "/crops/mango",
"/immunity-mango-special-recovery-kit": "/crops/mango",
"/apple": "/crops/apple",
"/best-fertilizer-for-apple-farming-root-rot": "/crops/apple",
"/immunity-apple-special-organic-fertilizer-1l": "/crops/apple",
"/blog-rootrot-understanding-rootrot": "/crops/apple",
"/blog-rootrot-effects-on-farmers": "/crops/apple",
"/blog-rootrot-economical-effects": "/crops/apple",
"/banana-farming": "/crops/banana",
"/blog-banana-farming-poor-soil": "/crops/banana",
"/immunity-banana-special-organic-fertilizer": "/crops/banana",
"/coconut": "/crops/coconut",
"/best-fertilizer-for-coconut-farming": "/crops/coconut",
"/citrus": "/crops/citrus",
"/immunity-citrus-special-organic-fertilizer-1l": "/crops/citrus",
"/cotton": "/crops/cotton",
"/blog-post27-cotton-5-mistakes-hn": "/crops/cotton",
"/store": "/crop-specific-fertilizers",
"/groundnut": "/crop-specific-fertilizers",
"/cumin": "/crop-specific-fertilizers",
"/cumin-aa": "/crop-specific-fertilizers",
"/best-fertilizer-for-cumin-farming": "/crop-specific-fertilizers",
"/immunity-cumin-special-organic-fertilizer-1l": "/crop-specific-fertilizers",
"/onions": "/crop-specific-fertilizers",
"/onion-special": "/crop-specific-fertilizers",
"/onion-special-en-copy": "/crop-specific-fertilizers",
"/best-fertilizer-for-onion-farming": "/crop-specific-fertilizers",
"/immunity-onion-special-organic-fertilizer-1l": "/crop-specific-fertilizers",
"/chili": "/crop-specific-fertilizers",
"/chili-blog-english": "/crop-specific-fertilizers",
"/tea-special": "/crop-specific-fertilizers",
"/vegetable-special": "/crop-specific-fertilizers",
"/vegetables": "/crop-specific-fertilizers",
"/immunity-vegetable-special-organic-fertilizer-1l": "/crop-specific-fertilizers",
"/dhanya-specoal": "/crop-specific-fertilizers",
"/immunity-fruit-special-organic-fertilizer-1l": "/crop-specific-fertilizers",
"/gold": "/crop-specific-fertilizers",
"/immunity-gold-1l": "/crop-specific-fertilizers",
"/horticulture-crops": "/crop-specific-fertilizers",
"/agri-crops": "/crop-specific-fertilizers",
"/agriculture-organic-fertilizers": "/organic-fertilizer-manufacturer-india",
"/horticulture-organic-fertilizers": "/organic-fertilizer-manufacturer-india",
"/blog-post-importance-of-composting": "/organic-fertilizer-manufacturer-india",
"/blog-composting-non-negotiable": "/organic-fertilizer-manufacturer-india",
"/blog-organic-farming-and-yields": "/organic-fertilizer-manufacturer-india",
"/granules": "/zyme-granules-manufacturer",
"/immunity-granules": "/zyme-granules-manufacturer",
"/immunity-granules-8-kg-bag": "/zyme-granules-manufacturer",
"/soil-detox": "/field-solutions",
"/nutrients-locked-in-soil": "/field-solutions",
"/is-your-fertilizer-a-waste-of-money": "/field-solutions",
"/blog-role-of-soil": "/field-solutions",
"/calculator": "/field-solutions",
"/fertilizer-dosage-calculator": "/field-solutions",
"/bog-n-p-k": "/resources/biostimulant-vs-fertilizer-vs-biofertilizer",
"/blog-bio-stimulants-potential": "/resources/what-is-a-biostimulant",
"/blog-post-bio-stimulants-reducing-dead-zones": "/resources/what-is-a-biostimulant",
"/blog-top-10-biofertilizer-manufacturers-of-india": "/biofertilisers-manufacturer-india",
"/bio-stimulants-manufacturer-in-india": "/biostimulants-manufacturer-india",
"/product": "/products",
"/products-list": "/products",
"/bio-stimulants-products": "/products",
"/bio-stimulants": "/products",
"/order": "/products",
"/order-place": "/products",
"/bio-stimulants-wholesale": "/bulk-supply",
"/dealer": "/become-a-distributor",
"/chili-contact": "/contact",
"/quote1": "/contact",
"/chili-thank-you": "/contact",
"/terms-and-conditions": "/contact",
"/shipping-policy": "/contact",
"/testimonials": "/about",
"/testimonials-1": "/about",
"/gallery": "/about",
"/downloads": "/about",
"/employees": "/about",
"/page": "/",
"/page12": "/",
"/111": "/",
"/mlp": "/",
"/classic-cap-hpeszv": "/",
"/deletion": "/",
"/services": "/",
"/services1": "/",
"/services2": "/",
"/services3": "/",
"/landing1": "/",
"/landing2": "/",
"/landing3": "/",
"/blog-post": "/"
};
function redirectFor(p) {
  if (REDIRECTS[p]) return REDIRECTS[p];
  const lang = p.match(/^\/(gu|hi)(\/.*)?$/);           // old Gujarati/Hindi copies
  if (lang) { const rest = lang[2] || '/'; return REDIRECTS[rest] || (/^\/blog-post/.test(rest) ? '/resources' : '/'); }
  if (/^\/blog-post\d*$/.test(p) || /^\/blog-/.test(p)) return '/resources';
  return null;
}
function send(res, code, file, extra, req) {
  fs.readFile(file, (e, buf) => {
    if (e) { res.writeHead(500); return res.end('Server error'); }
    const ext = path.extname(file);
    const h = Object.assign({'Content-Type': MIME[ext] || 'application/octet-stream', 'X-Content-Type-Options': 'nosniff', 'Vary': 'Accept-Encoding', 'Strict-Transport-Security': 'max-age=31536000', 'X-Frame-Options': 'SAMEORIGIN', 'Referrer-Policy': 'strict-origin-when-cross-origin', 'Permissions-Policy': 'camera=(), microphone=(), geolocation=()'}, extra || {});
    h['Cache-Control'] = ext === '.html' ? 'public, max-age=300' : (ext === '.css' || ext === '.js') ? 'public, max-age=31536000, immutable' : 'public, max-age=31536000, immutable';
    const textual = /^(\.html|\.css|\.js|\.svg|\.xml|\.txt|\.json)$/.test(ext);
    if (textual && req && /\bgzip\b/.test(req.headers['accept-encoding'] || '')) {
      let z = GZ.get(file);
      if (!z || z.len !== buf.length) { z = {len: buf.length, data: zlib.gzipSync(buf, {level: 9})}; GZ.set(file, z); }
      h['Content-Encoding'] = 'gzip'; res.writeHead(code, h); return res.end(z.data);
    }
    res.writeHead(code, h); res.end(buf);
  });
}

// Meta Conversions API: server-side copy of Contact (WhatsApp / call / email taps). Lead, QualifiedLead and Purchase come from the CRM.
// Needs env META_CAPI_TOKEN (never committed). Optional: META_PIXEL_ID, META_API_VERSION, META_TEST_EVENT_CODE.
const CAPI_PIXEL = process.env.META_PIXEL_ID || '1613149026827749', CAPI_VER = process.env.META_API_VERSION || 'v21.0';
const HITS = new Map();
const sha = v => crypto.createHash('sha256').update(String(v).trim().toLowerCase()).digest('hex');
function capiHandle(req, res) {
  const done = c => { res.writeHead(c, {'Cache-Control': 'no-store'}); res.end(); };
  const ip = String(req.headers['x-forwarded-for'] || req.socket.remoteAddress || '').split(',')[0].trim();
  const now = Date.now(), h = HITS.get(ip) || [0, now];
  if (now - h[1] > 60000) { h[0] = 0; h[1] = now; } h[0]++; HITS.set(ip, h);
  if (HITS.size > 5000) HITS.clear();
  if (h[0] > 30) return done(429);
  let body = '', big = false;
  req.on('data', c => { body += c; if (body.length > 4096) { big = true; req.destroy(); } });
  req.on('end', () => {
    if (big) return;
    done(204);                                    // always answer fast; the forward below is fire-and-forget
    const token = process.env.META_CAPI_TOKEN; if (!token) return;
    let d; try { d = JSON.parse(body); } catch (e) { return; }
    const ua = String(req.headers['user-agent'] || '');
    if (!d || d.event_name !== 'Contact' || !/^[\w.\-]{6,80}$/.test(d.event_id || '') || /bot|crawl|spider|headless|lighthouse/i.test(ua)) return;
    const ud = {client_ip_address: ip, client_user_agent: ua, country: [sha('in')]};
    if (/^fb\.\d\.\d+\.[\w.\-]+$/.test(d.fbp || '')) ud.fbp = d.fbp;
    if (/^fb\.\d\.\d+\.[\w.\-]+$/.test(d.fbc || '')) ud.fbc = d.fbc;
    if (/^[\w.\-]{4,80}$/.test(d.vid || '')) ud.external_id = [sha(d.vid)];
    const payload = {data: [{event_name: 'Contact', event_time: Math.floor(now / 1000), event_id: d.event_id, action_source: 'website',
      event_source_url: 'https://' + ((req.headers.host || 'b2b.gujaratbio.com').split(':')[0]) + String(d.path || '/').replace(/[^\w\-\/.%]/g, '').slice(0, 200), user_data: ud}]};
    if (/^(whatsapp|phone|email)$/.test(d.channel || '')) payload.data[0].custom_data = {contact_channel: d.channel};
    if (process.env.META_TEST_EVENT_CODE) payload.test_event_code = process.env.META_TEST_EVENT_CODE;
    const out = JSON.stringify(payload);
    const r = https.request({hostname: 'graph.facebook.com', path: `/${CAPI_VER}/${CAPI_PIXEL}/events?access_token=${encodeURIComponent(token)}`, method: 'POST', headers: {'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(out)}, timeout: 8000}, resp => {
      let t = ''; resp.on('data', c => t += c); resp.on('end', () => { if (resp.statusCode !== 200) console.log('capi error', resp.statusCode, t.slice(0, 300)); else if (process.env.META_TEST_EVENT_CODE) console.log('capi ok', t.slice(0, 200)); });
    });
    r.on('error', e => console.log('capi error', e.message)); r.on('timeout', () => r.destroy()); r.end(out);
  });
}
http.createServer((req, res) => {
  if (req.method === 'POST' && req.url.split('?')[0] === '/api/meta-event') return capiHandle(req, res);
  let p; try { p = decodeURIComponent(new URL(req.url, 'http://x').pathname); } catch (e) { res.writeHead(400); return res.end('Bad request'); }
  if (p.length > 1 && p.endsWith('/')) p = p.slice(0, -1);
  const to = redirectFor(p); if (to && to !== p) { res.writeHead(301, {Location: to}); return res.end(); }
  const full = path.normalize(path.join(ROOT, p));
  if (!full.startsWith(ROOT) || /(^|\/)\.|server\.js$|package\.json$|\.py$|\.md$|\.gs$|\.csv$|^\/content\/auto\/|^\/lead-system|^\/team(\/|$)/.test(p)) return send(res, 404, path.join(ROOT, '404.html'), null, req);
  fs.stat(full, (e, st) => {
    if (!e && st.isFile()) return send(res, 200, full, null, req);
    const idx = path.join(full, 'index.html');
    fs.stat(idx, (e2, st2) => (!e2 && st2.isFile()) ? send(res, 200, idx, null, req) : send(res, 404, path.join(ROOT, '404.html'), null, req));
  });
}).listen(PORT, () => console.log('Listening on ' + PORT));
