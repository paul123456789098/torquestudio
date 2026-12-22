#!/usr/bin/env python3
# Sonde (/sonde/): ускорение без изменения вида. Запуск из корня репозитория: python3 .github/speed/patch_sonde.py
# Скрипт рассчитан на чистый main: каждая замена должна найтись ровно один раз, у вырезаемых кусков сверяется хеш.
# Отчёт: .github/speed/reports/sonde.md. Блоки ниже подписаны: что было не так и что стало.
import hashlib, os, re, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
V = '2'            # версия sonde.js в адресе: поменял sonde.js, поменяй и её
FV = '1'           # версия кадров в адресе. Кадры берутся из кеша без вопроса серверу (force-cache): перезалил кадры под теми же именами, подними число
files = {}
def rd(f): files[f] = open(os.path.join(ROOT, f), encoding='utf8', newline='').read()
def rep(f, old, new):
    n = files[f].count(old)
    if n != 1: sys.exit('%s: ожидалось одно совпадение, найдено %d: %r' % (f, n, old[:90]))
    files[f] = files[f].replace(old, new)
def cut(f, a, b, sha, new):
    """кусок от a (включая) до b (не включая) заменить на new; сам кусок сверяется по sha1"""
    s = files[f]
    for k in (a, b):
        if s.count(k) != 1: sys.exit('%s: граница куска найдена %d раз: %r' % (f, s.count(k), k[:90]))
    i, j = s.index(a), s.index(b); h = hashlib.sha1(s[i:j].encode()).hexdigest()[:12]
    if i >= j or h != sha: sys.exit('%s: кусок не тот (%s вместо %s): %r' % (f, h, sha, a[:60]))
    files[f] = s[:i] + new + s[j:]
def js(t):
    """комментарии и отступы остаются здесь, в файл страницы не идут"""
    t = re.sub(r'(?m)^\s*/\*.*?\*/\s*$\n?', '', t, flags=re.S); t = re.sub(r'\s*/\*[^*]*\*/', '', t)
    return re.sub(r'\n\s*', '', t.strip())
J, H = 'sonde/sonde.js', 'sonde/index.html'
rd(J); rd(H)

# ============================================================ 1. библиотеки
# 1.1. ScrollTrigger держал вечный пустой цикл requestAnimationFrame и четыре раза в секунду сверял положение. Теперь то и другое работает,
#      пока страницу листают, и ещё полторы секунды после. R = tqA-125: скорость первого события после покоя считается так же, как считалась с фоновой сверкой
rep(J, 'function Jb(){return 34<st()-lt&&(T=T||requestAnimationFrame(K))}function Kb(){',
    'var tqA=0,tqR=0;function tqL(){tqR=ct&&st()-tqA<1500?requestAnimationFrame(tqL):0}function Jb(){return(tqR||lt)&&34<st()-lt&&(T=T||requestAnimationFrame(K))}'
    'function Kb(){tqA=st(),tqR||(R=tqA-125,tqL()),')
rep(J, 'function _rafBugFix(){return ct&&requestAnimationFrame(_rafBugFix)}()', 'tqL()')
# 1.2. Сборка по частям (раздел 7). tqHold: сцена не мерит себя сама, пока её не собрали до конца; измеряет её сборка, по одной.
#      tqOwn: общего пересчёта всех сцен «на следующем кадре» после создания закреплённой сцены больше нет, он не нужен
rep(J, 'Te.update=function(){Te.update=v,Ie.cache++,B||I||Te.refresh()}', 'Te.update=function(){ScrollTrigger.tqHold&&!B&&!I||(Te.update=v,Ie.cache++,B||I||Te.refresh())}')
rep(J, 'return e===kt&&Et(!0)', 'return e===kt&&!ScrollTrigger.tqOwn&&Et(!0)')
# 1.2а. Закреплённый раздел целиком переезжал в обёртку при создании, обратно перед измерением и снова в обёртку: три полных пересчёта каждого из четырёх разделов.
#      Во время сборки он остаётся на месте и переезжает один раз, при измерении. Второе место: прокрутка, которую иначе запомнил бы пропущенный переезд
rep(J, 'b=Fe.quickSetter(ae,he.a,_t),ic(ae,G,r),V=lc(ae)', 'b=Fe.quickSetter(ae,he.a,_t),ScrollTrigger.tqHold?Te.isReverted=!0:ic(ae,G,r),V=lc(ae)')
rep(J, 'Te.isReverted||Te.revert(!0,!0),Te._subPinOffset=!1', 'Te.isReverted?void 0===re&&(re=Math.max(Ae(),Te.scroll.rec||0),Oe=0,ne=O&&O.progress()):Te.revert(!0,!0),Te._subPinOffset=!1')

# 1.3. Библиотека сама включалась при разборе файла и сразу мерила страницу. Включает её первый кусок сборки, раздел 7
rep(J, 'La()&&Fe.registerPlugin(re),e.ScrollTrigger=re', 'e.ScrollTrigger=re')
# 1.4. При каждом пересчёте закреплённая сцена проигрывалась до конца и обратно, чтобы узнать, не сдвигает ли анимация саму себя: шестьдесят анимаций,
#      у каждой запись стилей и чтение. Ни одна из четырёх сцен свой закреплённый блок не двигает (tqStill), ответ известен заранее: сдвиг равен длине
rep(J, 'O?(d=O._initted,Ze(1)', 'O&&!P.tqStill?(d=O._initted,Ze(1)')
# 1.5. Сцена целиком разбиралась и собиралась заново, даже если её размеры не изменились (tqSame)
rep(J, 'le&&O&&(O.revert({kill:!1})', 'le&&O&&!(P.tqSame&&P.tqSame())&&(O.revert({kill:!1})')

