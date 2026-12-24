import assert from "node:assert/strict";
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { extname, resolve, sep } from "node:path";
import { chromium } from "playwright";

const root = process.cwd();
const tools = ["word-counter","line-paragraph-counter","text-case-converter","text-formatter","text-diff","percentage-calculator","discount-calculator","age-calculator","unit-converter","password-generator","qr-generator","image-resizer","image-compressor","json-formatter","html-encoder"];
const mime = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript" };
const server = createServer(async (req, res) => {
  try {
    const pathname = decodeURIComponent(new URL(req.url, "http://localhost").pathname);
    const file = resolve(root, "." + pathname);
    if (file !== root && !file.startsWith(root + sep)) throw new Error("Invalid path");
    res.writeHead(200, { "content-type": mime[extname(file)] || "application/octet-stream" });
    res.end(await readFile(file));
  } catch { if (!res.headersSent) res.writeHead(404); if (!res.writableEnded) res.end("Not found"); }
});
await new Promise(resolve => server.listen(4173, "127.0.0.1", resolve));
const browser = await chromium.launch({ headless: true });
const failures = [];
const digits = value => value.replace(/[٠-٩]/g, d => String("٠١٢٣٤٥٦٧٨٩".indexOf(d))).replace(/[^0-9]/g, "");
const check = async (name, fn) => {
  const page = await browser.newPage({ acceptDownloads: true });
  const pageErrors = [];
  page.on("pageerror", error => pageErrors.push(error.message));
  try {
    const route = name === "tools-hub" ? "/tools/index.html" : "/tools/" + name + "/index.html";
    await page.goto("http://127.0.0.1:4173" + route, { waitUntil: "domcontentloaded" });
    assert.ok(await page.locator("h1").count(), name + ": missing heading");
    await fn(page);
    await page.setViewportSize({ width: 360, height: 800 });
    const hasHorizontalOverflow = await page.evaluate(() => document.documentElement.scrollWidth > document.documentElement.clientWidth);
    assert.equal(hasHorizontalOverflow, false, name + ": horizontal overflow at 360px mobile width");
    assert.deepEqual(pageErrors, [], name + ": browser errors: " + pageErrors.join("; "));
    console.log("PASS " + name);
  } catch (error) {
    failures.push({ name, error: error.message });
    console.error("FAIL " + name + ": " + error.message);
  } finally { await page.close(); }
};

