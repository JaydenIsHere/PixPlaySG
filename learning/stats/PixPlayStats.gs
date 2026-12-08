/**
 * PixPlay click tracking -> Google Sheet (8 Dec 2026).
 *
 * The site (learning/static/app.js) sends one small message per event to this web app:
 *   view, click (outbound button: Fiverr, ManyChat, services...), copy (template copied), save, share, done,
 *   finder (tool finder answers), subscribe.
 * Each event becomes one row in the "Events" tab. The "Summary" tab shows the last 7 days.
 *
 * Setup (once):
 *   1. In the stats spreadsheet: Extensions > Apps Script. Delete what's there, paste this whole file, Save.
 *   2. Choose the function "setup" at the top and click Run. Allow access when Google asks.
 *   3. Deploy > New deployment > type "Web app". Execute as: Me. Who has access: Anyone. Deploy.
 *   4. Copy the Web app URL (ends in /exec) and send it to Claude.
 * Nothing personal is stored: no names, no emails, no IP addresses. "Session" is a random id kept on the reader's phone.
 */

var EVENTS = ['view', 'click', 'copy', 'save', 'share', 'done', 'finder', 'subscribe'];
var HEAD = ['Time', 'Date', 'Event', 'Label', 'Page', 'Lang', 'From', 'Session'];

function doPost(e) {
  try {
    var d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    var ev = String(d.event || '');
    if (EVENTS.indexOf(ev) < 0) return out_('ignored');
    var cut = function (v, n) { return String(v == null ? '' : v).slice(0, n); };
    var page = cut(d.page, 200).replace(/^@pl\//, '');
    var now = new Date();
    var lock = LockService.getScriptLock();
    lock.waitLock(10000);
    try {
      sheet_('Events', HEAD).appendRow([now, "'" + Utilities.formatDate(now, 'Asia/Singapore', 'yyyy-MM-dd'), ev,
        cut(d.label, 120), page, cut(d.lang, 5), cut(d.ref, 80), cut(d.session, 40)]);
    } finally {
      lock.releaseLock();
    }
    return out_('ok');
  } catch (err) {
    return out_('error');
  }
}

function doGet() {
  return out_('PixPlay stats is running');
}

function setup() {
  var ss = SpreadsheetApp.getActive();
  ss.setSpreadsheetTimeZone('Asia/Singapore');
  var ev = sheet_('Events', HEAD);
  ev.setFrozenRows(1);
  ev.getRange('A:A').setNumberFormat('yyyy-mm-dd hh:mm');
  ev.getRange('B:B').setNumberFormat('@');

  var s = ss.getSheetByName('Summary') || ss.insertSheet('Summary', 0);
  s.clear();
  var since = 'TEXT(TODAY()-6,"yyyy-mm-dd")';
  var blocks = [
    ['A1', 'Outbound clicks by button (last 7 days)',
     '=IFERROR(QUERY(Events!B:H,"select D, count(C) where C = \'click\' and B >= \'"&' + since + '&"\' group by D order by count(C) desc label D \'Button\', count(C) \'Clicks\'",1),"No clicks yet")'],
    ['D1', 'Page views (last 7 days)',
     '=IFERROR(QUERY(Events!B:H,"select E, count(C) where C = \'view\' and B >= \'"&' + since + '&"\' group by E order by count(C) desc label E \'Page\', count(C) \'Views\'",1),"No views yet")'],
    ['G1', 'Visits from Threads posts (?from=, last 7 days)',
     '=IFERROR(QUERY(Events!B:H,"select G, count(C) where C = \'view\' and G <> \'\' and B >= \'"&' + since + '&"\' group by G order by count(C) desc label G \'Post tag\', count(C) \'Views\'",1),"No Threads visits yet")'],
    ['J1', 'Every event per day (last 30 days)',
     '=IFERROR(QUERY(Events!B:H,"select B, count(C) where B >= \'"&TEXT(TODAY()-29,"yyyy-mm-dd")&"\' group by B pivot C order by B desc",1),"No data yet")'],
    ['M1', 'Templates copied (last 7 days)',
     '=IFERROR(QUERY(Events!B:H,"select D, count(C) where C = \'copy\' and B >= \'"&' + since + '&"\' group by D order by count(C) desc label D \'Guide\', count(C) \'Copies\'",1),"No copies yet")'],
  ];
  blocks.forEach(function (b) {
    var cell = s.getRange(b[0]);
    cell.setValue(b[1]).setFontWeight('bold');
    cell.offset(1, 0).setFormula(b[2]);
  });
  s.setFrozenRows(1);
  SpreadsheetApp.getUi().alert('Ready. Now deploy: Deploy > New deployment > Web app (Execute as: Me, Who has access: Anyone).');
}

function sheet_(name, head) {
  var ss = SpreadsheetApp.getActive();
  var sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(head);
  }
  return sh;
}

function out_(msg) {
  return ContentService.createTextOutput(msg).setMimeType(ContentService.MimeType.TEXT);
}