# ============================================================ 2. общий счётчик кадров страницы
# Было: пять слушателей висели на тикере GSAP всегда, поэтому страница просыпалась на каждом обновлении экрана, даже когда стоит.
# Стало: слушатель один и живёт, пока хоть одному делу есть работа: 0 плавная прокрутка, 1 сцена с узлом, 2 график в карточке, 3 слово в подвале.
# iw и ih: размеры окна. Внутри рамки чтение innerWidth заставляет браузер пересчитать вёрстку наружной страницы
LOOP = js('''
var nt=null,iw=innerWidth,ih=innerHeight,LP=[],LO=0;
addEventListener("resize",function(){iw=innerWidth,ih=innerHeight});
function loop(t,d,f,m){
  if(m===2)return;
  for(var i=0,n=0;i<4;i++)LP[i]&&LP[i].on&&(n=1,LP[i](t));
  n||(gsap.ticker.remove(loop),LO=0)
}
function wk(i){LP[i]&&(LP[i].on=1,LO||(LO=1,gsap.ticker.add(loop)))}
if(!L&&ft&&!H){
  nt=new Lenis({lerp:.11,wheelMultiplier:1,smoothWheel:!0});
  nt.on("scroll",ScrollTrigger.update);
  /* Lenis нужны часы, только пока он едет. После сна первый шаг равен обычному кадру, как и раньше */
  var fd=1e3/60,fr=0,li=0,go=nt.animate.fromTo;
  LP[0]=function(t){
    t*=1e3;
    fr?(nt.time=t-fd,fr=0):nt.time&&(fd=Math.min(50,Math.max(4,t-nt.time)));
    nt.raf(t);
    nt.animate.isRunning?li=0:++li>30&&(LP[0].on=0,fr=1,li=0)
  };
  nt.animate.fromTo=function(){li=0;LP[0].on||wk(0);return go.apply(this,arguments)};
  wk(0);
  gsap.ticker.lagSmoothing(0)
}
''')
rep(J, 'var nt=null;!L&&ft&&!H&&(nt=new Lenis({lerp:.11,wheelMultiplier:1,smoothWheel:!0}),nt.on("scroll",ScrollTrigger.update),gsap.ticker.add(function(t){nt.raf(t*1e3)}),gsap.ticker.lagSmoothing(0));', LOOP)

