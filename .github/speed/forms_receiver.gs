// Torque: requests from the two forms on torquestudio.es arrive here and go to the studio's inbox.
// Lives in the hello@torquestudio.es Google account as a web app (runs as the owner, open to anyone).
// The only permission it needs: sending email from this account.
const TO = 'hello@torquestudio.es';
const PER_HOUR = 40;

function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    const line = (v, n) => String(v || '').replace(/\s+/g, ' ').trim().slice(0, n);
    const email = line(d.email, 200), link = line(d.link, 600), page = line(d.page, 300);
    const task = String(d.task || '').trim().slice(0, 5000);
    if (!/^[^\s@]+@([a-z0-9-]+\.)+[a-z]{2,24}$/i.test(email) || !link) return out(false, 'fields');
    const cache = CacheService.getScriptCache(), key = 'n' + Math.floor(Date.now() / 36e5);
    const n = Number(cache.get(key) || 0);
    if (n >= PER_HOUR) return out(false, 'limit');
    cache.put(key, String(n + 1), 3600);
    const brief = d.kind === 'brief', site = link.replace(/^https?:\/\/(www\.)?/i, '').slice(0, 80);
    // Gmail ignores Reply-To on mail that comes from the mailbox's own address, so the way to answer is the link in the text
    const answer = 'mailto:' + encodeURIComponent(email).replace('%40', '@') +
      '?subject=' + encodeURIComponent(brief ? 'Re: your brief to Torque Studio' : 'Re: free review of ' + site);
    const esc = v => v.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])).replace(/\n/g, '<br>');
    const rows = [[brief ? 'Website or Instagram' : 'Site or ad', link], ['Email', email]];
    if (task) rows.push(['Task', task]);
    rows.push(['Sent from', page]);
    MailApp.sendEmail({
      to: TO, replyTo: email, name: 'Torque site',
      subject: (brief ? 'Brief from ' : 'Review request: ') + site + ' (' + email + ')',
      body: rows.map(r => r[0] + ': ' + r[1]).join('\n') + '\n\nAnswer to ' + email + ', not with the Reply button: it writes back to this mailbox.',
      htmlBody: '<div style="font:15px/1.5 Arial,sans-serif;color:#111">' +
        '<p style="margin:0 0 18px"><a href="' + esc(answer) + '" style="display:inline-block;padding:10px 18px;border-radius:20px;background:#111;color:#fff;text-decoration:none">Answer ' + esc(email) + '</a></p>' +
        rows.map(r => '<p style="margin:0 0 10px"><span style="color:#777">' + r[0] + '</span><br>' + esc(r[1]) + '</p>').join('') +
        '<p style="margin:18px 0 0;color:#777;font-size:13px">Use the button above. Gmail\u2019s own Reply writes back to this mailbox.</p></div>'
    });
    return out(true, 'sent');
  } catch (err) {
    return out(false, String(err).slice(0, 200));
  }
}

function doGet() { return out(true, 'up'); }

function out(ok, message) {
  return ContentService.createTextOutput(JSON.stringify({ success: ok, message: message }))
    .setMimeType(ContentService.MimeType.JSON);
}
