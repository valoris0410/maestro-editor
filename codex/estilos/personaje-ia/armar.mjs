// Estilo "personaje IA" — arma el video completo de un proyecto con un solo comando.
// uso: node armar.mjs "<carpeta del proyecto>" [--prueba 1,4.5,9]   (prueba = solo esos segundos -> pruebas\hoja.jpg)
// La carpeta del proyecto tiene: proyecto.json, guion.txt, imagenes\ (las de Gemini). Todo lo demás lo genera este script:
// voz\voz.wav (Edge TTS) -> palabras.json (faster-whisper + reemplazos) -> cuadros\ (se BORRA en cada render) -> salida\<nombre>.mp4
import fs from "fs"; import path from "path"; import { execFileSync } from "child_process";
import { createRequire } from "module"; import { fileURLToPath, pathToFileURL } from "url";

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const KIT = path.resolve(AQUI, "..", "..");          // carpeta codex/
const REPO = path.resolve(KIT, "..");                 // raíz del repositorio maestro-editor
const require = createRequire(path.join(KIT, "package.json"));
const puppeteer = require("puppeteer-core");
const CHROME = [process.env.CHROME_PATH, "C:/Program Files/Google/Chrome/Application/chrome.exe", path.join(process.env.LOCALAPPDATA || "", "Google/Chrome/Application/chrome.exe"),
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/usr/bin/google-chrome"].find(f => f && fs.existsSync(f));
if (!CHROME) throw new Error("No encuentro Google Chrome. Instalalo o poné su ruta en la variable CHROME_PATH.");
const WHISPER_PY = process.env.WHISPER_PYTHON || [path.join(KIT, "herramientas/whisper/venv/Scripts/python.exe"), path.join(KIT, "herramientas/whisper/venv/bin/python")].find(f => fs.existsSync(f));
const WHISPER = path.join(KIT, "herramientas/whisper/transcribir.py");
const SFX_DIR = path.join(REPO, "herramientas/Efectos de sonido");
const SFX = path.join(SFX_DIR, "mezclar-sfx.mjs");
const hayReales = fs.existsSync(path.join(SFX_DIR, "biblioteca-real/clips")) && fs.readdirSync(path.join(SFX_DIR, "biblioteca-real/clips")).length > 0;
const TTS = pathToFileURL(require.resolve("msedge-tts")).href;

const P = path.resolve(process.argv[2] || ".");
const iP = process.argv.indexOf("--prueba"), PRUEBA = iP > 0 ? process.argv[iP + 1].split(",").map(Number) : null;
const cfg = JSON.parse(fs.readFileSync(path.join(P, "proyecto.json"), "utf8"));
const FPS = 30, ff = (...a) => execFileSync("ffmpeg", ["-v", "error", "-y", ...a], { stdio: "inherit" });
const dur = f => Number(execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).toString());
for (const e of cfg.escenas) if (!fs.existsSync(path.join(P, "imagenes", e.imagen))) throw new Error("Falta la imagen " + e.imagen);

// 1) voz
fs.mkdirSync(path.join(P, "voz"), { recursive: true });
const WAV = path.join(P, "voz", "voz.wav");
if (!fs.existsSync(WAV)) {
  const { MsEdgeTTS, OUTPUT_FORMAT } = await import(TTS);
  const [voz, rate = "+6%", pitch = "+0Hz"] = (cfg.voz || "es-AR-TomasNeural:+6%").split(":");
  const texto = fs.readFileSync(path.join(P, "guion.txt"), "utf8").replace(/\s+/g, " ").trim();
  let mp3 = null;
  for (let n = 1; n <= 3 && !mp3; n++) {
    try {
      const tts = new MsEdgeTTS(); await tts.setMetadata(voz, OUTPUT_FORMAT.AUDIO_24KHZ_96KBITRATE_MONO_MP3);
      const tmp = fs.mkdtempSync(path.join(P, "voz", "tmp-")); const { audioFilePath } = await tts.toFile(tmp, texto, { rate, pitch });
      mp3 = path.join(P, "voz", "voz-raw.mp3"); fs.renameSync(audioFilePath, mp3); fs.rmSync(tmp, { recursive: true, force: true }); tts.close();
    } catch (e) { console.log("reintento voz", n, e.message); await new Promise(r => setTimeout(r, 4000 * n)); }
  }
  if (!mp3) throw new Error("No se pudo generar la voz");
  ff("-i", mp3, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,loudnorm=I=-16:TP=-1.5", "-ar", "48000", WAV);
  console.log("voz lista", dur(WAV).toFixed(2), "s");
}
// 2) palabras
const PAL = path.join(P, "palabras.json");
if (!fs.existsSync(PAL)) {
  console.log("transcribiendo (puede tardar unos minutos)...");
  if (!WHISPER_PY) throw new Error("Falta Whisper: corré instalar.ps1 de la carpeta codex (o poné WHISPER_PYTHON).");
  execFileSync(WHISPER_PY, [WHISPER, WAV], { stdio: "inherit" });
  const rep = cfg.reemplazos || {};
  const w = JSON.parse(fs.readFileSync(WAV + ".words.json", "utf8")).map(x => { let t = x.text.trim(); if (rep[t] !== undefined) t = rep[t]; return { text: t, start: x.start, end: x.end }; });
  // si la transcripción tiene las mismas palabras que el guion (sin tildes ni signos), usa el texto exacto del guion
  const nn = s => s.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[^a-z0-9]/g, "");
  const g = fs.readFileSync(path.join(P, "guion.txt"), "utf8").split(/\s+/).filter(x => nn(x));
  if (g.length === w.length && g.every((x, i) => nn(x) === nn(w[i].text))) { g.forEach((x, i) => w[i].text = x); console.log("texto alineado con el guion"); }
  else console.log("AVISO: la transcripción no coincide 1 a 1 con el guion; revisá palabras.json (tildes, números)");
  fs.writeFileSync(PAL, JSON.stringify(w, null, 0), "utf8");
  console.log("palabras.json listo. Revisalo si el guion tiene números o nombres raros.");
}
const words = JSON.parse(fs.readFileSync(PAL, "utf8"));
const DUR = +(dur(WAV) + (cfg.cola ?? .6)).toFixed(2);