# ============================================================ 3. лента кадров
# Было: 181 кадр прокрутки и 17 кадров поворота за мышью лежали в <img>, а раскодировались на главном потоке в момент показа (1000×1000, у каждого прозрачность).
# Стало, приём с Obra Gris: кадр скачивается один раз и лежит сжатым; раскодирует отдельный поток и заранее, по пути, который сцена пройдёт дальше
# (здесь поток и скачивает сам: 198 вызовов fetch на странице заняли бы главный поток ощутимее, чем прежние <img>)
# (цель плавной прокрутки и доводка известны); на холст идут готовые пиксели и только при смене кадра. Раскодированным держится окно вокруг места.
# Номера: 0..180 кадры прокрутки (на телефоне чётные), 200..216 кадры поворота. Единица пути везде один кадр.
FILM = js('''
St=180,Te=H?"frames/m/":"frames/d/",Me=H?2:1,Kt=ft&&!H&&!L?17:0,lt=8,jt=8,qt=.5;
addEventListener("pointermove",function(t){qt=t.clientX/iw;Kt&&l&&l.time()<.03&&wk(1)},{passive:!0});
function at0(p){var i=O(Math.round(p),0,St);return Me===1||i%2===0?i:(i+1)%10===0?i+1:i-1}
var film=(function(){
  var P0=200,N=217,COARSE=8,LOADS=8,SMALL=H||matchMedia("(pointer:coarse)").matches,AHEAD=SMALL?8:10,SPARE=6;
  var DEC=Math.max(2,Math.min(4,((navigator.hardwareConcurrency||4)>>1)-1)),FR=window.SONDE_FR&&window.SONDE_FR[H?"m":"d"];
  /* state: 0 не скачан, 1 качается, 2 лежит сжатым в box, 3 не вышло; pix: раскодированные */
  var state=[],box=[],pix=[],busy=[],tries=[],sent=[],asks=[],loading=0,decoding=0,wish=[],wished={};
  var decode,thread=null,level=1,base=new URL(Te,document.baseURI).href,on=!1,far=!1,hero=!0,shown=-1,want=0,dest=0,aim=0,dir=1,turn=8,turns=0,key="";
  /* сколько на этом устройстве длится кадр экрана, раскодирование, загрузка: меряется на ходу, мс */
  var goal=0,jolt=0,speed=0,seen=0,beat=16,lag=16,net=200,n;
  for(n=0;n<N;n++)state.push(0),pix.push(null),busy.push(0),tries.push(0);
  function url(i){var k=i<P0?"f"+st(i):"h"+Lt(i-P0);return FR&&FR[k]||base+k+".webp?v=@@FV@@"}
  function img(src,ok,no){var m=new Image;m.decoding="async";m.onload=function(){ok(m)};m.onerror=no;m.src=src}
  function got(i,ok,b){
    loading--;b&&(box[i]=b);
    ok?(state[i]=2,net+=(performance.now()-asks[i]-net)*.2,i>=P0&&++turns===Kt&&wk(1)):state[i]=tries[i]++<2?0:3;
    work()
  }
  /* arrayBuffer, а не blob: предзагруженный запрос, который ещё идёт, Хром через blob() не отдаёт */
  function fetcher(u,p,ok,no){fetch(u,{priority:p,cache:"force-cache"}).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(ok,no)}
  function load(i){
    state[i]=1;loading++;asks[i]=performance.now();
    if(level===0)thread.postMessage({i:i,u:url(i)});
    else{
      var v=open.n,no=function(){v===open.n&&got(i,0)},ok=function(b){v===open.n&&got(i,1,b)};
      location.protocol==="file:"||!window.fetch?img(url(i),ok,no):fetcher(url(i),i?"low":"high",ok,no)
    }
  }
  function decoder(post){
    return function(m){createImageBitmap(new Blob([m.b],{type:"image/webp"})).then(function(p){post({i:m.i,p:p},[p])}).catch(function(){post({i:m.i})})}
  }
  /* три ступени: 0 отдельный поток, 1 тот же код на странице, 2 обычные картинки с decode(). Ступень не справилась: отданное ей уходит следующей */
  function open(v){
    level=v;open.n=(open.n||0)+1;
    if(thread)thread.onmessage=thread.onerror=null,thread.terminate(),thread=null;
    /* что качалось или лежало в прежнем потоке, берётся заново, из кеша браузера */
    decoding=loading=turns=0;
    for(var i=0;i<N;i++)busy[i]=0,(state[i]===1||state[i]===2&&!box[i])&&(state[i]=0),i>=P0&&state[i]===2&&turns++;
    function back(m){level===v&&ready(m)}
    if(v<2&&(!window.createImageBitmap||location.protocol==="file:"))level=v=2;
    if(v===0)try{
      thread=new Worker(URL.createObjectURL(new Blob(["var x={},f="+fetcher+",d=("+decoder+")(function(m,t){postMessage(m,t||[])});onmessage=function(e){var m=e.data;if(m.u)f(m.u,'low',function(b){x[m.i]=b;postMessage({i:m.i,g:1})},function(){postMessage({i:m.i,g:0})});else m.b=m.b||x[m.i],d(m)};postMessage({hi:1})"],{type:"text/javascript"})));
      var alive=!1,giveUp=function(){level===0&&(open(1),work())};
      thread.onmessage=function(e){var m=e.data;alive=!0;m.hi||(m.g===undefined?back(m):got(m.i,m.g))};
      thread.onerror=thread.onmessageerror=giveUp;
      setTimeout(function(){alive||giveUp()},4e3);
      decode=function(m){thread.postMessage(m)};
      return
    }catch(e){level=v=1}
    decode=v===1?decoder(back):function(m){
      var put=function(p){back({i:m.i,p:p})},dec=function(p){p.decode?p.decode().then(function(){put(p)},function(){put(p)}):put(p)};
      m.b.tagName?dec(m.b):img(URL.createObjectURL(new Blob([m.b],{type:"image/webp"})),dec,function(){back({i:m.i})})
    }
  }
  function drop(i){var p=pix[i];pix[i]=null;p&&p.close&&p.close()}
  function add(i,r){
    if(i<0||i>=N||i>St&&i<P0)return;
    /* кадр ещё качается: берём ближайший из скачанных, не дальше r */
    if(state[i]!==2)for(var d=Me;d<=r;d+=Me){if(state[i-d]===2){add(i-d,0);break}if(i+d<=St&&state[i+d]===2){add(i+d,0);break}}
    wished[i]||(wished[i]=1,wish.push(i))
  }
  /* что раскодировать: кадр сейчас; кадры, через которые сцена пройдёт дальше; соседей места, где она встанет. q: где сцена, sc: где прокрутка, to: где прокрутка остановится.
     То, что к своему моменту всё равно не успеет, уступает очередь тому, что успеет */
  function plan(q,sc,to){
    var i=at0(q),k,late=lag/beat,later=net/beat,miss=[],a=sc,kl=nt?1-Math.exp(-.0066*beat):1,ks=L?1:1-Math.pow(2,-beat/70);
    wish=[];wished={};dest=at0(to);aim=far?i:dest;
    if(far){add(i,St);return}
    if(hero&&turns>=Kt&&Kt){add(P0+turn,0);for(k=1;k<17;k++)turn+k<17&&add(P0+turn+k,0),turn-k>=0&&add(P0+turn-k,0)}
    for(k=1;k<=60&&(speed||Math.abs(to-q)>.4);k++){
      to=O(to+speed,0,St);a+=(to-a)*kl;q+=(a-q)*ks;
      if(k<late)miss.push(at0(q));else if(k<=16)add(at0(q),COARSE);
      if(k<=later)aim=at0(q)
    }
    add(i,St);miss.forEach(function(m){add(m,COARSE)});add(dest,St);
    /* возвращаемся на первый экран: там сцена встанет на средний кадр поворота, он и нужен первым */
    Kt&&turns>=Kt&&!hero&&(dest===0||at0(sc)<27)&&[8,7,9,6,10].forEach(function(m){add(P0+m,0)});
    for(k=1;k<=AHEAD;k++)add(dest+dir*k*Me,COARSE),k%2===0&&add(dest-dir*(k/2)*Me,COARSE)
  }
  /* кроме заказанного остаётся то, что рядом, и то, что лежит между сценой и местом, где она встанет: через эти кадры ещё ехать */
  function keep(i){return wished[i]||!far&&i<=St&&(Math.abs(i-want)<=SPARE*Me||(i-want)*(i-dest)<=0&&Math.abs(dest-want)<=30*Me)}
  /* что скачать следующим: каждый тридцатый кадр по всей длине, потом кадры поворота, если открыт первый экран, иначе соседей места, где сцена окажется,
     каждый десятый, соседей, остальное. Кадры поворота, если первый экран уже ушёл, в самом конце. Листают быстрее, чем успевает сеть: сначала редкая сетка */
  function next(){
    var fast=Math.abs(speed)/Me>LOADS*beat/net,best=-1,bs=1e9,i,d,near;
    for(i=0;i<=St;i+=Me){
      if(state[i])continue;
      d=(i-aim)*dir;if(d<0)d*=-1.5;near=d<=AHEAD*Me;
      d+=i%30===0?0:near&&!hero&&!fast?1e3:i%10===0?3e3:near?4e3:5e3;
      if(d<bs)bs=d,best=i
    }
    if(Kt&&bs>=(hero?1e3:1e9))for(i=0;i<Kt;i++)if(!state[P0+i])return P0+i;
    return best
  }
  function work(){
    var j,i;
    /* поток открывается, когда первый кадр уже на холсте: он качается и раскодируется без него, так быстрее */
    if(on&&!open.w){if(loading||decoding)return;open.w=1;level===1&&open(0)}
    for(j=0;j<wish.length&&decoding<DEC;j++){i=wish[j];if(state[i]===2&&!busy[i]&&!pix[i])busy[i]=1,decoding++,sent[i]=performance.now(),decode({i:i,b:box[i]})}
    while(on&&loading<LOADS&&(i=next())>=0)load(i)
  }
  function ready(m){
    var i=m.i;busy[i]=0;decoding--;lag+=(Math.min(200,performance.now()-sent[i])-lag)*.2;
    if(!m.p)level<2?open(level+1):state[i]=3;
    else if(keep(i))drop(i),pix[i]=m.p,shown!==want&&wk(1);
    else m.p.close&&m.p.close();
    work()
  }
  /* ближайший раскодированный: пока точный кадр в пути, показываем соседа */
  function near(i){
    var a=i<P0?0:P0,b=i<P0?St:N-1;
    for(var d=0;d<=b-a;d++){if(i-d>=a&&pix[i-d])return i-d;if(i+d<=b&&pix[i+d])return i+d}
    return-1
  }
  open(1);add(0,0);load(0);
  var start=function(){on=!0;work()};
  document.readyState==="complete"?setTimeout(start,60):addEventListener("load",function(){setTimeout(start,60)});
  return{
    /* q: кадр сцены, sc и to: где прокрутка сейчас и где остановится (в кадрах), h: кадр поворота или -1. Возвращает номер кадра на холсте */
    step:function(q,sc,to,h,top){
      var i=at0(q),now=performance.now(),dt=now-seen,d=to-goal,was=speed,id,p,r;
      /* скорость цели за один кадр экрана; один отдельный толчок колеса скоростью не считается */
      speed=dt<80&&d*jolt>0?(Math.abs(d)<Math.abs(jolt)?d:jolt):0;jolt=dt<80?d:0;goal=to;seen=now;
      if(dt<80)beat+=(dt-beat)*.2;
      hero=top;h>=0&&(turn=h);id=h>=0?P0+h:i;
      var k=id+"|"+at0(to)+"|"+hero+"|"+turns+"|"+far;
      if(k!==key||was&&!speed){
        var c=at0(to);if(c!==i)dir=c>i?1:-1;else if(id===i&&i!==want&&want<=St)dir=i>want?1:-1;
        i===0&&(dir=1);key=k;want=id;plan(q,sc,to);
        for(r=0;r<N;r++)pix[r]&&!keep(r)&&drop(r);
        work()
      }
      id=near(id);if(id<0)id=near(i);
      if(id>=0&&id!==shown)p=pix[id],r=p.width,ot.width!==r&&(ot.width=r,ot.height=r),zt.clearRect(0,0,r,r),zt.drawImage(p,0,0,r,r),shown=id;
      return shown
    },
    turning:function(){return Kt&&turns>=Kt},
    /* сцена далеко за экраном: раскодированное отпускаем, при подходе раскодируется заново */
    away:function(v,q){v!==far&&(far=v,speed=jolt=0,key="",want=at0(q),dir=want>90?-1:1,plan(q,q,q),pix.forEach(function(p,i){p&&!keep(i)&&drop(i)}),work())},
    info:function(){return{shown:shown,want:want,loaded:state.filter(function(s){return s===2}).length,decoded:pix.filter(Boolean).length,level:level,loading:loading,decoding:decoding}}
  }
})();
''').replace('@@FV@@', FV)
cut(J, 'St=180,Pt={},J=[]', 'function te(){var t=innerWidth', '591557492e01', FILM)

