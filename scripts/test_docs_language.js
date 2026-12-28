// node --test scripts/test_docs_language.js
const test = require("node:test");
const assert = require("node:assert");
const { chooseLanguage, siteCode } = require("../docs/javascripts/language.js");

const published = ["en", "nl", "zh"];

test("a browser tag maps to the site's code", () => {
  assert.equal(siteCode("nl-BE", published), "nl");
  assert.equal(siteCode("zh-CN", published), "zh");
  assert.equal(siteCode("zh-Hans", published), "zh");
  for (const tag of ["zh-TW", "zh-HK", "zh-Hant", "de-DE"]) assert.equal(siteCode(tag, published), null);
});

test("link, then switcher, then browser, then English", () => {
  assert.equal(chooseLanguage(published, "en", "nl", ["zh-CN"]), "en");
  assert.equal(chooseLanguage(published, null, "nl", ["zh-CN"]), "nl");
  assert.equal(chooseLanguage(published, null, "en", ["nl-NL"]), "en");
  assert.equal(chooseLanguage(published, null, null, ["de-DE", "nl-NL"]), "nl");
  assert.equal(chooseLanguage(published, null, null, ["de-DE"]), "en");
});
