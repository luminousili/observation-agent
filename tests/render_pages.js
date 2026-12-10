// Test harness: runs dashboard/app.js against a stub DOM, follows every in-app link (#/...) from #/ and prints
// {"pages": {hash: html}, "foot": html}. Usage: node render_pages.js <dashboard dir>
const fs = require("fs"), path = require("path"), vm = require("vm");
const dir = process.argv[2];
const app = { innerHTML: "" }, foot = { innerHTML: "" }, listeners = {};
const win = { addEventListener: (n, f) => { listeners[n] = f; }, scrollTo() {} };
const ctx = vm.createContext({ window: win, location: { hash: "" }, setTimeout() {}, Date, console,
  document: { getElementById: (id) => (id === "app" ? app : id === "foot" ? foot : null) } });
ctx.window.window = win;
for (const f of ["data.js", "app.js"]) vm.runInContext(fs.readFileSync(path.join(dir, f), "utf8"), ctx, { filename: f });
const pages = {}, queue = ["#/"];
while (queue.length) {
  const h = queue.shift();
  if (h in pages) continue;
  ctx.location.hash = h;
  listeners.hashchange();
  pages[h] = app.innerHTML;
  for (const m of app.innerHTML.matchAll(/href="(#\/[^"]*)"/g)) queue.push(m[1].replace(/&amp;/g, "&"));
}
process.stdout.write(JSON.stringify({ pages, foot: foot.innerHTML }));