# ============================================================ 4. графики
# 4.1. Размер холста читался из вёрстки на каждом рисовании, сразу после записи стилей: браузер каждый раз пересчитывал страницу.
#      Теперь размер помнится, z = 0 просит прочитать его заново (смена размера окна, пересчёт триггеров, другой вид карточки)
rep(J, 'this.draw=function(c){var d=t.clientWidth,v=t.clientHeight;if(d<4||v<4)return;',
    'var me=this;me.z=0;this.draw=function(c){var d=r,v=a;if(!me.z){d=t.clientWidth,v=t.clientHeight;if(d<4||v<4)return;me.z=1}')
# 4.2. calm: сглаживание масштаба закончилось. Нужно режиму «меньше движения», где график больше не меняется
rep(J, 'n=R(n,E,c.snap?1:.14);', 'n=R(n,E,c.snap?1:.14),me.calm=Math.abs(n-E)<.5;')

# ============================================================ 5. кадр сцены
# Было на каждом обновлении экрана, в том числе в покое: чтение места раздела Morning из вёрстки, переключение классов у шести кнопок шкалы,
# запись одного и того же текста и одних и тех же координат. Стало: место раздела помнится, пишется только изменившееся, чтения идут до записей,
# а когда ничего не меняется, работа останавливается совсем. Будят её прокрутка, доводка сцены, мышь на первом экране, готовый кадр, смена размера
AE = js('''
var lc=-1,mo=null,sT=null,p0=0,p1=0,p2=0,p3=0,li1=0,szK="",rbC=0,rbW=0,rbK=-1,geo="",prg="",txt="",pT="",pv=0;
function fresh(){mo=null,geo=prg="",rbC=0,rbK=-1,ve.z=0,B.forEach(function(t){t.lw=0}),wk(1)}
function Ae(){
  var t=performance.now(),e=Math.min(.05,(t-ie)/1e3);ie=t,L||(Nt+=e*.9);
  if(!sT&&!(sT=l&&l.scrollTrigger)){film.step(0,0,0,-1,!0);return}
  /* положение прокрутки уже прочитано ScrollTrigger в этом же кадре: берём его, а не спрашиваем вёрстку */
  var y0=sT.scroll();mo===null&&(mo=Se.getBoundingClientRect().top+y0);
  var r=mo-y0<ih*.6,a=7+Math.floor(y.t),n=r?"07:30:00":"03:14:"+Re(Math.min(a,51));
  n!==se&&(be.textContent=n,se=n);
  var s=l.time(),c=r?5:s<.7?0:s<2.5?1:s<5.2?2:s<7.3?3:4,live=pv,sh=0,q=O(s*18,0,St);
  c!==lc&&(lc=c,Pe(c));
  film.away(!oe&&y0>sT.end+ih*2.5,q);
  if(oe){
    var len=sT.end-sT.start||1,to=nt&&nt.isScrolling==="smooth"?nt.targetScroll:y0,top=s<.03,trn=top&&film.turning();
    trn?(jt=O(qt,0,1)*16,lt=R(lt,jt,.08)):(jt=8,lt=R(lt,8,.2));
    Math.abs(lt-jt)<.01&&(lt=jt);
    sh=film.step(q,O((y0-sT.start)/len,0,1)*St,O((to-sT.start)/len,0,1)*St,trn?Math.round(lt):-1,top);
    if(_.style.visibility!=="hidden"){
      var E=s>7.4,sk=_.style.width+_.style.height;
      E!==ne&&(ne=E,Ct.style.display=E?"block":"none",_.classList.toggle("is-fix",E),szK="");
      sk!==szK&&(szK=sk,ve.z=0,rbC=0);
      if(!L||!ve.z||!ve.calm||s!==p0){
        live=1;
        var f=y.dark,i=[R(14,237,f),R(18,235,f),R(17,229,f)].map(Math.round),b=[R(23,91,f),R(178,227,f),R(106,155,f)].map(Math.round);
        var g=ve.draw({t:y.t,live:Nt,rbT:40,fg:i,ok:b,bad:Ce.bad});
        g!=null&&(g=at(g<400?g:Math.round(g/10)*10))!==pT&&(me.textContent=pT=g)
      }
      var p=y.t<1.9?"Healthy":y.t<36?"Objective breached":y.t<40?"Rolling back":y.t<43.2?"Recovering":"Recovered";
      if(p!==le){
        le=p,Et.textContent=p;
        var M=p==="Objective breached",k=p==="Rolling back"||p==="Recovering";
        Et.classList.toggle("is-bad",M),Et.classList.toggle("is-work",k),ye.style.background=M?"var(--alert)":k?"currentColor":"var(--ok)"
      }
      if(E){
        rbC||(rbC=_t.offsetWidth+8,rbW=Ct.clientWidth-rbC,rbK=-1);
        if(y.rb!==rbK){
          rbK=y.rb;
          _t.style.transform="translateX("+y.rb*rbW+"px)",we.style.width=rbC+y.rb*rbW+"px";
          var A=y.rb>.5;
          A!==ae&&(ae=A,Ct.classList.toggle("is-done",A));
          y.rb>.98!==Ht&&(Ht=y.rb>.98,Le.textContent=Ht?"Rolled back to #4126":"Rolling back to #4126")
        }
      }
    }
    if(pt.style.visibility!=="hidden"&&Ee(y.t),tt.style.visibility==="inherit"||tt.style.visibility==="visible"){
      /* строки трассировки: место (зависит от кадра сцены) и заполнение (зависит от времени) обновляются отдельно */
      var N=u.tb.w,I=O(y.pan*100,0,100),m,P,h=H?0:xe["f"+st(sh>=0&&sh<=St?sh:at0(q))],gk,S,D,W,K=1e9,rt=0;
      H?gk="p":(S=gsap.getProperty(G,"x"),D=gsap.getProperty(G,"y"),W=gsap.getProperty(G,"width"),gk=sh+"|"+S+"|"+D+"|"+W);
      if(gk!==geo){
        geo=gk;
        for(P=0;P<B.length;P++)B[P].lw||(B[P].lw=B[P].lab.offsetWidth);
        if(H){
          var ct=u.tb.y+34,V=(u.tb.h-34)/B.length;
          for(P=0;P<B.length;P++){
            m=B[P];m.el.style.top=ct+P*V+"px";
            var j=m.a/100*N,w=(m.b-m.a)/100*N;
            m.lab.style.left=(w>m.lw+4?j:j+w+m.lw>N?j-m.lw:j+w)+"px"
          }
          Ut.style.top=u.tb.y+"px",et.style.top=ct-5+"px",et.style.height=B.length*V+"px"
        }else if(h){
          for(P=0;P<B.length;P++){
            m=B[P];
            var dt=h.rows[P],z=D+(dt[1]+.012)*W,de=S+dt[0]*W,kt=m.a/100*N,Ft=(m.b-m.a)/100*N;
            m.el.style.top=z+"px",z<K&&(K=z),z>rt&&(rt=z);
            m.con.style.left=de-u.tb.x+8+"px",m.con.style.width=Math.max(0,u.tb.x+kt-de-16)+"px";
            m.lab.style.left=(Ft>m.lw+8?kt:kt+Ft+m.lw>N?kt-m.lw:kt+Ft)+"px"
          }
          Ut.style.top=K-62+"px",et.style.top=K-22+"px",et.style.height=rt-K+44+"px"
        }
      }
      if((H||h)&&I+"|"+N!==prg){
        prg=I+"|"+N;
        for(P=0;P<B.length;P++){
          m=B[P];
          var fe=O((I-m.a)/(m.b-m.a),0,1);
          m.fill.style.transform="scaleX("+fe+")",m.lab.style.opacity=fe>.001?1:H?.45:.4
        }
        et.style.transform="translate3d("+I/100*N+"px,0,0)";
        var tx="+"+at(Vt(I))+" ms";
        tx!==txt&&(Gt.textContent=txt=tx)
      }
    }
  }
  live||s!==p0||y0!==p1||lt!==p2||sh!==p3?li1=0:++li1>20&&(LP[1].on=0,li1=0);
  p0=s,p1=y0,p2=lt,p3=sh
}
''')
cut(J, 'function Ae(){var t=performance.now()', 'gsap.ticker.add(Ae),addEventListener("resize"', '65c0904e985d', AE)
rep(J, 'gsap.ticker.add(Ae),addEventListener("resize",function(){B.forEach(function(t){t.lw=0})}),',
    'LP[1]=Ae,wk(1),addEventListener("resize",fresh),addEventListener("scroll",function(){wk(1)},{passive:!0}),nt&&nt.on("scroll",function(){wk(1)}),ScrollTrigger.addEventListener("refresh",fresh),')
