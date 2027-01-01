// cortland.js - the Apple IIgs model, run in the browser.
//
// This reads the same two files the IIgs loads from disk (model/data0.bin and
// model/blob.bin) and does the same integer arithmetic as src/cortland.s, so
// the replies are the ones the real machine gives.  See tools/infer.py for the
// Python twin of this file.

const HDR = 0x4000, GUMBEL = 0x4500, BQ = 0x4700;
const T_COPY = 1, T_NAME = 2, T_NEW = 3, NSPECIAL = 4, MAXLINE = 76, MAXREPLY = 48;

const rotl5 = h => ((h << 5) | (h >>> 11)) & 0xFFFF;
const fin = h => { h = (h + (h << 3)) & 0xFFFF; return (h ^ (h >>> 8)) & 0x3FF; };

export class Cortland {
  constructor(d0buf, blobbuf) {
    const d0 = new DataView(d0buf), blob = new Uint8Array(blobbuf);
    this.blob = blob;
    const u16 = off => d0.getUint16(off, true), u32 = off => d0.getUint32(off, true);
    this.nOut = u16(0x0A); this.nVocab = u16(0x0C);
    this.eqOff = u32(0x10) - 0x20000; this.embOff = u32(0x14) - 0x20000;
    this.hq = u16(0x18) / 2; this.eqRow = (u16(0x1A) >> 8 ? 3 : 1) << (u16(0x1A) & 255); this.sq = u16(0x1C);
    this.nctx = u16(0x1E); this.demb = u16(0x20) / 2; this.embRow = u16(0x22); this.npos = u16(0x24);
    this.bq = []; for (let i = 0; i < this.hq; i++) this.bq.push(d0.getInt16(BQ - HDR + 2 * i, true));
    this.gumbel = []; for (let i = 0; i < 256; i++) this.gumbel.push(d0.getInt16(GUMBEL - HDR + 2 * i, true));
    this.words = []; this.lookup = new Map();
    const nBoth = this.nBoth = d0.getUint16(0x70, true); this.nGap = d0.getUint16(0x72, true);
    this.feat = [0, 1, 2, 3, 4, 5].map(k => d0.getUint16(0x34 + 2 * k, true));
    const bytes = new Uint8Array(blobbuf);            // the vocabulary is in bank 2, with the weights
    const voc = d0.getUint32(0x30, true) - 0x20000;
    for (let i = 0; i < this.nVocab; i++) {
      const a = bytes[voc + 2 * i] | (bytes[voc + 2 * i + 1] << 8);
      const w = String.fromCharCode(...bytes.subarray(a + 1, a + 1 + bytes[a]));
      this.words.push(w);
      const key = w.toLowerCase().replaceAll("'", "");
      if (i >= NSPECIAL && !(i >= nBoth && i < this.nOut) && !this.lookup.has(key)) this.lookup.set(key, i);
    }
    const dense = u16(6) * 512;          // the dense rows follow the part the IIgs keeps in memory
    this.layers = [];
    for (let l = 0; l < 3; l++) {
      const h = 0x40 + 16 * l;
      const nin = u16(h), nout = u16(h + 2), shift = u16(h + 8), rb = u16(h + 14);
      let off = u32(h + 10) - 0x20000;
      const w = new Int8Array(nin * nout), bias = new Int16Array(nout);
      for (let n = 0; n < nout; n++) {
        if ((off - dense) % 0x4000 + rb > 0x4000) off += 0x4000 - (off - dense) % 0x4000;   // a row never crosses a chunk
        bias[n] = blob[off] | (blob[off + 1] << 8);
        for (let j = 0; j < nin; j++) {
          const nib = (blob[off + 2 + (j >> 1)] >> (4 * (j & 1))) & 15;
          w[n * nin + j] = (nib & 8) ? -(nib & 7) : nib;
        }
        off += rb;
      }
      this.layers.push({ nin, nout, shift: shift === 0xFFFF ? null : shift, w, bias });
    }
    this.name = null; this.prev = []; this.greedy = false;
    this.stats = { adds: 0 };
  }

  static async load(base = "model/") {
    const [a, b] = await Promise.all(["data0.bin", "blob.bin"].map(f => fetch(base + f).then(r => {
      if (!r.ok) throw new Error(f + ": " + r.status);
      return r.arrayBuffer();
    })));
    return new Cortland(a, b);
  }

  // typed text -> words: lower case, apostrophes dropped, ? and + kept as words
  normWords(text) {
    const out = []; let cur = "";
    for (const ch of text.toLowerCase()) {
      if (ch === "'") continue;
      if (/[a-z0-9]/.test(ch)) { cur += ch; continue; }
      if (cur) { out.push(cur); cur = ""; }
      if (ch === "?" || ch === "+") out.push(ch);
    }
    if (cur) out.push(cur);
    return out;
  }

