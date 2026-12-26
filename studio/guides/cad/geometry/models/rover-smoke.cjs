// Offline Quarto checks for the 45544 rover guides. Run from the repository root.
const assert = require('node:assert/strict');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require(path.resolve("studio/node_modules/playwright"));

(async () => {
  const browser = await chromium.launch({channel: "msedge", headless: true, timeout: 120000});
  try {
    for (const file of process.argv.slice(2)) {
      for (const viewport of [{width:740,height:1100},{width:1100,height:740}]) {
        const context = await browser.newContext({viewport, offline:true});
        const page = await context.newPage();
        const errors = [];
        page.on("pageerror", e => errors.push(e.message));
        await page.goto(pathToFileURL(path.resolve(file)).href, {timeout:120000});
        const counts = await page.evaluate(async () => {
          const images = [...document.querySelectorAll("#rover article img")];
          await Promise.all(images.map(img => img.decode().catch(() => {})));
          return [images.length, images.filter(img => !img.naturalWidth || !img.src.startsWith("data:")).map(img => img.alt)];
        });
        assert(counts[0] > 25);
        assert.deepEqual(counts[1], []);
        assert.deepEqual(errors, []);
        const pages = await page.locator("#rover article").count();
        for (const lang of ["en","nb","ru","de"]) {
          await page.locator('[data-lang="' + lang + '"]').click();
          assert.equal(await page.locator("html").getAttribute("lang"),lang);
          const bad = await page.evaluate(({lang, pages}) => {
            const jump = document.querySelector("#jump");
            const failures = [];
            for (let n = 0; n < pages; n++) {
              jump.value = n;
              jump.dispatchEvent(new Event("change"));
              const articles = [...document.querySelectorAll("#rover article:not([hidden])")];
              const wrong = [...document.querySelectorAll("#rover span[lang]:not([hidden])")].some(s => s.lang !== lang);
              if (articles.length !== 1 || wrong || document.documentElement.scrollWidth > innerWidth ||
                  !articles[0].querySelector("h1 span[lang=" + lang + "]:not([hidden])") ||
                  location.hash !== "#" + lang + "-" + n) failures.push(n);
            }
            return failures;
          }, {lang,pages});
          assert.deepEqual(bad, []);
          await page.locator("#prev").click();
          assert.equal(await page.locator("#jump").inputValue(),String(pages-2));
          await page.locator("article:visible img").last().click();
          await page.locator("dialog[open] img").evaluate(img=>img.decode());
          await page.locator("#close").click();
          await page.locator("#next").click();
          assert.equal(await page.locator("#jump").inputValue(),String(pages-1));
          if (lang === "en") console.log(file,viewport.width,counts[0],"drawings,",pages,"pages");
        }
        assert.deepEqual(errors, []);
        await context.close();
        console.log("EN NB RU DE passed offline",file,viewport.width);
      }
    }
  } finally {
    await browser.close();
  }
})().catch(e => {console.error(e);process.exitCode=1;});