rep(J, 'l=gsap.timeline({defaults:{ease:"none"},scrollTrigger:{id:"stage"', 'l,same=!1;ch(function(){l=gsap.timeline({defaults:{ease:"none"},onUpdate:function(){wk(1)},scrollTrigger:{id:"stage",tqStill:1,tqSame:function(){return same}')
rep(J, 'onRefreshInit:function(){u=te(),ee()}}});function ee(){', 'onRefreshInit:function(){var q=JSON.stringify(u);u=te(),ee(),same=q===JSON.stringify(u)}}}),ee()});function ee(){')
rep(J, 't.bar.style.width=t.b-t.a+"%"})}ee();function wt(t,e){', 't.bar.style.width=t.b-t.a+"%"})}function wt(t,e){')
rep(J, 'new IntersectionObserver(function(t){oe=t[0].isIntersecting},{threshold:0}).observe(X)', 'new IntersectionObserver(function(t){oe=t[t.length-1].isIntersecting,wk(1)},{threshold:0}).observe(X)')

# ============================================================ 6. карточка «Undo it in one move» и слово в подвале
# 6.1. График рисуется, пока карточка на экране (как и было), но слушатель теперь уходит вместе с ней; число пишется, только когда изменилось;
#      ширина дорожки читается один раз до записи, а не между записями. is-away останавливает стрелку в подписи, пока карточки не видно
rep(J, 'new IntersectionObserver(function(h){b=h[0].isIntersecting},{threshold:0}).observe(t);',
    'new IntersectionObserver(function(h){b=h[h.length-1].isIntersecting,pv=b?1:0,t.classList.toggle("is-away",!b),b&&(wk(1),wk(2))},{threshold:0}).observe(t);')
