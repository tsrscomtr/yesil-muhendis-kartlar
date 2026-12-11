/**
 * Hatırlanan Sorular Havuzu - Google Apps Script
 * Bu kodu hedef Google E-Tablolar dosyasının Uzantılar > Apps Script bölümüne ekleyin.
 */
const SHEET_NAME = "Sorular";
const HEADERS = ["Kayıt tarihi","Modül","Konu / tema","Hatırlanan soru / açıklama","A şıkkı","B şıkkı","C şıkkı","D şıkkı","E şıkkı","Gönderim numarası"];

function setup() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  if (!ss) throw new Error("Script'i hedef E-Tablolar dosyasının içinden açın.");
  let sh = ss.getSheetByName(SHEET_NAME);
  if (!sh) sh = ss.insertSheet(SHEET_NAME);
  if (sh.getLastRow() === 0) {
    sh.getRange(1,1,1,HEADERS.length).setValues([HEADERS]);
    sh.setFrozenRows(1);
    sh.getRange(1,1,1,HEADERS.length).setFontWeight("bold");
    sh.autoResizeColumns(1,HEADERS.length);
  }
  Logger.log("Hazır: " + ss.getUrl());
}

function doPost(e) {
  try {
    if (!e || !e.parameter || !e.parameter.payload) throw new Error("Gönderi içeriği bulunamadı.");
    const data = JSON.parse(e.parameter.payload);
    const qs = Array.isArray(data.questions) ? data.questions : [];
    if (!qs.length || qs.length > 100) throw new Error("Bir gönderimde 1-100 soru olmalıdır.");
    const ss = SpreadsheetApp.getActiveSpreadsheet();
    if (!ss) throw new Error("Bağlı E-Tablolar bulunamadı.");
    let sh = ss.getSheetByName(SHEET_NAME);
    if (!sh) {
      sh = ss.insertSheet(SHEET_NAME);
      sh.getRange(1,1,1,HEADERS.length).setValues([HEADERS]);
      sh.setFrozenRows(1);
    }
    const id = String(data.submissionId || "").slice(0,100);
    const rows = qs.map(q => {
      const o = q.options || {};
      return [new Date(),clean(q.module,40),clean(q.theme,180),clean(q.question,2500),
        clean(o.A,500),clean(o.B,500),clean(o.C,500),clean(o.D,500),clean(o.E,500),id];
    });
    const lock = LockService.getScriptLock();
    lock.waitLock(15000);
    try {
      sh.getRange(sh.getLastRow()+1,1,rows.length,HEADERS.length).setValues(rows);
    } finally { lock.releaseLock(); }
    return reply(true, rows.length + " soru kaydedildi.");
  } catch (err) {
    return reply(false, "Kayıt hatası: " + String(err.message || err));
  }
}
function clean(v,n) { return String(v == null ? "" : v).trim().slice(0,n); }
function reply(ok,message) {
  const data = JSON.stringify({source:"ksru-question-bank",type:"SAVE_RESULT",ok:ok,message:message}).replace(/</g,"\\u003c");
  return HtmlService.createHtmlOutput("<!doctype html><html><body><script>window.top.postMessage(" + data + ",'*');</script>İşlem tamamlandı.</body></html>")
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}
