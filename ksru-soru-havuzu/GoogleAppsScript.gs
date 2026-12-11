/**
 * KSRSU - Hatirlanan Sorular Havuzu
 * Bagimsiz Apps Script projesi icin.
 * Ilk olarak setup() fonksiyonunu calistirin; kendi Google E-Tablolar dosyanizi olusturur.
 */
const SHEET_TITLE = "KSRSU - Hatirlanan Sinav Sorulari";
const TAB_NAME = "Sorular";
const HEADERS = [
  "Kayit tarihi", "Modul", "Konu / tema", "Hatirlanan soru / aciklama",
  "A sikki", "B sikki", "C sikki", "D sikki", "E sikki", "Gonderim numarasi"
];
const PROP_SHEET_ID = "KSRSU_SHEET_ID";

function setup() {
  const props = PropertiesService.getScriptProperties();
  let id = props.getProperty(PROP_SHEET_ID);
  let ss;
  if (id) {
    ss = SpreadsheetApp.openById(id);
  } else {
    ss = SpreadsheetApp.create(SHEET_TITLE);
    props.setProperty(PROP_SHEET_ID, ss.getId());
  }
  let sh = ss.getSheetByName(TAB_NAME);
  if (!sh) sh = ss.insertSheet(TAB_NAME);
  if (sh.getLastRow() === 0) {
    sh.getRange(1, 1, 1, HEADERS.length).setValues([HEADERS]);
  }
  sh.setFrozenRows(1);
  sh.getRange(1, 1, 1, HEADERS.length).setFontWeight("bold");
  sh.autoResizeColumns(1, HEADERS.length);
  Logger.log("Google E-Tablolar hazir: " + ss.getUrl());
  return ss.getUrl();
}

function doGet() {
  const id = PropertiesService.getScriptProperties().getProperty(PROP_SHEET_ID);
  const url = id ? SpreadsheetApp.openById(id).getUrl() : "";
  return HtmlService.createHtmlOutput(
    "<h3>KSRSU Soru Havuzu bağlantısı aktif.</h3>" +
    (url ? '<p><a href="' + url + '" target="_blank">Soru tablosunu aç</a></p>' : "<p>Once setup() fonksiyonunu calistirin.</p>")
  );
}

function doPost(e) {
  try {
    if (!e || !e.parameter || !e.parameter.payload) {
      throw new Error("Gonderi icerigi bulunamadi.");
    }
    const data = JSON.parse(e.parameter.payload);
    const questions = Array.isArray(data.questions) ? data.questions : [];
    if (questions.length < 1 || questions.length > 100) {
      throw new Error("Bir gonderimde 1-100 soru olmalidir.");
    }

    const id = PropertiesService.getScriptProperties().getProperty(PROP_SHEET_ID);
    if (!id) throw new Error("Tablo hazir degil. Projede setup() fonksiyonunu calistirin.");
    const ss = SpreadsheetApp.openById(id);
    const sh = ss.getSheetByName(TAB_NAME);
    if (!sh) throw new Error("Sorular sayfasi bulunamadi.");

    const submissionId = clean_(data.submissionId, 100);
    const rows = questions.map(function(q) {
      const opts = q && q.options ? q.options : {};
      const moduleName = clean_(q.module, 40);
      if (moduleName !== "Modül 1" && moduleName !== "Modül 2 – Finans") {
        throw new Error("Gecersiz modul secimi.");
      }
      const theme = clean_(q.theme, 180);
      if (!theme) throw new Error("Konu / tema bos olamaz.");
      return [
        new Date(), safeCell_(moduleName), safeCell_(theme),
        safeCell_(clean_(q.question, 2500)),
        safeCell_(clean_(opts.A, 500)), safeCell_(clean_(opts.B, 500)),
        safeCell_(clean_(opts.C, 500)), safeCell_(clean_(opts.D, 500)),
        safeCell_(clean_(opts.E, 500)), safeCell_(submissionId)
      ];
    });

    const lock = LockService.getScriptLock();
    lock.waitLock(15000);
    try {
      sh.getRange(sh.getLastRow() + 1, 1, rows.length, HEADERS.length).setValues(rows);
    } finally {
      lock.releaseLock();
    }
    return response_(true, rows.length + " soru Google E-Tablolar'a kaydedildi.");
  } catch (err) {
    return response_(false, "Kayit hatasi: " + String(err && err.message ? err.message : err));
  }
}

function clean_(value, maxLength) {
  return String(value == null ? "" : value).trim().slice(0, maxLength);
}

// Formul olarak yorumlanabilecek kullanici metinlerini duz metin olarak sakla.
function safeCell_(value) {
  const text = String(value == null ? "" : value);
  return /^[=+@]/.test(text) ? "'" + text : text;
}

function response_(ok, message) {
  const result = JSON.stringify({
    source: "ksru-question-bank",
    type: "SAVE_RESULT",
    ok: ok,
    message: message
  }).replace(/</g, "\\u003c");

  const html = "<!doctype html><html><head><meta charset='utf-8'></head><body>" +
    "<script>window.top.postMessage(" + result + ", '*');</script>" +
    (ok ? "Kayit tamamlandi." : "Kayit yapilamadi.") +
    "</body></html>";

  return HtmlService.createHtmlOutput(html)
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}