rep(J, 'function E(){n.style.transform="translateX("+i.p*k()+"px)",s.style.width=64+i.p*k()+"px",', 'function E(){var q=i.p*k();n.style.transform="translateX("+q+"px)",s.style.width=64+q+"px",')
rep(J, 'f.addEventListener("click",w),gsap.ticker.add(function(){if(b){var h=r.draw({t:i.t,live:Nt,rbT:40,win:16,fg:[255,255,255],ok:[255,255,255],bad:[255,255,255],labels:!1});h!=null&&(v.textContent=at(h<400?h:Math.round(h/10)*10)+" ms")}}),E()})()',
    js('''
f.addEventListener("click",w);
var pt0=-1,pT0="",rz=function(){r.z=0};
LP[2]=function(){
  if(!b){LP[2].on=0;return}
  if(L&&r.z&&r.calm&&i.t===pt0)return;
  pt0=i.t;
  var h=r.draw({t:i.t,live:Nt,rbT:40,win:16,fg:[255,255,255],ok:[255,255,255],bad:[255,255,255],labels:!1});
  h!=null&&(h=at(h<400?h:Math.round(h/10)*10)+" ms")!==pT0&&(v.textContent=pT0=h)
},addEventListener("resize",rz),ScrollTrigger.addEventListener("refresh",rz),E()})
'''))
# 6.2. Подвал приклеен к низу окна под всей страницей, поэтому слово считалось видимым всегда и пять букв мерились в каждом кадре.
#      Теперь буквы считаются, пока мышь над подвалом и пока они не встали; сначала читаются все пять, потом пишутся
rep(J, 'new IntersectionObserver(function(i){s=i[0].isIntersecting},{threshold:.05}).observe(t)', 'new IntersectionObserver(function(i){s=i[i.length-1].isIntersecting,wk(3)},{threshold:.05}).observe(t)')
rep(J, 'e.addEventListener("pointermove",function(i){c=i.clientX,d=i.clientY}),e.addEventListener("pointerleave",function(){c=d=-9999}),',
    'e.addEventListener("pointermove",function(i){c=i.clientX,d=i.clientY,wk(3)}),e.addEventListener("pointerleave",function(){c=d=-9999,wk(3)}),addEventListener("scroll",function(){c>-9999&&wk(3)},{passive:!0}),')
rep(J, 'gsap.ticker.add(function(){s&&r.forEach(function(i,b){var g=i.getBoundingClientRect(),p=Math.hypot(',
    'LP[3]=function(){if(!s){LP[3].on=0;return}var q=r.map(function(i){return i.getBoundingClientRect()}),z=0;r.forEach(function(i,b){var g=q[b],p=Math.hypot(')
rep(J, 'M=O(1-p/(innerWidth*.34),0,1);', 'M=O(1-p/(iw*.34),0,1);')
rep(J, 'Math.abs(k-a[b])>.2&&(a[b]=k,i.style.fontVariationSettings=\'"wght" \'+k.toFixed(1))})})),v(),',
    'Math.abs(k-a[b])>.2&&(z=1,a[b]=k,i.style.fontVariationSettings=\'"wght" \'+k.toFixed(1))}),z||(LP[3].on=0)}),v(),')
rep(J, 'var f=0;new ResizeObserver(', 'var f=t.clientWidth;new ResizeObserver(')
# 6.3. Шапка читала scrollY сразу после того, как ScrollTrigger записал стили: ещё один пересчёт вёрстки на каждое событие прокрутки. Положение уже известно
rep(J, 'addEventListener("scroll",function(){var t=scrollY;if(!(Math.abs(t-It)<6)){', 'function head(){var t=l&&l.scrollTrigger?l.scrollTrigger.scroll():scrollY;if(!(Math.abs(t-It)<6)){')
# прокрутить могли раньше, чем собрана сцена (возврат на середину страницы): часы на телефоне прячутся по той же границе, как только она известна
rep(J, 'It=0;function head()', 'It=0,ed=!1;function off(){H&&Oe.classList.toggle("is-off",!!(ed&&l&&l.scrollTrigger&&It>l.scrollTrigger.end))}function head()')
rep(J, 'if(ue.classList.toggle("is-hidden",e),H){var r=ScrollTrigger.getById("stage");Oe.classList.toggle("is-off",e&&r&&t>r.end)}ue.classList.toggle("is-plate",t>60),It=t}},{passive:!0}),', 'ue.classList.toggle("is-hidden",ed=e),ue.classList.toggle("is-plate",t>60),It=t,off()}}addEventListener("scroll",head,{passive:!0}),')

