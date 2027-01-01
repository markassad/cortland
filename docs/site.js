// site.js - the terminal at the top of the page, and the numbers in the text.
import { Cortland } from "./cortland.js";

const screen = document.getElementById("screen");
const crt = document.getElementById("crt");
const slow = document.getElementById("slow");
const MAXLINE = 76;
let model = null, line = "", busy = true;
const models = {};                       // tech and games: the two models on the disk
let which = "tech";
const NAMES = { tech: "Tech", games: "Games" };

// A hidden input keeps phone keyboards working.
const input = document.createElement("input");
input.className = "hidden-input";
input.autocapitalize = "off";
input.autocomplete = "off";
input.spellcheck = false;
input.setAttribute("aria-label", "Type a message for Cortland");
crt.appendChild(input);
crt.addEventListener("click", () => input.focus({ preventScroll: true }));

let text = "";
function render() {
  screen.textContent = text + (busy ? "" : "> " + line);
  if (!busy) {
    const c = document.createElement("span");
    c.className = "cursor";
    c.textContent = " ";
    screen.appendChild(c);
  }
  screen.scrollTop = screen.scrollHeight;
}
const print = s => { text += s; render(); };
const sleep = ms => new Promise(r => setTimeout(r, slow.checked ? ms : 0));

async function answer(msg) {
  busy = true;
  print("> " + msg + "\n");
  await sleep(350);                       // reading the line
  for (const piece of model.reply(msg)) {
    print((piece.space ? " " : "") + piece.text);
    if (piece.space || piece.text.length > 1) await sleep(300);   // about the speed of the IIgs
  }
  print("\n");
  busy = false;
  render();
}

// Tab, as on the IIgs: load the other model.  It keeps your name.
async function swap() {
  if (busy) return;
  busy = true;
  const to = which === "tech" ? "games" : "tech";
  print(`\nLoading Cortland ${NAMES[to]} `);
  try {
    if (!models[to]) models[to] = await Cortland.load(`model/${to}/`);
    models[to].name = model.name;
    model = models[to];
    which = to;
    print(`.... ok\nThis is Cortland ${NAMES[to]}. Tab switches back.\n`);
  } catch (err) {
    print("\nIt did not load (" + err.message + ").\n");
  }
  const b = document.getElementById("swap");
  if (b) b.textContent = "Switch to Cortland " + NAMES[which === "tech" ? "games" : "tech"];
  busy = false;
  render();
}
document.getElementById("swap")?.addEventListener("click", () => { swap(); input.focus({ preventScroll: true }); });

input.addEventListener("keydown", e => {
  if (e.key === "Tab") { e.preventDefault(); swap(); return; }
  if (busy) { e.preventDefault(); return; }
  if (e.key === "Enter") {
    e.preventDefault();
    const msg = line;
    line = ""; input.value = "";
    if (msg.trim()) answer(msg);
  }
});
input.addEventListener("input", () => {
  if (busy) { input.value = line; return; }
  line = input.value.replace(/[^\x20-\x7e]/g, "").slice(0, MAXLINE);
  input.value = line;
  render();
});

const fmt = n => n.toLocaleString("en-US");
function fill(stats) {
  const c = stats.cfg;
  const bank = b => "$" + b.toString(16).toUpperCase().padStart(2, "0");
  const v = {
    weights: fmt(stats.weights), vocab: fmt(stats.vocab), n_out: fmt(stats.n_out), features: fmt(stats.features),
    intents: fmt(stats.intents), dense_weights: fmt(stats.dense_weights), adds_per_word: fmt(stats.adds_per_word),
    code_kb: fmt(Math.round(stats.code_bytes / 1024)), disk_kb: fmt(Math.round(stats.disk_blocks / 2)),
    code_banks: bank(stats.code_bank) + "\u2013" + bank(stats.top_bank), top_bank: bank(stats.top_bank),
    HQ: c.HQ, DEMB: c.DEMB, H1: c.H1, H2: c.H2, nin: c.HQ + c.NCTX * c.DEMB + c.NPOS,
    w_enc: fmt(stats.features * c.HQ), w_emb: fmt(stats.n_out * c.DEMB),
  };
  for (const k of ["wps", "acc_clean", "acc_noisy", "tests"]) if (stats[k] !== undefined) v[k] = stats[k];
  for (const el of document.querySelectorAll("[data-stat]")) {
    const k = el.dataset.stat;
    if (v[k] !== undefined) el.textContent = v[k];
  }
  if (stats.boot) for (const el of document.querySelectorAll("[data-boot]")) {
    const b = stats.boot[el.dataset.boot];
    if (b !== undefined) el.textContent = b.toFixed(1);
  }
}

async function boot() {
  print("CORTLAND - a tiny language model for the Apple IIgs\n\nLoading weights  ");
  try {
    const statsP = fetch("model/tech/model.json").then(r => r.json()).then(s => { fill(s); return s; }).catch(() => null);
    model = models.tech = await Cortland.load("model/tech/");
    const stats = await statsP;
    print(".... ok\nBuilding network ............. ok\n");
    if (stats) print(`${fmt(stats.weights)} weights of 4 bits. ${fmt(stats.vocab)} words.\n`);
    print("\nThis is Cortland Tech. Type a message and press Return. Tab loads Cortland Games.\n");
    busy = false;
    render();
  } catch (err) {
    print("\n\nThe model files did not load (" + err.message + ").\n" +
          "Open this page through a web server, not as a file:\n  python3 -m http.server -d docs\n");
  }
}
boot();
