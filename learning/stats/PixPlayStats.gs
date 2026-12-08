/**
 * PixPlay click tracking -> Google Sheet. v2, 8 Dec 2026.
 *
 * The site (learning/static/app.js) sends one small message per event:
 *   view       a page was opened
 *   read       the reader scrolled past 75% of a guide
 *   click      any outbound link or marked button, with:
 *                Partner  who it goes to (Fiverr, ManyChat, Payhip, Metricool, PixPlay services...)
 *                Button   the button's own text ("第一個月免費", "Browse sellers on Fiverr", "Free Script System PDF")
 *                Place    where it sits (Offer box, Big button, Text link, Toolbox, Tool card, Free download...)
 *   copy / save / share / done / finder / subscribe
 * "From" = the Threads post tag (?from=...), kept for the whole visit, so a click two pages later still credits the post.
 *
 * Tabs: Events (raw rows) + 5 reports that update themselves: By partner, By button, By page, By Threads post, Daily.
 * Change the number of days in "By partner"!B1 (default 7); every report uses it.
 *
 * Update from v1: paste this file over the old one, Save, Run "setup" once, then
 *   Deploy > Manage deployments > pencil icon > Version: New version > Deploy. (The URL stays the same.)
 * The old rows are kept in a tab called "Events (v1)".
 * Nothing personal is stored: no names, emails or IP addresses. "Session" is a random id kept on the reader's phone.
 */

var EVENTS = ['view', 'read', 'click', 'copy', 'save', 'share', 'done', 'finder', 'subscribe'];
var HEAD = ['Time', 'Date', 'Event', 'Partner', 'Button', 'Place', 'Label', 'Page', 'Title', 'Lang', 'From', 'Session'];

function doPost(e) {
  try {
    var d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    var ev = String(d.event || '');
    if (EVENTS.indexOf(ev) < 0) return out_('ignored');
    var cut = function (v, n) { return String(v == null ? '' : v).slice(0, n); };
    var now = new Date();
    var row = [now, "'" + Utilities.formatDate(now, 'Asia/Singapore', 'yyyy-MM-dd'), ev,
      cut(d.partner, 40), cut(d.button, 80), cut(d.place, 30), cut(d.label, 120),
      cut(d.page, 200).replace(/^@pl\//, ''), cut(d.title, 90), cut(d.lang, 5), cut(d.ref, 80), cut(d.session, 40)];
    var lock = LockService.getScriptLock();
    lock.waitLock(10000);
    try {
      events_().appendRow(row);
    } finally {
      lock.releaseLock();
    }
    return out_('ok');
  } catch (err) {
    return out_('error');
  }
}

function doGet() {
  return out_('PixPlay stats v2 is running');
}

function setup() {
  var ss = SpreadsheetApp.getActive();
  ss.setSpreadsheetTimeZone('Asia/Singapore');
  var ev = events_();
  ev.setFrozenRows(1);
  ev.getRange('A:A').setNumberFormat('yyyy-mm-dd hh:mm');
  ev.getRange('B:B').setNumberFormat('@');

  var old = ss.getSheetByName('Summary');
  if (old) ss.deleteSheet(old);

  // Events!B:L -> B Date, C Event, D Partner, E Button, F Place, G Label, H Page, I Title, J Lang, K From, L Session
  var since = '"&TEXT(TODAY()-(\'By partner\'!$B$1-1),"yyyy-mm-dd")&"';
  var reports = [
    ['By partner', 'Outbound clicks by partner',
     '=IFERROR(QUERY(Events!B:L,"select D, count(C) where C = \'click\' and B >= \'' + since + '\' group by D order by count(C) desc label D \'Partner\', count(C) \'Clicks\'",1),"No clicks yet")'],
    ['By button', 'Every button clicked: partner, button text, where it sits, on which page',
     '=IFERROR(QUERY(Events!B:L,"select D, E, F, I, count(C) where C = \'click\' and B >= \'' + since + '\' group by D, E, F, I order by count(C) desc label D \'Partner\', E \'Button\', F \'Place\', I \'Page\', count(C) \'Clicks\'",1),"No clicks yet")'],
    ['By page', 'Each page: views, readers who reached 75%, clicks, templates copied, saves',
     '=IFERROR(QUERY(Events!B:L,"select I, count(C) where B >= \'' + since + '\' and I <> \'\' group by I pivot C",1),"No data yet")'],
    ['By Threads post', 'Each Threads post tag: visits (view), reads, clicks it led to',
     '=IFERROR(QUERY(Events!B:L,"select K, count(C) where K <> \'\' and B >= \'' + since + '\' group by K pivot C",1),"No Threads visits yet")'],
    ['Daily', 'Every event per day',
     '=IFERROR(QUERY(Events!B:L,"select B, count(C) where B >= \'' + since + '\' group by B pivot C order by B desc",1),"No data yet")'],
  ];
  reports.forEach(function (r, i) {
    var s = ss.getSheetByName(r[0]) || ss.insertSheet(r[0], i);
    s.clear();
    if (r[0] === 'By partner') {
      s.getRange('A1').setValue('Days to show:').setFontWeight('bold');
      s.getRange('B1').setValue(7).setBackground('#fff2cc');
    } else {
      s.getRange('A1').setValue('Days to show: change it in "By partner" B1').setFontColor('#888888');
    }
    s.getRange('A2').setValue(r[1]).setFontWeight('bold');
    s.getRange('A3').setFormula(r[2]);
    s.setFrozenRows(3);
  });
  SpreadsheetApp.getUi().alert('Ready. If this is an update: Deploy > Manage deployments > pencil > Version: New version > Deploy.');
}

// The Events tab with the v2 columns. A v1 tab (different header) is renamed "Events (v1)" and kept.
function events_() {
  var ss = SpreadsheetApp.getActive();
  var sh = ss.getSheetByName('Events');
  if (sh && sh.getLastColumn() > 0 && String(sh.getRange(1, 4).getValue()) !== 'Partner') {
    sh.setName('Events (v1)');
    sh = null;
  }
  if (!sh) {
    sh = ss.insertSheet('Events');
    sh.appendRow(HEAD);
  }
  return sh;
}

function out_(msg) {
  return ContentService.createTextOutput(msg).setMimeType(ContentService.MimeType.TEXT);
}