  emb(tok) {
    const o = this.embOff + tok * this.embRow, e = [];
    for (let k = 0; k < this.embRow; k++) e.push(this.blob[o + k] & 15, this.blob[o + k] >> 4);
    return e;
  }

  // the message summary: add up one row of 4-bit numbers per feature
  encode(text) {
    const words = this.normWords(text.slice(0, MAXLINE));
    const ids = words.map(w => this.lookup.has(w) ? this.lookup.get(w) : T_COPY);
    const [F_PAIR, F_TRI, F_HIST, F_OOV, F_MEM, F_PREV] = this.feat;      // feature numbers, from the model file
    const feats = ids.filter(i => i !== T_COPY).map(i => i < this.nBoth ? i : i - this.nGap);
    const seq = [0, ...ids, 0];
    for (let k = 0; k + 1 < seq.length; k++) feats.push(F_PAIR + fin(rotl5(seq[k]) ^ seq[k + 1]));
    const s = " " + words.map(w => w + " ").join("");
    for (let j = 0; j + 2 < s.length; j++)
      feats.push(F_TRI + fin(rotl5(rotl5(s.charCodeAt(j)) ^ s.charCodeAt(j + 1)) ^ s.charCodeAt(j + 2)));
    const oov = words.filter((w, k) => ids[k] === T_COPY);
    this.oov = oov.length ? oov[oov.length - 1].slice(0, 20) : null;
    const real = words.filter(w => w !== "?" && w !== "+");
    this.last = real.length ? real[real.length - 1].slice(0, 20) : null;
    if (this.oov) feats.push(F_OOV);
    if (this.name) feats.push(F_MEM);
    if (this.prev.length) { feats.push(F_PREV); for (const t of this.prev) feats.push(F_HIST + (t & 63)); }
    const acc = this.bq.slice();
    for (const f of feats) {
      const o = this.eqOff + f * this.eqRow;
      for (let k = 0; k < this.eqRow; k++) {
        const b = this.blob[o + k], lo = b & 15, hi = b >> 4;
        acc[2 * k] += lo >= 8 ? lo - 16 : lo;
        acc[2 * k + 1] += hi >= 8 ? hi - 16 : hi;
      }
    }
    this.lastFeatures = feats.length;
    return acc.map(a => a < 0 ? 0 : Math.min(a >> this.sq, 15));
  }

  dense(x, l) {
    const { nin, nout, shift, w, bias } = this.layers[l], out = new Array(nout);
    for (let n = 0; n < nout; n++) {
      let v = bias[n];
      const base = n * nin;
      for (let j = 0; j < nin; j++) v += w[base + j] * x[j];
      out[n] = shift === null ? v : (v < 0 ? 0 : Math.min(v >> shift, 15));
    }
    return out;
  }

  // yields the pieces of the reply as the IIgs prints them: {text, glue} where glue
  // says whether a space goes in front
  *reply(text) {
    const q = this.encode(text);
    let ctx = []; for (let k = 0; k < this.nctx; k++) ctx.push(this.emb(0));
    const toks = []; let start = true, first = true;
    for (let t = 0; t < MAXREPLY; t++) {
      const x = q.concat(...ctx);
      for (let i = 0; i < this.npos; i++) x.push(i < t ? 15 : 0);
      const logits = this.dense(this.dense(this.dense(x, 0), 1), 2);
      let best = 0, bestv = -Infinity;
      for (let i = 0; i < this.nOut; i++) {
        const v = logits[i] + (this.greedy ? 0 : this.gumbel[Math.floor(Math.random() * 256)]);
        if (v > bestv) { bestv = v; best = i; }
      }
      if (best === 0) break;
      toks.push(best);
      let w;
      const cap = s => s.charAt(0).toUpperCase() + s.slice(1);
      if (best === T_NAME || best === T_NEW) {
        if (best === T_NEW) this.name = this.oov || this.last || this.name;
        w = cap(this.name || "friend");
      }
      else if (best === T_COPY) w = cap(this.oov || "that");
      else w = this.words[best];
      if (best >= NSPECIAL && best < NSPECIAL + 4) {
        if (w !== ",") start = true;
        yield { text: w, space: false };
      } else {
        if (start && /^[a-z]/.test(w)) w = cap(w);
        start = false;
        yield { text: w, space: !first };
      }
      first = false;
      ctx = [this.emb(best), ...ctx.slice(0, -1)];
    }
    this.prev = toks;
  }
}
