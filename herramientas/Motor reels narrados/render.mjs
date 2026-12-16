// Motor de reels narrados — render por cuadros.
// uso (desde cualquier carpeta):
//   node render.mjs "<proyecto>" sheet 1,5,9    -> <proyecto>\frames\t0001.00.jpg ... (cuadros sueltos para revisar)
//   node render.mjs "<proyecto>" all            -> <proyecto>\renders\sin_audio.mp4
// <proyecto> tiene stage.html (lo arma build.py). Chrome: el del sistema o la variable CHROME_PATH.
import fs from "fs"; import path from "path"; import { fileURLToPath, pathToFileURL } from "url"; import { createRequire } from "module"; import { spawn } from "child_process";
const AQUI = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(path.join(AQUI, "..", "package.json"));
const puppeteer = require("puppeteer-core");
const CHROME = [process.env.CHROME_PATH, "C:/Program Files/Google/Chrome/Application/chrome.exe", path.join(process.env.LOCALAPPDATA || "", "Google/Chrome/Application/chrome.exe"),
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome"].find(f => f && fs.existsSync(f));
if (!CHROME) throw new Error("No encuentro Google Chrome: instalalo o poné su ruta en CHROME_PATH.");
const ROOT = path.resolve(process.argv[2] || ".");
const mode = process.argv[3] || "sheet";
const browser = await puppeteer.launch({ executablePath: CHROME, headless: true, protocolTimeout: 300000, args: ["--allow-file-access-from-files"] });
const p = await browser.newPage(); await p.setViewport({ width: 1080, height: 1920 });
p.on("pageerror", (e) => console.log("[pageerror]", e.message));
await p.goto(pathToFileURL(path.join(ROOT, "stage.html")).href, { waitUntil: "networkidle0" }); await p.evaluate(() => window.ready.then(() => true));
const NF = Math.round((await p.evaluate(() => window.TOTAL)) * 30);
// window.frame puede ser async (modo 3D): se espera siempre
const grab = (f) => p.evaluate(async (f) => { await window.frame(f); return document.getElementById("c").toDataURL("image/jpeg", 0.92).slice(23); }, f);
if (mode === "sheet") {
  const out = path.join(ROOT, "frames"); fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
  for (const t of process.argv[4].split(",").map(Number)) fs.writeFileSync(path.join(out, `t${t.toFixed(2).padStart(7, "0")}.jpg`), Buffer.from(await grab(Math.round(t * 30)), "base64"));
} else {
  fs.mkdirSync(path.join(ROOT, "renders"), { recursive: true });
  const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", path.join(ROOT, "renders", "sin_audio.mp4")], { stdio: ["pipe", "inherit", "inherit"] });
  for (let f = 0; f < NF; f++) { const b = Buffer.from(await grab(f), "base64"); if (!ff.stdin.write(b)) await new Promise((r) => ff.stdin.once("drain", r)); }
  ff.stdin.end(); await new Promise((r) => ff.on("close", r));
}
await browser.close(); console.log("listo", mode);