# ============================================================ 7. сборка страницы по частям
# Было: всё собиралось одним куском, потом разметка пересчитывалась целиком до пяти раз (DOMContentLoaded, следующий кадр, шрифты, load дважды).
# Внутри рамки на /design-for-saas/ это 197-268 мс прямо во время прокрутки. Стало: первый экран сразу, остальное кусками с паузами, каждая сцена
# измеряется один раз, сразу после своей сборки. Общий пересчёт бывает, только если размеры и правда изменились или шрифты опоздали
rep(J, 'var o=function(t,e){return(e||document).querySelector(t)},T=', js('''
ScrollTrigger.tqHold=ScrollTrigger.tqOwn=1;
var CQ=[],SIG="",late=0,framed=window.parent!==window;
/* plain: обычное открытие с начала. При обновлении, возврате назад и адресе с якорем браузер сам ставит страницу на место, и делает это до load:
   к тому времени высота страницы (места под закреплённые сцены) уже должна быть окончательной. Поэтому тогда всё собирается сразу, без пауз, как раньше */
var nav=window.performance&&performance.getEntriesByType&&performance.getEntriesByType("navigation")[0];
/* в имени записи виден и якорь-цитата #:~:text=, которого нет в location.hash; performance.navigation нужен старым Сафари */
var plain=!location.hash&&(nav?nav.type==="navigate"&&String(nav.name).indexOf("#")<0:!(window.performance&&performance.navigation&&performance.navigation.type));
function ch(f){CQ.push(f)}
function sig(){return document.documentElement.scrollHeight+"|"+innerWidth+"|"+innerHeight}
function inked(){var f=document.fonts;return!f||!f.check||f.check('500 20px "Funnel Display Variable"')&&f.check('500 20px "Geist Variable"')}
function fit(){ScrollTrigger.tqHold=0,ScrollTrigger.refresh(),ScrollTrigger.sort(),SIG=sig()}
/* измерить сцену следующим куском. ScrollTrigger при этом ставит прокрутку сам и запрещает браузеру возвращать её после обновления страницы;
   разрешал обратно только общий пересчёт, поэтому возвращаем как было сразу же */
var rest=history.scrollRestoration||"auto";
function gauge(t){CQ.unshift(function(){t.scrollTrigger.refresh(),ScrollTrigger.clearScrollMemory(rest)})}
/* несколько кусков подряд, пока не набралось 8 мс (в рамке 4), потом пауза: рамка и прокрутка успевают вклиниться, а готова страница почти так же скоро */
function build(){
  if(!CQ)return;
  var t=performance.now(),f;
  do{
    if(!(f=CQ.shift())){last();return}
    /* ошибка в одном куске не должна оставить страницу без остальных: она уходит в консоль, сборка идёт дальше */
    try{f()}catch(e){setTimeout(function(){throw e})}
  }while(!plain||document.hidden||performance.now()-t<(framed?4:8));
  setTimeout(build,framed?16:0)
}
function last(){
  CQ=null;ScrollTrigger.tqHold=0;
  /* шрифты пришли посреди сборки или что-то осталось неизмеренным: тогда общий пересчёт */
  late&&inked()||ScrollTrigger.getAll().some(function(t){return!t.end})?fit():(ScrollTrigger.sort(),ScrollTrigger.update(),fresh(),SIG=sig());
  /* страницу могли поставить на середину раньше, чем появился обработчик: шапка и часы догоняют */
  head(),off()
}
/* после load браузер возвращает прокрутку при ближайшей отрисовке. Общий пересчёт на миг убирает места под сцены, и попади он в этот промежуток,
   страница встала бы выше: пропускаем отрисовку вперёд. Шапка после этого считает, что приехали сверху: поправка на несколько строк вверх,
   когда опоздали шрифты, не прокрутка вверх */
function refit(){!plain&&document.readyState==="complete"?requestAnimationFrame(function(){setTimeout(function(){fit(),It=0,head()},0)}):fit()}
var o=function(t,e){return(e||document).querySelector(t)},T=
'''))
rep(J, 'document.documentElement.classList.add("js"),gsap.registerPlugin(ScrollTrigger);', 'document.documentElement.classList.add("js");')
# внутри рамки страница начинается отдельным заданием после разбора библиотек, а вход первого экрана собирается первым куском: рамку ещё полсекунды после загрузки
# закрывает плакат, увидеть это нельзя. На самой странице всё это по-прежнему одно задание, иначе заголовок мог бы мигнуть до своего появления
rep(J, ';(function(){"use strict";document.documentElement', ';(function(run){window.parent!==window?setTimeout(run,0):run()})(function(){"use strict";document.documentElement')
rep(J, 'ScrollTrigger.config({ignoreMobileResize:!0}),', 'ch(function(){gsap.registerPlugin(ScrollTrigger),ScrollTrigger.config({ignoreMobileResize:!0,autoRefreshEvents:"visibilitychange,resize"})}),')
# сцена в три куска; вход первого экрана остаётся в первом проходе
rep(J, 'l.to(T("#heroCopy > *"),{', 'ch(function(){l.to(T("#heroCopy > *"),{')
for k in (',wt(Q[0],.75),', ',Ot(Q[0],2.3),', ',wt(Q[1],2.85),', ',xt(G,"k3",5.05,.65),', ',wt(Q[2],5.6),', ',xt(G,"k1",7.3,.7),', ',wt(Q[3],7.6),'):
    rep(J, k, '}),ch(function(){' + k[1:])