try {
  for (const name of tools) {
    await check(name, async page => {
      assert.equal(await page.locator("html").getAttribute("dir"), "rtl");
      assert.ok(await page.locator("meta[name=viewport]").count(), "missing viewport metadata");
    });
  }
  await check("word-counter", async page => {
    await page.locator("#textInput").fill("Hello world. مرحبا بالعالم!");
    assert.equal(digits(await page.locator("#words").innerText()), "4");
    assert.equal(digits(await page.locator("#sentences").innerText()), "2");
    await page.locator("#clearBtn").click();
    assert.equal(digits(await page.locator("#words").innerText()) || "0", "0");
  });
  await check("line-paragraph-counter", async page => {
    await page.locator("#textInput").fill("alpha\n\nbeta");
    assert.equal(digits(await page.locator("#lines").innerText()), "3");
    assert.equal(digits(await page.locator("#nonEmptyLines").innerText()), "2");
    assert.equal(digits(await page.locator("#paragraphs").innerText()), "2");
  });
  await check("text-case-converter", async page => {
    await page.locator("#a").fill("hello world");
    await page.locator('[data-x="u"]').click();
    assert.equal(await page.locator("#b").inputValue(), "HELLO WORLD");
  });
  await check("text-formatter", async page => {
    await page.locator("#a").fill("  hello   world  \n\n\n next  ");
    await page.locator("#go").click();
    assert.equal(await page.locator("#b").inputValue(), "hello world\n\nnext");
  });
  await check("text-diff", async page => {
    await page.locator("#a").fill("alpha\nbeta");
    await page.locator("#b").fill("alpha\nnew\nbeta");
    await page.locator("#go").click();
    assert.equal(await page.locator("#same").innerText(), "2");
    assert.equal(await page.locator("#diff").innerText(), "1");
  });
  await check("percentage-calculator", async page => {
    await page.locator("#mode").selectOption("of");
    await page.locator("#x").fill("25"); await page.locator("#y").fill("200");
    await page.locator("#go").click();
    assert.equal(digits(await page.locator("#out").innerText()), "50");
    await page.locator("#mode").selectOption("part");
    await page.locator("#y").fill("0"); await page.locator("#go").click();
    assert.match(await page.locator("#out").innerText(), /صفر/);
  });
  await check("discount-calculator", async page => {
    await page.locator("#p").fill("250"); await page.locator("#r").fill("20");
    await page.locator("#go").click();
    assert.equal(digits(await page.locator("#f").innerText()), "200");
    assert.equal(digits(await page.locator("#s").innerText()), "50");
  });
  await check("age-calculator", async page => {
    await page.locator("#d").fill("2999-01-01"); await page.locator("#go").click();
    assert.match(await page.locator("#out").innerText(), /المستقبل/);
  });
  await check("unit-converter", async page => {
    await page.locator("#t").selectOption("length");
    await page.locator("#a").selectOption("m"); await page.locator("#b").selectOption("km");
    await page.locator("#v").fill("1000"); await page.locator("#go").click();
    assert.equal(digits(await page.locator("#out").innerText()), "1");
    await page.locator("#t").selectOption("temp");
    await page.locator("#a").selectOption("C"); await page.locator("#b").selectOption("F");
    await page.locator("#v").fill("100"); await page.locator("#go").click();
    assert.equal(digits(await page.locator("#out").innerText()), "212");
  });
  await check("password-generator", async page => {
    await page.locator("#go").click();
    assert.equal((await page.locator("#out").inputValue()).length, 16);
  });
  await check("qr-generator", async page => {
    await page.locator("#go").click();
    assert.match(await page.locator("#msg").innerText(), /أدخل نصًا/);
    await page.locator("#data").fill("https://example.com");
    await page.locator("#go").click();
    await page.waitForFunction(() => !!document.querySelector("#qr canvas, #qr img"), null, { timeout: 20000 });
    const download = page.waitForEvent("download");
    await page.locator("#save").click();
    assert.match((await download).suggestedFilename(), /smart-learner-qr\.png/);
  });
  const png = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAIAAAACCAIAAAD91JpzAAAAFklEQVR4nGP8z8DAwMDAxMDAwMDAAAANHQEDasKb6QAAAABJRU5ErkJggg==", "base64");
  await check("image-resizer", async page => {
    await page.locator("#f").setInputFiles({ name: "tiny.png", mimeType: "image/png", buffer: png });
    await page.locator("#preview img").waitFor({ state: "visible" });
    await page.locator("#w").fill("4"); await page.locator("#h").fill("4");
    const download = page.waitForEvent("download"); await page.locator("#go").click();
    assert.match((await download).suggestedFilename(), /resized-image/);
  });
  await check("image-compressor", async page => {
    await page.locator("#f").setInputFiles({ name: "tiny.png", mimeType: "image/png", buffer: png });
    await page.locator("#out").waitFor({ state: "visible" });
    await page.waitForFunction(() => document.querySelector("#out").textContent.includes("الحجم الأصلي"));
    const download = page.waitForEvent("download"); await page.locator("#go").click();
    assert.match((await download).suggestedFilename(), /compressed-image/);
  });
  await check("json-formatter", async page => {
    await page.locator("#a").fill('{"x":1}'); await page.locator("#pretty").click();
    assert.equal(await page.locator("#b").inputValue(), '{\n  "x": 1\n}');
    await page.locator("#a").fill("{bad"); await page.locator("#pretty").click();
    assert.match(await page.locator("#msg").innerText(), /خطأ/);
  });
  await check("html-encoder", async page => {
    await page.locator("#a").fill("<script>alert(1)</script> & مرحبا");
    await page.locator("#enc").click();
    const encoded = await page.locator("#b").inputValue();
    assert.match(encoded, /&lt;script&gt;/);
    await page.locator("#a").fill(encoded); await page.locator("#dec").click();
    assert.equal(await page.locator("#b").inputValue(), "<script>alert(1)</script> & مرحبا");
    assert.equal(await page.locator("script").count(), 1);
  });

  await check("tools-hub", async page => {
    assert.equal(await page.locator("#toolGrid .tool-card").count(), 15);
    await page.locator("#toolSearch").fill("ضغط الصور");
    assert.equal(await page.locator("#toolGrid .tool-card:visible").count(), 1);
    assert.match(await page.locator("#toolGrid .tool-card:visible").innerText(), /ضغط الصور/);
    await page.locator("#toolSearch").fill("");
    await page.locator('[data-filter="calc"]').click();
    assert.equal(await page.locator("#toolGrid .tool-card:visible").count(), 4);
    const hrefs = await page.locator("#toolGrid .tool-card").evaluateAll(items => items.map(item => item.getAttribute("href")));
    assert.equal(new Set(hrefs).size, 15, "tool links must be unique");
  });
  if (failures.length) { console.error(JSON.stringify(failures, null, 2)); process.exitCode = 1; }
} finally {
  await browser.close();
  await new Promise(resolve => server.close(resolve));
}