// 3) cuadros
const out = path.join(P, PRUEBA ? "pruebas" : "cuadros");
fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out, { recursive: true });
const b = await puppeteer.launch({ executablePath: CHROME, headless: true, args: ["--allow-file-access-from-files"] });
const pg = await b.newPage(); await pg.setViewport({ width: 1080, height: 1920 });
pg.on("pageerror", e => console.log("ERROR:", e.message)); pg.on("console", m => console.log("motor:", m.text()));
await pg.goto(pathToFileURL(path.join(AQUI, "motor.html")).href, { waitUntil: "load" });
await pg.evaluate(() => document.fonts.ready.then(() => true));
await pg.evaluate((w, d, c, base) => window.preparar(w, d, c, base), words, DUR, cfg, pathToFileURL(P).href + "/");
await pg.waitForFunction(() => [...document.images].every(i => i.complete && i.naturalWidth > 0), { timeout: 30000 }).catch(() => { throw new Error("Alguna imagen no cargó"); });
const cortes = await pg.evaluate(() => window.__cortes);
const tiempos = PRUEBA || Array.from({ length: Math.round(DUR * FPS) }, (_, i) => i / FPS);
for (let i = 0; i < tiempos.length; i++) {
  await pg.evaluate(t => window.ir(t), tiempos[i]);
  await pg.screenshot({ path: path.join(out, (PRUEBA ? "p" + String(i).padStart(2, "0") : String(i).padStart(5, "0")) + ".png") });
  if (!PRUEBA && i % 150 === 0) console.log("cuadro", i, "/", tiempos.length);
}
await b.close();
if (PRUEBA) {
  ff("-framerate", "1", "-i", path.join(out, "p%02d.png"), "-vf", `scale=270:-1,tile=${tiempos.length}x1`, "-frames:v", "1", path.join(out, "hoja.jpg"));
  console.log("prueba lista:", path.join(out, "hoja.jpg")); process.exit(0);
}
// 4) video + voz
fs.mkdirSync(path.join(P, "salida"), { recursive: true });
const sinSfx = path.join(P, "salida", "sin-sfx.mp4");
ff("-framerate", String(FPS), "-i", path.join(out, "%05d.png"), "-i", WAV, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", "-af", "apad", "-c:a", "aac", "-b:a", "192k", "-t", String(DUR), sinSfx);
// 5) efectos de sonido automáticos según las escenas (+ los extra de proyecto.json)
const ev = [{ t: .05, sfx: "wosh-suave", vol: .10 }];
cfg.escenas.forEach((e, i) => {
  if (!i) return; const c = cortes[i], en = e.entrada || {};
  if (en.sacudon) ev.push({ t: c, sfx: "impacto", vol: .14 }, { t: c + .1, sfx: "whoosh", vol: .08 });
  else if (en.zoom) ev.push({ t: c, sfx: "zoom-in", vol: .10 });
  else if (e.ambiente === "espiral") ev.push({ t: Math.max(0, c - .9), sfx: "riser", vol: .09 }, { t: c, sfx: "shine", vol: .12 });
  else ev.push({ t: c, sfx: en.color ? "flash-obturador" : "whoosh", vol: .09 });
});
const T = (pal, desde) => { if (!pal) return null; const p = pal.split(/\s+/).map(s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]/g, "")); const n = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9]/g, ""); const i = words.findIndex((w, k) => w.start >= desde && p.every((x, j) => words[k + j] && n(words[k + j].text) === x)); return i < 0 ? null : words[i].start; };
const ci = cfg.cierre || {}, ult = cortes[cfg.escenas.length - 1];
const tm = T(ci.desde, ult), tc = T(ci.cta_desde, ult);
if (tm !== null) ev.push({ t: tm - .05, sfx: "impacto", vol: .12 }, { t: tm + .05, sfx: "shine", vol: .10 });
if (tc !== null) ev.push({ t: tc - .06, sfx: "click", vol: .12 });
ev.push(...(cfg.sfx || []));
fs.writeFileSync(path.join(P, "salida", "sfx.json"), JSON.stringify(ev.sort((a, b) => a.t - b.t), null, 1));
const final = path.join(P, "salida", (cfg.nombre || "video") + ".mp4");
execFileSync("node", [SFX, "--video", sinSfx, "--eventos", path.join(P, "salida", "sfx.json"), "--max-por-min", "60", "--salida", final, ...(hayReales ? [] : ["--con-sinteticos"])], { stdio: "inherit" });
if (!hayReales) console.log("AVISO: se usaron efectos de sonido sintéticos. Para sonidos reales, ver README (Pixabay).");
fs.rmSync(sinSfx, { force: true });
ff("-i", final, "-vf", `select='not(mod(n\\,${Math.max(1, Math.floor(DUR * FPS / 8))}))',scale=240:-1,tile=8x1`, "-frames:v", "1", "-fps_mode", "vfr", path.join(P, "salida", "hoja.jpg"));
console.log("LISTO:", final, `(${DUR} s, cortes ${cortes.map(x => x.toFixed(2)).join(" ")})`);
