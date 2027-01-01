// check_js.mjs - the web page's model must say what the Python reference says.
//   node tools/check_js.mjs tech|games        (after make test, which writes build/expect_*.txt)
import { readFileSync } from "fs";
const root = new URL("..", import.meta.url), kb = process.argv[2];
const { Cortland } = await import(new URL("docs/cortland.js", root));
const ab = f => { const b = readFileSync(new URL(`docs/model/${kb}/${f}`, root)); return b.buffer.slice(b.byteOffset, b.byteOffset + b.length); };
const c = new Cortland(ab("data0.bin"), ab("blob.bin"));
c.greedy = true;
const lines = readFileSync(new URL(`build/expect_${kb}.txt`, root), "utf8").split("\n").filter(Boolean);
let ok = 0;
for (const line of lines) {
  const [msg, want] = line.split("\t");
  let s = "";
  for (const p of c.reply(msg)) s += (p.space ? " " : "") + p.text;
  if (s === want) ok++; else console.log("DIFFERENT", msg, "|", s, "|", want);
}
console.log(`${kb}: ${ok} of ${lines.length} replies identical in JavaScript`);
process.exit(ok === lines.length ? 0 : 1);
