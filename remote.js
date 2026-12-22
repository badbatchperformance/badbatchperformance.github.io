// TV remote: signed, encrypted commands from the phone page (/remote/) to the TVs through our own small relay.
// remote.json holds the relay address and the public key, so a TV can check a command but nobody can forge one.
window.BBRemote = (() => {
  const root = document.currentScript.src, MAX_MS = 4 * 60 * 60 * 1000, ALG = { name: 'ECDSA', hash: 'SHA-256' }, EC = { name: 'ECDSA', namedCurve: 'P-256' };
  const unb = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  const b64 = b => btoa(String.fromCharCode(...new Uint8Array(b)));
  const enc = s => new TextEncoder().encode(s), dec = b => new TextDecoder().decode(b);
  const aes = (k, use) => crypto.subtle.importKey('raw', unb(k), 'AES-GCM', false, [use]);
  const get = async u => { const r = await fetch(u, { cache: 'no-store' }); if (!r.ok) throw new Error(r.status); return r.json(); };
  let cfg = null;
  const config = async () => cfg = cfg || await get(new URL(`remote.json?v=${Date.now()}`, root));

  // Current genuine command for each TV: { 1: cmd, 2: cmd }. Throws if the relay can't be reached.
  async function read(demoKey) {
    const c = await config(), all = await get(c.url), out = {};
    const key = await aes(demoKey, 'decrypt'), pub = await crypto.subtle.importKey('jwk', c.pub, EC, false, ['verify']);
    for (const m of Object.values(all)) {
      try {
        if (!await crypto.subtle.verify(ALG, pub, unb(m.sig), enc([m.tv, m.at, m.iv, m.ct].join('.')))) continue;
        const cmd = JSON.parse(dec(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: unb(m.iv) }, key, unb(m.ct))));
        if (cmd.tv === m.tv && cmd.at === m.at && cmd.until - cmd.at <= MAX_MS) out[m.tv] = cmd;
      } catch (e) {}
    }
    return out;
  }

  async function send(s, cmd) {
    const priv = await crypto.subtle.importKey('jwk', { kty: 'EC', crv: 'P-256', x: s.x, y: s.y, d: s.d }, EC, false, ['sign']);
    const n = crypto.getRandomValues(new Uint8Array(12)), iv = b64(n);
    const ct = b64(await crypto.subtle.encrypt({ name: 'AES-GCM', iv: n }, await aes(s.k, 'encrypt'), enc(JSON.stringify(cmd))));
    const sig = b64(await crypto.subtle.sign(ALG, priv, enc([cmd.tv, cmd.at, iv, ct].join('.'))));
    const r = await fetch((await config()).url, { method: 'POST', body: JSON.stringify({ tv: cmd.tv, at: cmd.at, iv, ct, sig }) });
    if (!r.ok) throw new Error(r.status);
  }

  async function unlock(frag, pin) {
    const raw = unb(frag), base = await crypto.subtle.importKey('raw', enc(pin), 'PBKDF2', false, ['deriveKey']);
    const key = await crypto.subtle.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt: raw.slice(0, 16), iterations: 600000 }, base, { name: 'AES-GCM', length: 256 }, false, ['decrypt']);
    return JSON.parse(dec(await crypto.subtle.decrypt({ name: 'AES-GCM', iv: raw.slice(16, 28) }, key, raw.slice(28))));
  }
  return { read, send, unlock };
})();
