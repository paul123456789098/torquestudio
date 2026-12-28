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
    const brief = d.kind === 'brief';
    const body = [
      (brief ? 'Website or Instagram: ' : 'Site or ad: ') + link,
      'Email: ' + email,
      brief ? '\n' + task + '\n' : '',
      'Page: ' + page,
      '',
      'Reply to this email and the answer goes to ' + email + '.'
    ].filter((x, i) => x || i > 3).join('\n');
    MailApp.sendEmail({
      to: TO, replyTo: email, name: 'Torque site',
      subject: (brief ? 'Brief from ' : 'Review request: ') + link.replace(/^https?:\/\/(www\.)?/i, '').slice(0, 80),
      body: body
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
