#!/usr/bin/env python3
"""Both forms (free review and brief) stop going through FormSubmit and go to our own receiver in the studio's Google account.

    python3 patch_forms.py <site folder> https://script.google.com/macros/s/<id>/exec

Why: FormSubmit never delivered a request. It waits for an activation whose page hangs, and it answered 503 on 16.12.2026.
What changes: the address, the shape of the request (a plain body, so the browser asks no permission first) and, when sending
fails, the email link under the review form carries the same request ready to send. Texts and looks stay as they are.
Files: index.html, design-for-igaming/index.html, design-for-saas/index.html, privacy.html
"""
import re, sys

root, url = sys.argv[1].rstrip('/') + '/', sys.argv[2]
assert re.fullmatch(r'https://script\.google\.com/macros/s/[\w-]+/exec|https?://127\.0\.0\.1:\d+/exec', url), 'receiver address'


def sub(s, old, new, name, n=1):
    assert s.count(old) == n, '%s: found %d, expected %d' % (name, s.count(old), n)
    return s.replace(old, new)


for f in ('index.html', 'design-for-igaming/index.html', 'design-for-saas/index.html'):
    s = open(root + f, encoding='utf8').read()
    # free review
    s = sub(s, "var ENDPOINT='https://formsubmit.co/ajax/hello@torquestudio.es';", "var ENDPOINT='%s';" % url, 'review address')
    s = sub(s, "method:'POST',signal:ac?ac.signal:void 0,headers:{'Content-Type':'application/json',Accept:'application/json'},\n   body:JSON.stringify({email:data.email,link:data.link,page:data.page,_subject:'Review request: '+host(data.link),_template:'table',_captcha:'false'})})",
            "method:'POST',signal:ac?ac.signal:void 0,body:JSON.stringify({kind:'review',email:data.email,link:data.link,page:data.page})})", 'review request')
    s = sub(s, "ac&&setTimeout(function(){ac.abort()},15e3);\n  fetch(ENDPOINT", "ac&&setTimeout(function(){ac.abort()},25e3);\n  fetch(ENDPOINT", 'review wait')
    s = sub(s, "function bad(){btn.disabled=false;btn.classList.remove('busy');if(note)note.hidden=false}",
            "function bad(){btn.disabled=false;btn.classList.remove('busy');if(note){var a=note.querySelector('a');if(a)a.href='mailto:hello@torquestudio.es?subject='+encodeURIComponent('Review request: '+host(data.link))+'&body='+encodeURIComponent(data.link);note.hidden=false}}", 'review failure')
    # brief
    s = sub(s, 'var EP="https://formsubmit.co/ajax/hello@torquestudio.es",', 'var EP="%s",' % url, 'brief address')
    s = sub(s, 'headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify({email:em,website:site,task:task,page:location.href.split("?")[0],_subject:"Brief from "+site,_template:"table",_captcha:"false"})})',
            'body:JSON.stringify({kind:"brief",email:em,link:site,task:task,page:location.href.split("?")[0]})})', 'brief request')
    s = sub(s, 'ac&&setTimeout(function(){ac.abort()},15e3);fetch(EP', 'ac&&setTimeout(function(){ac.abort()},25e3);fetch(EP', 'brief wait')
    assert 'formsubmit' not in s.lower(), f
    open(root + f, 'w', encoding='utf8').write(s)

p = open(root + 'privacy.html', encoding='utf8').read()
p = sub(p, '        <li>FormSubmit (delivering the brief form to our email: your email, website and task)</li>\n', '', 'policy en')
p = sub(p, '        <li>FormSubmit (envío del formulario de brief a nuestro correo: tu email, web y tarea)</li>\n', '', 'policy es')
p = sub(p, '<li>Google Workspace (email)</li>', '<li>Google Workspace (email, and delivering the forms on this site to it: your email, website and task)</li>', 'policy en google')
p = sub(p, '<li>Google Workspace (correo electrónico)</li>', '<li>Google Workspace (correo electrónico y envío de los formularios de este sitio a él: tu email, web y tarea)</li>', 'policy es google')
p = sub(p, 'Last updated: 21 December 2026', 'Last updated: 28 December 2026', 'policy en date')
p = sub(p, 'Última actualización: 21 de diciembre de 2026', 'Última actualización: 28 de diciembre de 2026', 'policy es date')
open(root + 'privacy.html', 'w', encoding='utf8').write(p)
print('ok')