rep(J, 'l.set({},{},10),L||(gsap.from(T(".h-hero .w")', 'l.set({},{},10)}),ch(function(){gauge(l)});function enter(){L||(gsap.from(T(".h-hero .w")')
rep(J, 'stagger:.08,ease:"power3.out",delay:.6}));var Wt=[', 'stagger:.08,ease:"power3.out",delay:.6}))}framed?CQ.unshift(enter):enter();var Wt=[')
rep(J, 'trigger:t,start:"top top",end:"+=130%",pin:!0', 'tqStill:1,trigger:t,start:"top top",end:"+=130%",pin:!0')
rep(J, 'trigger:r,start:"top top",end:"+=170%",pin:!0', 'tqStill:1,trigger:r,start:"top top",end:"+=170%",pin:!0')
rep(J, 'scrollTrigger:{trigger:d,start:"top top",end:function(){return"+="+f()}', 'scrollTrigger:{tqStill:1,trigger:d,start:"top top",end:function(){return"+="+f()}')
rep(J, 'r=ScrollTrigger.getById("stage");Z(e==="morning"', 'r=ScrollTrigger.getById("stage");r&&Z(e==="morning"')
rep(J, 'var e=ScrollTrigger.getById("stage");Z(e.start', 'var e=ScrollTrigger.getById("stage");e&&Z(e.start')
# лист отчёта создаётся раньше самой сцены Morning: его место меряется по разделу, пока тот не закреплён, и раздел не приходится ради этого вынимать из обёртки.
# В итоговом порядке триггеров он и раньше стоял первым
SHEET = 'gsap.fromTo(".sheet",{opacity:0,xPercent:-12},{opacity:1,xPercent:0,duration:.9,ease:"power3.out",scrollTrigger:{trigger:t,start:"top 55%"}})'
rep(J, ',' + SHEET + '}', ',gauge(e)}')
rep(J, '(function(){var t=o(".mor-pin");if(t){', 'ch(function(){var t=o(".mor-pin");t&&' + SHEET + '}),ch(function(){var t=o(".mor-pin");if(t){')
rep(J, 'var r=o(".nums-pin"),a=T(".num");if(r){', '}),ch(function(){var r=o(".nums-pin"),a=T(".num");if(r){')
rep(J, 'n.set({},{},3)}', 'n.set({},{},3),gauge(n)}')
rep(J, 'i.fromTo(".px-im img",{xPercent:5},{xPercent:-5,duration:1},0)}', 'i.fromTo(".px-im img",{xPercent:5},{xPercent:-5,duration:1},0),gauge(i)}')
rep(J, 'var d=o(".prod-pin"),v=o("#railX");if(d&&v&&!H){', '}),ch(function(){var d=o(".prod-pin"),v=o("#railX");if(d&&v&&!H){')
rep(J, 'var b=o("#spans"),g=o("#spansOut")', '}),ch(function(){var b=o("#spans"),g=o("#spansOut")')
rep(J, 'b.addEventListener("input",E),E()}})(),ce.forEach(', 'b.addEventListener("input",E),E()}}),ce.forEach(')
rep(J, 'T("[data-reveal]").forEach(function(t){', 'ch(function(){T("[data-reveal]").forEach(function(t){')
rep(J, ';var Dt=T(".card");', '});ch(function(){var Dt=T(".card");')
rep(J, 'scrollTrigger:{trigger:"#smap",start:"top 80%"}}),gsap.from("#suspects i"', 'scrollTrigger:{trigger:"#smap",start:"top 80%"}}))}),ch(function(){L||(gsap.from("#suspects i"')
rep(J, 'scrollTrigger:{trigger:"#suspects",start:"top 78%"}}),gsap.from("#suspects li"', 'scrollTrigger:{trigger:"#suspects",start:"top 78%"}}))}),ch(function(){L||(gsap.from("#suspects li"')
rep(J, ',(function(){var t=o("#stackP"),', '});ch(function(){var t=o("#stackP"),')
rep(J, 'end:"bottom 45%",scrub:.4}})})(),L||(', 'end:"bottom 45%",scrub:.4}})});ch(function(){L||(')
rep(J, ';var Tt=o("#copyBtn");', '});var Tt=o("#copyBtn");')
rep(J, '(function(){var t=o("#play"),e=o("#playChart")', 'ch(function(){var t=o("#play"),e=o("#playChart")')
rep(J, ',(function(){var t=o("#word"),e=o("#contact")', ',ch(function(){var t=o("#word"),e=o("#contact")')
rep(J, 'document.fonts&&document.fonts.ready&&document.fonts.ready.then(function(){v(),ScrollTrigger.refresh()})})(),addEventListener("load",function(){ScrollTrigger.sort(),ScrollTrigger.refresh()}),window.__sonde={tl:l,st:y}})();', js('''
inked()||document.fonts.ready.then(function(){v(),CQ?late=1:refit()})
}),
ch(function(){
  /* стрелка «Keep scrolling» качается, только пока её видно */
  var t=o(".px-hint");
  t&&new IntersectionObserver(function(e){t.classList.toggle("is-away",!e[e.length-1].isIntersecting)},{rootMargin:"80px"}).observe(t)
}),
addEventListener("load",function(){CQ||sig()===SIG||refit()});
var go1=0,start=function(){go1||(go1=1,late=inked()?0:1,build())};
plain&&document.fonts&&document.fonts.ready?(document.fonts.ready.then(start),setTimeout(start,400)):start();
window.__sonde={get tl(){return l},get built(){return!CQ},st:y,film:film}
});
'''))

# ============================================================ 8. разметка
# экран графика раньше прятал скрипт; теперь сцена собирается на миг позже, поэтому до неё экран спрятан стилем. Анимация потом управляет видимостью сама
rep(H, 'html:not(.js) .screen{left:54vw;top:22vh}', 'html:not(.js) .screen{left:54vw;top:22vh}.js .screen{visibility:hidden}')
rep(H, '<link rel="preload" href="frames/d/f000.webp" as="image" media="(min-width:821px)">', '<link rel="preload" href="frames/d/f000.webp?v=%s" as="fetch" crossorigin media="(min-width:821px)">' % FV)
rep(H, '<link rel="preload" href="frames/m/f000.webp" as="image" media="(max-width:820px)">', '<link rel="preload" href="frames/m/f000.webp?v=%s" as="fetch" crossorigin media="(max-width:820px)">' % FV)
rep(H, '<script src="sonde.js" defer></script>', '<script src="sonde.js?v=%s" defer></script>' % V)
# две стрелки в разделе Product качаются бесконечной анимацией. Пока их не видно, они стоят (класс is-away вешают разделы 6 и 7). Лишних отрисовок
# они за экраном не давали, это замерено; пауза нужна, чтобы там не считалось вообще ничего.
# Два класса в правиле нужны: .px-hint span описан ниже по файлу и иначе перебил бы паузу
rep(H, '@keyframes nudge{50%{transform:translate(6px)}}', '@keyframes nudge{50%{transform:translate(6px)}}.px-hint.is-away span,.play.is-away .slide-lab span{animation-play-state:paused}')

if __name__ == '__main__':
    if '--check' not in sys.argv:
        for f, s in files.items(): open(os.path.join(ROOT, f), 'w', encoding='utf8', newline='').write(s)
    print('ok', {f: len(s.encode()) for f, s in files.items()})
