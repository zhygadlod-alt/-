# Rebuilds index.html from orig.html: same design, rewritten copy and verified program data.
import re
s = open('orig.html', encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:80])
    s = s.replace(old, new)

# ---------- head ----------
rep('<title>IT STEP Junior — IT-школа для дітей 1–8 класу · Київ і онлайн</title>',
    '<title>IT STEP Junior — IT-школа для дітей 1–8 класів · Київ і онлайн</title>')

# ---------- announcement ----------
rep('<div class="sub-ann">Програма 2027: AI-грамотність у кожному модулі з 1 по 8 клас. <a href="#promise">Наша обіцянка ›</a></div>',
    '<div class="sub-ann">Перший урок безкоштовний: учень створить власний проєкт разом із викладачем. <a href="#trial">Записатися ›</a></div>')

# ---------- hero ----------
rep('''<p class="eyebrow">27 років навчаємо дітей у Києві</p>
    <h1>
      <span><span class="gt" style="--g:var(--g-ai)">AI</span> — щоб випередити.</span>
      <span><span class="gt" style="--g:var(--g-code)">Code</span> — щоб думати.</span>
      <span><span class="gt" style="--g:var(--g-tech)">Tech</span> — щоб будувати.</span>
    </h1>''','''<p class="eyebrow">IT-школа для дітей 1–8 класів</p>
    <h1 class="brand"><span>IT STEP Junior</span></h1>
    <p class="tri">
      <span><span class="gt" style="--g:var(--g-ai)">AI</span> — щоб випередити.</span>
      <span><span class="gt" style="--g:var(--g-code)">Code</span> — щоб думати.</span>
      <span><span class="gt" style="--g:var(--g-tech)">Tech</span> — щоб будувати.</span>
    </p>''')
rep('.hero .lead{max-width:720px;margin:0 auto 36px;opacity:0;animation:up 1s .5s forwards}',
    '.hero .lead{max-width:720px;margin:0 auto 36px;opacity:0;animation:up 1s .5s forwards}\n.hero h1.brand{font-size:clamp(60px,10vw,140px);letter-spacing:-.055em;line-height:.95;margin:4px 0 26px}\n.hero .tri{margin:0 0 30px;font-size:clamp(28px,3.4vw,48px);font-weight:700;letter-spacing:-.04em;line-height:1.12;color:#f5f5f7}\n.hero .tri>span{display:block;opacity:0;transform:translateY(30px);animation:up 1.1s cubic-bezier(.2,.7,.2,1) forwards}\n.hero .tri>span:nth-child(1){animation-delay:.15s}.hero .tri>span:nth-child(2){animation-delay:.25s}.hero .tri>span:nth-child(3){animation-delay:.35s}')
rep('<p class="lead"><b class="prod">IT STEP Junior — IT-школа для дітей 1–8 класу.</b> Не гурток на сезон, а програма на кожен клас: щороку дитина створює власні ігри, роботів і проєкти з AI.</p>',
    '<p class="lead">Навчаємо дітей програмувати, працювати зі штучним інтелектом, створювати власні ігри, роботів, сайти, мультфільми та командні технологічні проєкти.</p>')
rep('<div><small>Для кого</small><b>1–8 клас</b><span>6–14 років, з будь-якого рівня</span></div>',
    '')
rep('.facts{display:grid;grid-template-columns:repeat(4,1fr);','.facts{display:grid;grid-template-columns:repeat(3,1fr);')
rep('@media(max-width:900px){.facts{grid-template-columns:1fr 1fr}','@media(max-width:900px){.facts{grid-template-columns:repeat(3,1fr)}')
rep('</style>','@media(max-width:640px){.facts{grid-template-columns:1fr}}\n</style>')
rep('<div><small>Результат року</small><b>Гра, робот, проєкт</b><span>у портфоліо дитини</span></div>',
    '<div><small>Результат</small><b>Підсумковий проєкт</b><span>після кожного предмета</span></div>')
rep('<div><small>Вартість</small><b>від 3 500 грн/міс</b><span>можна почати з пробного уроку</span></div>',
    '<div><small>Вартість</small><b>від 3 500 грн/міс</b><span>перший урок безкоштовно</span></div>')
rep('<div class="rv d2"><b>2000+</b><span>відгуків батьків</span></div>',
    '<div class="rv d2"><b>2000+</b><span>відгуків у Google і Facebook</span></div>')
rep('<div class="rv d3"><b>4</b><span>корпуси та онлайн</span></div>',
    '')

rep('.hero h1{font-size:clamp(38px,11.4vw,54px)}','.hero h1{font-size:clamp(38px,11.4vw,54px)}.hero h1.brand{font-size:clamp(44px,13.5vw,64px)}.hero .tri{font-size:clamp(24px,7vw,32px)}')
rep('.hero h1 span,.hero .lead,.hero .ctas{opacity:1!important;transform:none!important}','.hero h1 span,.hero .tri span,.hero .lead,.hero .ctas{opacity:1!important;transform:none!important}')
rep('.proof{display:grid;grid-template-columns:repeat(4,1fr);','.proof{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));')
rep('.proof,.nums{grid-template-columns:1fr 1fr}','.proof,.nums{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.proof>div:nth-child(3){grid-column:1/-1}')
# ---------- statement (word glow) ----------
# ---------- bleed ----------
rep('<h2 class="rv">Творці,<br>а не скролери.</h2>', '<h2 class="mv"><span class="ln"><span>Кожен клас —</span></span><span class="ln"><span>новий рівень.</span></span></h2>')
rep('<p class="lead rv d1">Щороку — новий рівень і власний проєкт. Ось шлях дитини з 1 по 8 клас.</p>',
    '<p class="lead rv d1">Дитина опановує нові технології, розвиває навички та проходить шлях від Дослідника до Інженера.</p>')

rep('<p class="eyebrow rv" style="color:rgba(255,255,255,.8)">Що дитина вмітиме</p>','<p class="eyebrow rv" style="color:rgba(255,255,255,.8)">Шлях учня</p>')
# ---------- path ----------
rep('<h3>Мислить алгоритмами</h3><p>Складає перші програми через гру, оживляє робота LEGO і знає, що AI теж помиляється.</p><div class="res"><span>Створює</span>мультфільм і робота, що виконує його програму</div>',
    '<h3>Створює перші програми</h3><p>У ігровій формі опановує основи програмування у ScratchLab і Minecraft, розвиває логічне мислення, збирає роботів LEGO та оживлює власних персонажів.</p><div class="res"><span>Створює</span>мультфільм і робота, що виконує його програму</div>')
rep('<h3>Робить власні ігри</h3><p>Придумує героїв і правила, вчиться ставити задачу AI і перевіряти результат.</p><div class="res"><span>Створює</span>аркадну гру й розумний гаджет на MicroBit</div>',
    '<h3>Робить власні ігри</h3><p>Придумує героїв і правила, робить сайти з ШІ, пробує VR і пише перший код на Python.</p><div class="res"><span>Створює</span>аркадну гру й розумний гаджет на MicroBit</div>')
rep('<h3>Пише справжній код</h3><p>Python, Roblox і Unity. Перевіряє код, який написав AI, і знаходить у ньому помилки.</p><div class="res"><span>Створює</span>3D-гру в Roblox і власного AI-помічника</div>',
    '<h3>Пише справжній код</h3><p>Python, Lua в Roblox і Unreal Engine. Збирає гаджети на Arduino і робить AR-застосунки.</p><div class="res"><span>Створює</span>3D-гру в Roblox і гру в Unreal Engine</div>')
rep('<h3>Створює продукт у команді</h3><p>Від ідеї до демо-дня: ролі в команді, AI-агенти, презентація перед публікою.</p><div class="res"><span>Створює</span>командний продукт і особисте портфоліо</div>',
    '<h3>Створює продукт у команді</h3><p>Unity, Blender, власний ШІ-помічник, стартап і кібербезпека. Ролі в команді й захист проєкту.</p><div class="res"><span>Створює</span>командний сайт із застосунком і пітч стартапу</div>')

# ---------- pillars ----------
rep('<p class="lead" style="max-width:680px;margin:22px auto 0">Не треба водити дитину на шість гуртків. Програмування, ігри, роботи, дизайн, AI і власний стартап — в одній програмі. Модулі змінюються щороку: дитина пробує різне й знаходить своє.</p>',
    '<p class="lead" style="max-width:680px;margin:22px auto 0">Програмування, ігри, роботи, дизайн, ШІ та власний стартап зібрані в одній програмі. Предмети змінюються щороку, тож учень пробує різне й знаходить те, що подобається найбільше.</p>')
rep('<p class="eyebrow">Що вивчають</p><h2>Шість напрямів.','<h2>Шість напрямів.')
# ---------- compare ----------
rep('<p class="eyebrow">Як ми вчимо</p><h2>Ті самі діти.<br>Інший підхід.</h2>',
    '<h2>Ті самі технології.<br>Інший підхід.</h2>')
i = s.index('const CMP=['); j = s.index('];', i) + 2
s = s[:i] + """const CMP=[
 ['--g-ai','ШІ забороняють на уроках','Працюємо з ШІ свідомо.','Учень спершу пропонує власну ідею, потім просить ШІ допомогти й перевіряє результат.'],
 ['--g-code','Задачі з підручника','Проєкти, якими хочеться поділитися.','Ігри, мультфільми, роботи й сайти. Кожен предмет завершується підсумковим проєктом.'],
 ['--g-tech','Лекції й конспекти','Гра і практика.','Навчання побудоване на гейміфікації, тому на заняття хочеться повертатися.'],
 ['--g-ai','Оцінки тільки в щоденнику','Усе видно в MyStat.','Записи уроків, домашні завдання, оцінки й відвідування зібрані в одному місці.']
];""" + s[j:]

# ---------- promise ----------
rep('<p class="lead" style="max-width:700px;margin-top:26px">AI може написати код і твір, але не навчить думати. Більше половини роботодавців, за даними WEF, бачать ризик, що через AI люди втрачають власні навички. Тому кожен наш викладач тримається чотирьох правил.</p>',
    '<p class="lead" style="max-width:700px;margin-top:26px">ШІ швидко пише текст і код. Думати, перевіряти й пояснювати свої рішення учні вчаться самі.<br>На заняттях ми тримаємося чотирьох правил.</p>')
rep('<p class="eyebrow">Наша обіцянка</p><h2>AI не думатиме<br><span class="gt" style="--g:var(--g-ai)">замість</span> вашої дитини.</h2>',
    '<h2>ШІ допомагає.<br><span class="gt" style="--g:var(--g-ai)">Думає</span> учень.</h2>')
rep('<h3>Спочатку сам</h3><p>Дитина пропонує власну ідею і лише потім порівнює її з відповіддю AI.</p>',
    '<h3>Спочатку думаю сам</h3><p>Учень пропонує власну ідею, а потім разом зі ШІ розвиває її.</p>')
rep('<h3>Перевір відповідь</h3><p>З першого класу шукаємо в результатах AI помилки та вигадки.</p>',
    '<h3>Перевіряю відповідь</h3><p>Відповіді ШІ й інформацію з інтернету звіряємо з іншими джерелами.</p>')
rep('<h3>Поясни кожен крок</h3><p>Проєкт зараховано, коли учень може пояснити, як він працює.</p>',
    '<h3>Пояснюю кожен крок</h3><p>Учень розповідає, як працює його проєкт. Так знання закріплюються.</p>')
rep('<h3>Захищені акаунти</h3><p>Навчальні акаунти без особистих даних, нагляд викладача, курс кібергігієни.</p>',
    '<h3>Бережу свої дані</h3><p>Учні вчаться захищати особисті дані й безпечно користуватися ШІ та інтернетом.</p>')
rep('<a href="#promise">Безпечний AI</a>', '<a href="#promise">ШІ на заняттях</a>')

# ---------- program ----------
rep('<p class="eyebrow">Програма 1–8 клас</p><h2>Що дитина створить<br>цього року.</h2>', '<h2>Програма навчання</h2><p class="lead" style="max-width:640px;margin:18px auto 0">Навчальна програма побудована за грейдами, кожен з яких відповідає класу дитини у школі.</p>')
rep("<div class=\"st\">${i+1} клас · ${stg}</div>","<div class=\"st\">${i+1} грейд · ${stg}</div>")
rep("b.textContent=(i+1)+' клас';","b.textContent=(i+1)+' грейд';")
rep('<p style="color:var(--mute);font-size:15px;margin-top:26px">72 заняття на рік, раз на тиждень. Почати можна з будь-якого класу.</p>',
    '<p style="color:var(--mute);font-size:15px;margin-top:26px">72 заняття на рік, раз на тиждень. <a class="link" href="https://kyiv.itstep.org/small-computer-academy">Детальна програма ›</a></p>')
i = s.index("const C={"); j = s.index('];', s.index('const G=[', i)) + 2
s = s[:i] + r"""const C={ai:['ШІ','#5b6cff'],en:['Технології','#28b46a'],cr:['Творчість','#ff7a45']};
const G=[
 ['Дослідник','Перші ігри, мультфільми і роботи','Логіка через гру, перші історії та роботи. Учень знайомиться з блоковим програмуванням і генерує музику для своїх персонажів.','Мультфільм у ScratchLab і робот LEGO, що виконує програму.',[['cr','ScratchLab','Гра, мультфільм та історія у ScratchLab; блокове програмування у Tynker; музика в Suno AI'],['en','3D-мейкер','3D-сцени у стилі Minecraft, воксельні моделі, колір і світло'],['ai','Мультиплікація','Інтерактивні мультфільми з Runway та Adobe Firefly'],['en','LEGO Kids','Конструювання і програмування роботів LEGO WeDo'],['ai','SoundLab','Подкасти, власні треки в Soundraw і Suno, обкладинки'],['ai','МегаАрт 2D','Стікери, комікси, ілюстрації та оживлення персонажів']]],
 ['Дослідник','Відео, роботи з датчиками і Minecraft','Учень знімає перші ролики, програмує роботів із датчиками й створює власні ігри в Minecraft Education.','Власне відео, робот із датчиками і світ у Minecraft.',[['ai','Reels Studio','Відео з Pika Labs і Luma AI, озвучка, Stop Motion'],['en','RoboМайстер','Роботи з датчиками, програмування поведінки'],['cr','CodeCraft','Ігри в Minecraft Education, власні скіни'],['en','3D-скульптинг','3D-фігури, анімація, підготовка до друку'],['cr','Дизайн-студія Express','Логотипи, постери й міні-сайт в Adobe Express'],['ai','МультіАйТі','Власний мультсеріал з Animatron і Kaiber']]],
 ['Творець','Сайти з ШІ, VR та аркадні ігри','Учень робить сайти й портфоліо, створює аркадні та 3D-ігри і моделює VR-світи.','Сайт, аркадна гра і VR-сцена.',[['ai','AI Design','Сайти, блоги й портфоліо у Wix і Canva'],['en','Робототехніка AI','LEGO Spike, сенсори, робосумо'],['cr','Ігровий дизайн','Концепти у GIMP і Photoshop, сценарії для 2D-ігор'],['cr','3D Game Creator','Ігри у Kodu і Struckd'],['en','VR Lab','Моделювання у Tinkercad, VR-ігри у CoSpaces'],['cr','Arcade Lab','Аркадні ігри у Construct 3 і GDevelop']]],
 ['Творець','Перший Python і розумні гаджети','Учень пише перші програми на Python, збирає гаджети на MicroBit і верстає власний сайт.','Гаджет на MicroBit і перша гра на Python.',[['en','Smart Gadgets Lab','Гаджети на MicroBit, JavaScript, датчики'],['ai','PhotoLab','Мобільна фотозйомка й обробка'],['ai','Python AI','Основи Python, інтерактивні ігри з ШІ'],['cr','DesignRoom 3D','Інтер’єри в Roomstyler, VR-перегляд'],['cr','WEB Art','Сайт-портфоліо на HTML5 і CSS3'],['en','Minecraft AI','Скрипти й будівництво світів']]],
 ['Розробник','Roblox, AR-застосунки й Arduino','Учень створює 3D-гру в Roblox, AR-застосунки й керує пристроями через Arduino.','Гра в Roblox Studio і AR-застосунок.',[['en','Мобільні застосунки AR','AR-додатки, музичний плеєр із Suno AI'],['en','Python Lab','Ігри, застосунки й боти на Python'],['cr','Roblox','3D-гра в Roblox Studio, Lua-скрипти'],['cr','Concept Art','Концепт-арт у Krita'],['ai','Блогінг','Reels і TikTok, монтаж у CapCut'],['en','SmartTech Lab','Гаджети на Arduino, IoT-керування']]],
 ['Розробник','Unreal Engine, вебдизайн і відео','Учень робить багаторівневу гру, прототипи сайтів у Figma й проходить повний цикл відеопродакшену.','Багаторівнева гра в Unreal Engine і сайт у Webflow.',[['cr','Unreal Engine','Багаторівнева гра, ігрова логіка'],['cr','Digital Art','Бренд-стиль в Illustrator та Inkscape'],['cr','Вебдизайн','Прототипи у Figma, сайти у Webflow'],['cr','VideoLab','Повний цикл відеопродакшену в DaVinci Resolve'],['ai','Анімація та мультиплікація','Короткий аніме-фільм'],['en','Python Pro Lab','ООП, Git, бази даних, автоматизація']]],
 ['Інженер','Unity, Blender і власний стартап','Учень створює гру в Unity, моделює в Blender, робить власного ШІ-помічника й готує пітч бізнес-ідеї.','Гра в Unity і пітч власного стартапу.',[['ai','AI-геймплей (Unity)','Ігрові додатки, командна робота'],['cr','Стартап і фріланс','Бізнес-ідея, стратегія, пітч'],['en','Blender Pro','Полігональні моделі, VFX, Python-скрипти'],['ai','Інноваційні технології','AR, блокчейн, ШІ-проєкти'],['ai','AI Assistant','ШІ-помічник на Python і Dialogflow']]],
 ['Інженер','Командні проєкти і кібербезпека','Фінальний рік: учні працюють у командах із реальними ролями й вивчають основи кібербезпеки.','Командний сайт із мобільним застосунком.',[['cr','Design Teamwork','Командний проєкт, айдентика, маркетинг'],['en','Tech Teamwork','Розумні пристрої, 3D-друк, IoT'],['en','Dev Teamwork','Командний сайт і мобільний застосунок'],['en','Cybersecurity','Захист даних, шифрування, етичний хакінг, кібергігієна']]]
];""" + s[j:]
rep("<div class=\"res\"><small>Результат року</small>${res}</div>", "<div class=\"res\"><small>Підсумкові проєкти</small>${res}</div>")
rep('.mods{display:grid;grid-template-columns:1fr 1fr;gap:20px}', '.mods{display:grid;grid-template-columns:1fr 1fr;gap:12px}')
rep('.mod{background:#fff;border-radius:22px;padding:24px}', '.mod{background:#fff;border-radius:22px;padding:20px 22px}')

# ---------- trust ----------
rep('<p class="eyebrow">Чому нам довіряють</p><h2>Не лише наші слова.</h2>','<h2>Чому нам довіряють</h2>')
# ---------- price ----------
rep('<span>Групи до 18 дітей</span><span>MyStat і паспорт навичок</span><span>Демо-дні та диплом</span>',
    '<span>Групи до 18 учнів</span><span>Платформа MyStat</span><span>Диплом міжнародного зразка</span>')
rep('<p class="eyebrow">Вартість</p><h2>Прозора ціна.<br>Усе включено.</h2>', '<h2>Формати і вартість</h2><div class="pills"><span>Прозора ціна</span><span class="g">Знижка за семестр і рік</span></div>')
rep('.mods{display:grid;grid-template-columns:1fr 1fr;gap:12px}','.mods{display:grid;grid-template-columns:1fr 1fr;gap:12px}\n.pills{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:22px}.pills span{background:#f5f5f7;color:#1d1d1f;border-radius:999px;padding:9px 18px;font-size:16px;font-weight:600;letter-spacing:-.01em}.pills span.g{background:#e3f7ea;color:#1a7f43}')

# ---------- trial ----------
rep('<p class="lead">Дитина створить свій перший проєкт разом із викладачем, а ви побачите, як вона думає і захоплюється.</p>',
    '<p class="lead">За одне заняття учень разом із викладачем створить свій перший проєкт, а ви побачите результат того ж дня.</p>')
rep('<ul><li>Знайомство з викладачем і групою</li><li>Перший власний проєкт за одне заняття</li><li>Рекомендація, з якого рівня почати</li></ul>',
    '<ul><li>Знайомство з викладачем і групою</li><li>Перший власний проєкт за одне заняття</li><li>Розповідь про програму грейду і розклад</li></ul>')
rep('<div id="ok"><h3>Дякуємо!</h3><p>Ми передзвонимо найближчим часом і підберемо зручний час.</p></div>',
    '<div id="ok"><h3>Дякуємо!</h3><p>Менеджер зателефонує протягом робочого дня і підбере зручний корпус і час.</p></div>')

# ---------- FAQ ----------
i = s.index('const FAQ=['); j = s.index('];', i) + 2
s = s[:i] + r"""const FAQ=[
 ['Це та сама Мала Комп\'ютерна Академія?','Так. Ті самі корпуси, викладачі та програма. Змінилася назва: тепер це IT STEP Junior. Учні, які вже навчаються, продовжують у своїх групах.'],
 ['Навіщо вчити програмування, якщо код пише ШІ?','Програмування тренує логіку: учень розкладає задачу на кроки й шукає помилки. Ці ж навички потрібні, щоб ставити задачі ШІ й перевіряти результат.'],
 ['Чи безпечно дітям працювати з ШІ?','Так. Учні працюють із ШІ під наглядом викладача і з перших занять вчаться берегти особисті дані й перевіряти інформацію.'],
 ['Дитина й так багато часу проводить за екраном. Навіщо ще?','На заняттях екран стає інструментом: учні збирають роботів, програмують гаджети, створюють ігри та презентують проєкти команді. Програмування чергується з конструюванням.'],
 ['Скільки дітей у групі?','Групи формуються до 18 учнів, щоб викладач міг приділити увагу кожному.'],
 ['Чи можна прийти на пробне заняття?','Так. Перший урок безкоштовний: залиште заявку або зателефонуйте менеджеру.'],
 ['Що робити, якщо дитина пропустила заняття?','Відпрацювати самостійно на платформі MyStat, де є запис, домашнє завдання і всі матеріали до уроку. Або взяти індивідуальне заняття з викладачем (оплачується окремо).'],
 ['Чи можна змінити графік?','Так, якщо є група в інші дні чи час.'],
 ['Які документи потрібні для вступу?','Паспорт замовника віком від 18 років і оплата відповідно до обраної форми навчання та графіка платежів.']
];""" + s[j:]

# ---------- final + footer ----------
rep('<h2>Майбутнє вже почалося.<br>Почніть з одного уроку.</h2>', '<h2>Перший урок безкоштовний.<br>Перший проєкт — того ж дня.</h2>')
rep('<p>IT-школа для дітей 1–8 класу.</p>', '<p>IT-школа для дітей 1–8 класів.</p>')
rep("<p class=\"copy\">© 2027 Комп'ютерна Академія IT STEP. Дані про ринок праці: WEF Future of Jobs Report 2027.</p>",
    "<p class=\"copy\">© 1999–2026 Академія ITSTEP. Концепт редизайну: програму, ціни, відгуки й FAQ взято з kyiv.itstep.org/small-computer-academy. Форма в прототипі нікуди не надсилає заявку.</p>")


# ---------- bleed: text wrapper (no blur) ----------
rep('<div class="wrap">\n    <p class="eyebrow rv" style="color:rgba(255,255,255,.8)">Шлях учня</p>',
    '<div class="wrap"><div class="glass">\n    <p class="eyebrow rv" style="color:rgba(255,255,255,.8)">Шлях учня</p>')
rep('від Дослідника до Інженера.</p>\n  </div>\n</section>', 'від Дослідника до Інженера.</p>\n  </div></div>\n</section>')
rep('</style>', '.bleed .glass .lead{max-width:860px}\n.bleed h2,.bleed .lead{text-shadow:0 2px 28px rgba(0,0,0,.45)}\n</style>')


# ---------- new blocks after TRUST: parents, MyStat, diploma ----------
PARENTS = """<!-- PARENTS -->
<section id="parents">
  <div class="wrap">
    <div class="center rv"><h2>Що важливо батькам</h2></div>
    <div class="care">
      <div class="care-c rv"><i style="--g:var(--g-ai)"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="3"/><rect x="7" y="2.5" width="2.4" height="5" rx="1.2"/><rect x="14.6" y="2.5" width="2.4" height="5" rx="1.2"/><path d="M12 11v3.2l2.2 1.4" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/></svg></i><h3>Зручний розклад</h3><p>Одне заняття на тиждень, з 16:00 до 19:00. Легко поєднати зі школою та гуртками.</p></div>
      <div class="care-c rv d1"><i style="--g:var(--g-tech)"><svg viewBox="0 0 24 24"><path d="M4 9h16v9a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2z"/><rect x="6" y="5" width="4" height="4" rx="1"/><rect x="14" y="5" width="4" height="4" rx="1"/></svg></i><h3>Здоровий баланс</h3><p>Програмування чергується з конструюванням: учні збирають роботів, гаджети й 3D-моделі та бачать, як їхній код працює в реальному світі.</p></div>
      <div class="care-c rv d2"><i style="--g:var(--g-code)"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><circle cx="17" cy="9" r="2.6"/><path d="M2.5 19c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6z"/><path d="M15.5 19c0-2-.6-3.6-1.7-4.8 3.6-.6 7.7 1 7.7 4.8z"/></svg></i><h3>Увага кожному</h3><p>Викладач знає сильні сторони кожного учня й допомагає їх розвивати.</p></div>
      <div class="care-c rv d3"><i style="--g:linear-gradient(90deg,#ffb547,#ffd60a)"><svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg></i><h3>Заняття за <span style="white-space:nowrap">будь-яких</span> умов</h3><p>Генератори та автономне опалення: у класах тепло й світло навіть під час відключень.</p></div>
    </div>
  </div>
</section>

<!-- MYSTAT -->
<section class="dark mystat" id="mystat">
  <div class="wrap ms-grid">
    <div class="rv">
      <p class="ms-chip"><span>MyStat</span></p>
      <h2>Власна навчальна <span class="gt" style="--g:var(--g-ai)">платформа</span></h2>
      <p class="lead">Записи уроків, домашні завдання, оцінки й матеріали зібрані в одному місці. Учень повторює тему в зручний час, а батьки стежать за успішністю та відвідуванням.</p>
      <ul class="ms-f">
        <li><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>Відеозаписи занять</li>
        <li><svg viewBox="0 0 24 24"><path d="m5 12 4.5 4.5L19 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>Домашні завдання</li>
        <li><svg viewBox="0 0 24 24"><rect x="4" y="12" width="3.5" height="8" rx="1"/><rect x="10.25" y="6" width="3.5" height="14" rx="1"/><rect x="16.5" y="9" width="3.5" height="11" rx="1"/></svg>Оцінки й відвідування</li>
        <li><svg viewBox="0 0 24 24"><path d="M6 2h8l5 5v13a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2z"/></svg>Матеріали уроків</li>
      </ul>
    </div>
    <div class="ms-dev rv d1" aria-hidden="true">
      <div class="ms-lap">
        <div class="ms-bar"><i></i><i></i><i></i><span>mystat</span></div>
        <div class="ms-body">
          <div class="ms-side"><b>MyStat</b><em></em><em></em><em></em><em></em></div>
          <div class="ms-main">
            <div class="ms-kpi"><div class="k1"><small>Відвідуваність</small><b>96%</b></div><div><small>Середній бал</small><b>11<sub>/12</sub></b></div><div><small>Домашні завдання</small><b>24<sub>/25</sub></b></div></div>
            <div class="ms-row">
              <div class="ms-chart"><small>Успішність за семестр</small><div class="bars"><i style="height:45%"></i><i style="height:60%"></i><i style="height:52%"></i><i style="height:72%"></i><i style="height:66%"></i><i style="height:84%"></i><i style="height:92%"></i></div></div>
              <div class="ms-hw"><small>Домашні завдання</small><p><s></s>Гра в Construct 3</p><p><s></s>Робот LEGO Spike</p><p><s></s>Сайт із ШІ</p></div>
            </div>
          </div>
        </div>
      </div>
      <div class="ms-phone"><small>Заняття 12</small><b>Матеріали уроку</b><p><s style="background:#ff7a59"></s>Презентація</p><p><s style="background:#8e6bff"></s>Відео</p><p><s style="background:#34c77b"></s>Завдання</p></div>
      <div class="ms-video"><div><span><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span></div><b>Відеозапис заняття</b><em><i></i></em></div>
    </div>
  </div>
</section>

<!-- DIPLOMA -->
<section class="grey diploma" id="diploma">
  <div class="wrap dp-grid">
    <div class="rv">
      <h2>Диплом міжнародного зразка</h2>
      <p class="lead">Після завершення навчання учень отримує диплом IT STEP. Він стане перевагою під час вступу до профільної школи чи університету.</p>
    </div>
    <div class="dp-card rv d1" aria-hidden="true">
      <span class="dp-tag">Зразок</span>
      <i class="dp-logo"></i>
      <b class="dp-title">Диплом</b>
      <small>IT STEP Junior</small>
      <p class="dp-name">Ім'я Прізвище</p>
      <small>пройшов(-ла) навчання за програмою 1–8 класів</small>
      <div class="dp-foot"><svg viewBox="0 0 120 30"><path d="M4 22c8-14 14-14 16-4s8 8 14-6 12-6 14 4 10 6 18-8 14 2 20 0" fill="none" stroke="#0071e3" stroke-width="2.4" stroke-linecap="round"/></svg><span class="dp-seal">IT STEP</span></div>
    </div>
  </div>
</section>

"""
rep('<!-- PRICE -->', PARENTS + '<!-- PRICE -->')
CSS = """
/* parents */
.care{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;margin-top:70px}
.care-c{background:var(--grey);border-radius:28px;padding:30px 28px 34px}
.care-c i{display:flex;width:52px;height:52px;border-radius:16px;background:var(--g);align-items:center;justify-content:center;margin-bottom:26px}
.care-c i svg{width:26px;height:26px;fill:#fff}
.care-c h3{font-size:21px;letter-spacing:-.02em;line-height:1.2;margin-bottom:10px}
.care-c p{font-size:16px;color:var(--mute);line-height:1.5}
/* mystat */
.ms-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);gap:60px;align-items:center}
.mystat h2{font-size:clamp(36px,4.6vw,60px);margin-bottom:22px}
.mystat .lead{font-size:clamp(17px,1.5vw,20px)}
.ms-f{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:34px}
.ms-f li{display:flex;align-items:center;gap:12px;background:#1d1d1f;border-radius:16px;padding:14px 16px;font-size:15px;font-weight:500}
.ms-f svg{width:30px;height:30px;padding:7px;border-radius:9px;background:var(--g-ai);fill:#fff;color:#fff;flex:none}
.ms-dev{position:relative;padding:30px 30px 60px;border-radius:32px;background:radial-gradient(120% 90% at 80% 10%,#4facfe55,transparent 60%),radial-gradient(90% 80% at 10% 100%,#8e6bff66,transparent 60%),#111}
.ms-lap{background:#fff;border:10px solid #1d1d1f;border-radius:16px;color:#1d1d1f;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.5)}
.ms-bar{display:flex;align-items:center;gap:5px;padding:7px 10px;background:#f5f5f7;font-size:9px;color:var(--mute2)}
.ms-bar i{width:7px;height:7px;border-radius:50%;background:#ff5f57}.ms-bar i+i{background:#febc2e}.ms-bar i+i+i{background:#28c840}
.ms-bar span{margin:0 auto;background:#fff;border-radius:6px;padding:1px 24px}
.ms-body{display:grid;grid-template-columns:70px 1fr;min-height:220px}
.ms-side{padding:12px 10px;border-right:1px solid #eee}
.ms-side b{display:block;font-size:11px;color:#0071e3;margin-bottom:12px}
.ms-side em{display:block;height:7px;border-radius:4px;background:#eef0f5;margin-bottom:8px}
.ms-side em:first-of-type{background:#dbe7ff}
.ms-main{padding:12px;display:grid;gap:10px}
.ms-kpi{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.ms-kpi div{background:#f5f5f7;border-radius:10px;padding:9px 10px}
.ms-kpi small,.ms-chart small,.ms-hw small{display:block;font-size:8px;color:var(--mute2);margin-bottom:4px}
.ms-kpi b{font-size:18px;letter-spacing:-.03em}.ms-kpi sub{font-size:9px;color:var(--mute2);vertical-align:baseline}
.ms-kpi .k1{background:var(--g-ai);color:#fff}.ms-kpi .k1 small{color:rgba(255,255,255,.8)}
.ms-row{display:grid;grid-template-columns:1.3fr 1fr;gap:8px}
.ms-chart,.ms-hw{background:#f5f5f7;border-radius:10px;padding:9px 10px}
.bars{display:flex;align-items:flex-end;gap:6px;height:70px}
.bars i{flex:1;border-radius:4px 4px 0 0;background:linear-gradient(180deg,#8e6bff,#4facfe)}
.bars i:last-child{background:var(--g-tech)}
.ms-hw p{display:flex;align-items:center;gap:6px;font-size:9px;margin-top:6px}
.ms-hw s,.ms-phone s{width:10px;height:10px;border-radius:3px;background:#34c77b;flex:none}
.ms-phone{position:absolute;right:8px;bottom:20px;width:31%;background:#fff;color:#1d1d1f;border:7px solid #1d1d1f;border-radius:24px;padding:16px 10px 14px;box-shadow:0 20px 40px rgba(0,0,0,.5)}
.ms-phone small{display:block;font-size:8px;color:var(--mute2)}
.ms-phone b{display:block;font-size:12px;margin:2px 0 8px}
.ms-phone p{display:flex;align-items:center;gap:6px;font-size:10px;background:#f5f5f7;border-radius:8px;padding:7px 8px;margin-top:6px}
.ms-video{position:absolute;left:4px;bottom:16px;width:34%;background:#1d1d1f;border-radius:14px;padding:7px 7px 9px;box-shadow:0 20px 40px rgba(0,0,0,.5)}
.ms-video div{aspect-ratio:16/9;border-radius:9px;background:linear-gradient(135deg,#3b2b8f,#1f3d7a);display:flex;align-items:center;justify-content:center}
.ms-video span{width:34px;height:34px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center}
.ms-video span svg{width:16px;height:16px;fill:#1d1d1f}
.ms-video b{display:block;font-size:10px;color:#fff;margin:7px 2px 6px}
.ms-video em{display:block;height:3px;border-radius:2px;background:#333;margin:0 2px}.ms-video em i{display:block;width:28%;height:100%;border-radius:2px;background:var(--g-tech)}
.ms-chip{margin-bottom:22px}.ms-chip span{display:inline-block;padding:7px 16px;border-radius:999px;background:var(--g-ai);color:#fff;font-size:14px;font-weight:700;letter-spacing:.04em;text-transform:uppercase}
/* diploma */
.dp-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:60px;align-items:center}
.diploma h2{font-size:clamp(36px,4.6vw,60px);margin-bottom:22px}
.diploma .lead{font-size:clamp(17px,1.5vw,20px)}
.dp-card{position:relative;background:#fffdf7;border-radius:22px;padding:46px 40px 34px;text-align:center;box-shadow:0 30px 70px rgba(0,0,0,.12),inset 0 0 0 10px #fff,inset 0 0 0 11px #e8e3d5;transform:rotate(-2.5deg)}
.dp-tag{position:absolute;top:22px;right:24px;font-size:10px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#0071e3;border:1px solid #0071e3;border-radius:999px;padding:3px 10px}
.dp-logo{display:block;width:44px;height:44px;border-radius:12px;margin:0 auto 18px;background:var(--g-ai)}
.dp-title{display:block;font-size:clamp(30px,3.4vw,44px);font-weight:800;letter-spacing:.18em;text-transform:uppercase;line-height:1}
.dp-card small{display:block;font-size:12px;color:var(--mute);margin-top:8px}
.dp-name{font-size:22px;font-weight:600;margin:24px auto 0;padding-bottom:10px;border-bottom:1px solid #d8d2c2;max-width:260px}
.dp-foot{display:flex;align-items:center;justify-content:space-between;margin-top:22px}
.dp-foot svg{width:110px;height:30px}
.dp-seal{display:flex;align-items:center;justify-content:center;width:62px;height:62px;border-radius:50%;background:var(--g-tech);color:#fff;font-size:10px;font-weight:800;box-shadow:0 0 0 5px rgba(52,199,123,.18)}
@media(max-width:900px){.care{grid-template-columns:1fr 1fr}.ms-grid,.dp-grid{grid-template-columns:1fr;gap:44px}}
@media(max-width:640px){.care{grid-template-columns:1fr;gap:12px;margin-top:44px}.ms-f{grid-template-columns:1fr}.ms-dev{padding:16px 12px 44px;border-radius:24px}.ms-body{grid-template-columns:1fr}.ms-side{display:none}.ms-kpi b{font-size:14px}.ms-phone{width:40%}.ms-video{width:44%}.dp-card{padding:40px 22px 28px}}
</style>"""
rep('</style>', CSS)

# ---------- AI -> ШІ in remaining body copy (nav, alt texts handled above) ----------

# ---------- trial lesson -> free diagnostics ----------
rep('<div class="sub-ann">Перший урок безкоштовний: учень створить власний проєкт разом із викладачем. <a href="#trial">Записатися ›</a></div>',
    '<div class="sub-ann">Безкоштовна діагностика: підкажемо, з якого грейду почати. <a href="#trial">Записатися ›</a></div>')
rep('Записатися на пробний урок', 'Записатися на діагностику', 3)
rep('<span>перший урок безкоштовно</span>', '<span>можна почати з пробного уроку</span>')
rep('<b>27 років</b><span>навчаємо дітей у Києві</span>', '<b>27 років</b><span>освітнього досвіду</span>')
rep('<p class="eyebrow" style="color:rgba(255,255,255,.7)">Пробний урок</p>', '<p class="eyebrow" style="color:rgba(255,255,255,.7)">Безкоштовна діагностика</p>')
rep('<h2>Спробуйте,<br>перш ніж<br>вирішити.</h2>', '<h2>З чого<br>почати<br>навчання?</h2>')
rep('<p class="lead">За одне заняття учень разом із викладачем створить свій перший проєкт, а ви побачите результат того ж дня.</p>',
    '<p class="lead">Знайомимося з дитиною, перевіряємо логіку, інтереси й базові навички.</p>')
rep('<ul><li>Знайомство з викладачем і групою</li><li>Перший власний проєкт за одне заняття</li><li>Розповідь про програму грейду і розклад</li></ul>',
    '<ul><li>Менеджер зателефонує і підбере зручний корпус і час</li><li>Діагностика проходить в ігровому форматі, без оцінок і стресу</li><li>Після зустрічі розповімо про результат і порадимо грейд, формат і розклад</li></ul>')
rep('<h2>Перший урок безкоштовний.<br>Перший проєкт — того ж дня.</h2>', '<h2>Безкоштовна діагностика.<br>Підберемо грейд під дитину.</h2>')
rep("'Чи можна прийти на пробне заняття?','Так. Перший урок безкоштовний: залиште заявку або зателефонуйте менеджеру.'",
    "'Як дізнатися, з якого грейду почати?','Запишіть дитину на безкоштовну діагностику: оцінимо рівень та інтереси й порадимо грейд. Залиште заявку або зателефонуйте менеджеру.'")
s = s.replace('IT STEP Junior', 'STEP Junior')
rep('href="#trial">Пробний урок</a>', 'href="#trial">Діагностика</a>', 2)
rep('Детальна програма за класами ›', 'Детальна програма навчання ›')
rep('</style>', '.bleed h2.mv{font-size:clamp(34px,4.6vw,64px);margin-bottom:34px;line-height:1.02}.bleed .lead{margin-top:-14px}.mv .ln{display:block;overflow:hidden;padding-bottom:.06em}.mv .ln>span{display:inline-block;transform:translateY(105%);transition:transform 1.1s cubic-bezier(.2,.8,.2,1)}.mv .ln:nth-child(2)>span{transition-delay:.14s}.mv.in .ln>span{transform:translateY(0)}.bleed>img{will-change:transform;transform:scale(1.12)}@media (prefers-reduced-motion:reduce){.mv .ln>span{transform:none;transition:none}}\n</style>')
rep('</body>', "<script>(()=>{const h=document.querySelector('.bleed h2.mv'),sec=h&&h.closest('.bleed');if(!h)return;const img=sec.querySelector(':scope>img'),L=h.querySelectorAll('.ln');const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;new IntersectionObserver((e,o)=>{e.forEach(x=>{if(x.isIntersecting){h.classList.add('in');o.disconnect()}})},{threshold:.3}).observe(h);if(rm)return;let t=0;const f=()=>{t=0;const r=sec.getBoundingClientRect(),vh=innerHeight;if(r.bottom<0||r.top>vh)return;const p=(vh-r.top)/(vh+r.height)-.5;img.style.transform='scale(1.12) translateY('+(p*-60)+'px)';L[0].style.transform='translateX('+(p*-50)+'px)';L[1].style.transform='translateX('+(p*50)+'px)'};addEventListener('scroll',()=>{if(!t){t=1;requestAnimationFrame(f)}},{passive:true});f()})()</script>\n</body>")

# ---------- pillars: no class labels ----------
for lab in ['1–8 клас','1–6 клас','7–8 клас','У кожному модулі']:
    s = s.replace('<div class="tx"><div class="n">'+lab+'</div>', '<div class="tx">')
assert '<div class="tx"><div class="n">' not in s
# ---------- reviews section ----------
rep('    <div class="arch arch3">\n      <blockquote class="quote rv"><p>«Дитина з величезним задоволенням чекає на заняття і вже у 8 років створює свої перші сайти!»</p><footer><b>Вікторія Златова</b>мама учня · ★★★★★</footer></blockquote>\n      <blockquote class="quote rv"><p>«Тут завжди обирають актуальні теми, а програми формують у дитини програмістичне мислення».</p><footer><b>Viktoria Manokha</b>сестра учня · ★★★★★</footer></blockquote>\n      <blockquote class="quote rv d1"><p>«Мені подобається IT та програмування, і в академії вже вчиться багато моїх друзів».</p><footer><b>Максим, 13 років</b>учень академії · ★★★★★</footer></blockquote>\n    </div>\n', '')
rep('<!-- PRICE -->', '<!-- REVIEWS -->\n<section class="jrevs" id="reviews">\n  <div class="wrap">\n    <div class="center rv"><h2>Що кажуть батьки й учні</h2><p class="lead" style="max-width:620px;margin:18px auto 0">4.9★ у Google і понад 2000 відгуків у Google та Facebook.</p></div>\n    <div class="jrev-g" id="jrevg"><figure class="jrev"><div class="st5">★★★★★</div><p>«Дитина з величезним задоволенням чекає на заняття і вже у 8 років створює свої перші сайти!»</p><cite>Вікторія Златова</cite></figure><figure class="jrev"><div class="st5">★★★★★</div><p>«Вже 2 місяці восьмирічна донька відвідує Школу і я бачу наступне: їй цікаво, вона чекає на заняття, все з більшим задоволенням робить практичні завдання дома.»</p><cite>Марія Алексеєнко</cite></figure><figure class="jrev"><div class="st5">★★★★★</div><p>«Були у вас у таборі, 2 зміни поспіль… Вирішили займатися у вашій академії! Сучасна школа, просторі класи, класні викладачі!»</p><cite>Анна Козакова</cite></figure><figure class="jrev"><div class="st5">★★★★★</div><p>«Доброго вечора! Ми ходили на табір в Комп\'ютерну Академію IT STEP! Тепер продовжили навчання. Всім рекомендую академію. Дитині цікаво, навчання змістовне. Вчитель професіонал.»</p><cite>Оля Гандрабурян</cite></figure><figure class="jrev more"><div class="st5">★★★★★</div><p>«Комп\'ютерна Академія STEP це чудовий заклад для навчання програмування та загального розвитку дитини. Кваліфіковані вчителі знаходять індивідуальний підхід до кожного свого студента. Рекомендуємо!»</p><cite>Инна Шепетило</cite></figure><figure class="jrev more"><div class="st5">★★★★★</div><p>«Мій брат навчається в академії і для нього це найулюбленіші заняття. Навіть домашнє завдання він робить з великим задоволенням!»</p><cite>Viktoria Manokha</cite></figure><figure class="jrev more"><div class="st5">★★★★★</div><p>«Дуже подобається навчання у академії, нереально цікаві теми, легке засвоєння матеріалу, приємні викладачі.»</p><cite>Ірина Кобилюх</cite></figure><figure class="jrev more"><div class="st5">★★★★★</div><p>«Син закінчує другий рік навчання в МКА «STEP». На кожний урок йде з великим задоволенням.»</p><cite>Людмила Костенко</cite></figure><figure class="jrev more"><div class="st5">★★★★★</div><p>«Мій син навчається в Комп’ютерній Академії STEP вже 10 семестрів. Йому подобається програма, викладачі, а також можливість подальшого власного розвитку.»</p><cite>Valery Matsibora</cite></figure><figure class="jrev more"><div class="st5">★★★★★</div><p>«Добрий день, мене звати Максим, мені 13 років. Я навчаюсь в малій комп\'ютерній академії STEP вже півроку. Мені подобається IT та програмування, і в академії вже вчиться багато моїх друзів. Особливої уваги заслуговують викладачі, які намагаються нас завжди зацікавити та підтримують дружню атмосферу в класі.»</p><cite>Максим Кобільник, 13 років</cite></figure></div>\n    <div class="center"><button class="btn jrev-btn" id="jrevmore" type="button" aria-expanded="false">Показати ще відгуки</button></div>\n  </div>\n</section>\n\n<!-- PRICE -->')
rep('</style>', '.jrevs{background:linear-gradient(135deg,#eaf0ff 0%,#f3ecff 55%,#fff1e8 100%)}.jrev-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:50px}.jrev{margin:0;background:#fff;border-radius:24px;padding:26px 24px;display:flex;flex-direction:column;gap:14px;box-shadow:0 10px 30px -18px rgba(60,50,140,.35)}.jrev .st5{color:#f2a900;letter-spacing:2px;font-size:14px}.jrev p{font-size:15px;line-height:1.55;color:var(--ink)}.jrev cite{font-style:normal;font-weight:600;font-size:15px}.jrev:first-child{background:#1d1d1f;color:#fff}.jrev:first-child p{color:#fff;font-size:19px;font-weight:600;line-height:1.35}.jrev.more{display:none}.jrev-g.open .jrev.more{display:flex}.jrev-btn{margin-top:34px;background:#1d1d1f;color:#fff}@media(max-width:1000px){.jrev-g{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:640px){.jrev-g{grid-template-columns:1fr}}'+'\n</style>')
rep('</body>', "<script>(()=>{const b=document.getElementById('jrevmore'),g=document.getElementById('jrevg');b.onclick=()=>{const o=g.classList.toggle('open');b.textContent=o?'Згорнути':'Показати ще відгуки';b.setAttribute('aria-expanded',o);if(!o)document.getElementById('reviews').scrollIntoView({block:'start'})}})()</script>"+'\n</body>')

# ---------- program: visual track ----------
rep('<div class="seg" id="grades" role="tablist"', '<div class="gtrack" id="grades" role="tablist"')
rep('function show(i){\n  const [stg,t,goal,res,m]=G[i];\n  [...gEl.children].forEach((b,j)=>b.setAttribute(\'aria-selected\',j===i));\n  pEl.innerHTML=`<div class="gl"><div class="st">${i+1} грейд · ${stg}</div><h3>${t}</h3><p class="goal">${goal}</p><div class="res"><small>Підсумкові проєкти</small>${res}</div></div>\n   <div class="mods">${m.map(x=>`<div class="mod" style="--c:${C[x[0]][1]}"><div class="t">${C[x[0]][0]}${x[3]?\'<span class="nb">Нове</span>\':\'\'}</div><h4>${x[1]}</h4><p>${x[2]}</p></div>`).join(\'\')}</div>`;\n}\nG.forEach((_,i)=>{const b=document.createElement(\'button\');b.type=\'button\';b.setAttribute(\'role\',\'tab\');b.textContent=(i+1)+\' грейд\';b.onclick=()=>show(i);gEl.appendChild(b)});\n', 'const SG={\'Дослідник\':\'var(--g-ai)\',\'Творець\':\'var(--g-code)\',\'Розробник\':\'var(--g-tech)\',\'Інженер\':\'linear-gradient(90deg,#2997ff,#8e6bff)\'};\nfunction show(i){\n  const [stg,t,goal,res,m]=G[i];\n  [...gEl.querySelectorAll(\'button\')].forEach((b,j)=>{b.setAttribute(\'aria-selected\',j===i);b.classList.toggle(\'done\',j<i)});\n  gEl.style.setProperty(\'--p\',(i/7*100)+\'%\');\n  pEl.style.setProperty(\'--sg\',SG[stg]);\n  pEl.innerHTML=`<div class="gl"><div class="gn"><b>${i+1}</b><span>грейд<em>${stg}</em></span></div><h3>${t}</h3><p class="goal">${goal}</p><div class="res"><small>Підсумкові проєкти</small>${res}</div></div>\n   <div class="mods">${m.map(x=>`<div class="mod" style="--c:${C[x[0]][1]}"><div class="t">${C[x[0]][0]}${x[3]?\'<span class="nb">Нове</span>\':\'\'}</div><h4>${x[1]}</h4><p>${x[2]}</p></div>`).join(\'\')}</div>`;\n  if(!reduce&&pEl.animate)pEl.animate([{opacity:0,transform:\'translateY(14px)\'},{opacity:1,transform:\'none\'}],{duration:420,easing:\'cubic-bezier(.2,.7,.2,1)\'});\n}\ngEl.innerHTML=\'<div class="gline"><i></i></div>\'+[\'Дослідник\',\'Творець\',\'Розробник\',\'Інженер\'].map((s,k)=>`<div class="gstage" style="--sg:${SG[s]}"><small>${s}</small><div>${[0,1].map(d=>{const n=k*2+d;return `<button type="button" role="tab" aria-label="${n+1} грейд" data-i="${n}">${n+1}<span> грейд</span></button>`}).join(\'\')}</div></div>`).join(\'\');\ngEl.querySelectorAll(\'button\').forEach(b=>b.onclick=()=>show(+b.dataset.i));\n')
rep('</style>', '.gtrack{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;max-width:960px;margin:50px auto 34px}.gline{position:absolute;left:5%;right:5%;bottom:22px;height:4px;border-radius:4px;background:#d9d9e0}.gline i{position:absolute;left:0;top:0;bottom:0;width:var(--p,0%);border-radius:4px;background:linear-gradient(90deg,#4facfe,#8e6bff,#ff7a59,#34c77b,#2997ff);transition:width .5s cubic-bezier(.2,.7,.2,1)}.gstage{position:relative;z-index:1}.gstage small{display:block;font-size:13px;font-weight:700;letter-spacing:.02em;margin-bottom:12px;background:var(--sg);-webkit-background-clip:text;background-clip:text;color:transparent}.gstage>div{display:flex;justify-content:center;gap:10px}.gtrack button{font:600 15px Inter,system-ui,sans-serif;border:0;cursor:pointer;height:48px;padding:0 18px;border-radius:999px;background:#fff;color:var(--ink);box-shadow:0 2px 10px rgba(0,0,0,.08);transition:transform .2s,box-shadow .2s}.gtrack button:hover{transform:translateY(-2px);box-shadow:0 8px 18px rgba(0,0,0,.12)}.gtrack button span{font-weight:500}.gtrack button[aria-selected=true]{background:var(--sg);color:#fff;box-shadow:0 10px 24px -6px rgba(0,0,0,.3)}.gpanel .gl{background:#1d1d1f;color:#fff;position:relative;overflow:hidden}.gpanel .gl:before{content:"";position:absolute;left:0;right:0;top:0;height:6px;background:var(--sg)}.gpanel .gl:after{content:"";position:absolute;right:-90px;bottom:-90px;width:260px;height:260px;border-radius:50%;background:var(--sg);opacity:.18;filter:blur(30px)}.gl .gn{display:flex;align-items:center;gap:14px;margin-bottom:22px}.gl .gn b{font-size:76px;font-weight:700;line-height:.85;letter-spacing:-.05em;background:var(--sg);-webkit-background-clip:text;background-clip:text;color:transparent}.gl .gn span{font-size:14px;color:rgba(255,255,255,.6);line-height:1.35}.gl .gn em{display:block;font-style:normal;font-weight:600;font-size:17px;color:#fff}.gpanel .gl h3{color:#fff}.gpanel .gl .goal{color:rgba(255,255,255,.72)}.gpanel .gl .res{position:relative;z-index:1;border:0;margin-top:26px;padding:18px 20px;border-radius:18px;background:rgba(255,255,255,.08);color:#fff}.gpanel .gl .res small{color:rgba(255,255,255,.6)}.mod{position:relative;overflow:hidden;transition:transform .2s,box-shadow .2s}.mod:before{content:"";position:absolute;left:0;top:0;bottom:0;width:4px;background:var(--c)}.mod:hover{transform:translateY(-3px);box-shadow:0 14px 30px -18px rgba(0,0,0,.35)}@media(max-width:760px){.gtrack{grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 10px}.gline{display:none}.gtrack button{padding:0 16px}.gtrack button span{display:none}.gl .gn b{font-size:60px}}'+'\n</style>')

# ---------- price: CTA buttons + visuals ----------
rep('    <div class="incl"><span>72 заняття на рік</span><span>1 раз на тиждень</span><span id="pt">16:00–19:00</span><span>Групи до 18 учнів</span><span>Платформа MyStat</span><span>Диплом міжнародного зразка</span></div>\n', '    <div class="incl"><span>72 заняття на рік</span><span>1 раз на тиждень</span><span id="pt">16:00–19:00</span><span>Групи до 18 учнів</span><span>Платформа MyStat</span><span>Диплом міжнародного зразка</span></div>\n    <div class="pcta">\n      <div class="pcta-t"><b>Залишились питання?</b><span>Допоможемо обрати формат, корпус і розклад.</span></div>\n      <div class="pcta-b">\n        <a class="pbtn pb-blue" href="#trial">Отримати консультацію</a>\n        <a class="pbtn pb-violet" id="pcontract" href="https://kyiv.itstep.org/contract?studyFormId=1650" target="_blank" rel="noopener">Укласти договір</a>\n        <a class="pbtn pb-dark" href="https://t.me/ITStep_Kiev_2026_bot" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21.5 3.5 2.8 10.7c-.9.4-.9 1.6.1 1.9l4.6 1.5 1.8 5.6c.2.7 1.1.9 1.6.4l2.6-2.4 4.7 3.5c.6.4 1.4.1 1.6-.6l3.2-15.6c.2-1-.7-1.8-1.5-1.5Z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="m7.6 14.1 9.6-6.4-7.3 7.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>Написати в Telegram</a>\n      </div>\n    </div>\n')
rep('</style>', '#price{background:var(--grey)}#price .seg{background:#e4e4ea}#price .price{background:#fff;box-shadow:0 14px 40px -24px rgba(0,0,0,.25);transition:transform .25s,box-shadow .25s}#price .price:hover{transform:translateY(-4px);box-shadow:0 24px 50px -24px rgba(0,0,0,.3)}#price .price.best{background:#1d1d1f;position:relative;overflow:hidden}#price .price.best:before{content:"Найвигідніше";position:absolute;top:0;right:0;font-size:12px;font-weight:600;color:#fff;background:linear-gradient(90deg,#5b6cff,#8e6bff);padding:6px 14px;border-bottom-left-radius:14px}#price .pills span:not(.g){background:#fff}#price .price.best:after{content:"";position:absolute;right:-80px;bottom:-80px;width:220px;height:220px;border-radius:50%;background:linear-gradient(135deg,#5b6cff,#8e6bff);opacity:.25;filter:blur(30px)}#price .incl{margin-top:30px}.pcta{margin-top:36px;background:#fff;border-radius:28px;padding:30px 34px;display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap;text-align:left;box-shadow:0 14px 40px -26px rgba(0,0,0,.25)}.pcta-t b{display:block;font-size:22px;letter-spacing:-.02em}.pcta-t span{color:var(--mute);font-size:15px}.pcta-b{display:flex;gap:12px;flex-wrap:wrap}.pbtn{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:54px;padding:0 26px;border-radius:14px;font-weight:600;font-size:16px;color:#fff;text-decoration:none;transition:transform .2s,filter .2s}.pbtn:hover{transform:translateY(-2px);filter:brightness(1.08)}.pbtn svg{width:20px;height:20px}.pb-blue{background:#4b5ce8}.pb-violet{background:#4b39ed}.pb-dark{background:#1d1d1f}@media(max-width:760px){.pcta{padding:24px 20px}.pcta-b{width:100%}.pbtn{width:100%}}'+'\n</style>')
rep('</body>', "<script>(()=>{const F={wd:1650,we12:1651,we38:43914},a=document.getElementById('pcontract');document.querySelectorAll('#ptoggle button').forEach(b=>b.addEventListener('click',()=>{a.href='https://kyiv.itstep.org/contract?studyFormId='+F[b.dataset.k]}))})()</script>"+'\n</body>')
rep('<p>Найвигідніше</p>', '<p>Одним платежем</p>')
rep('<p class="eyebrow rv" style="color:rgba(255,255,255,.8)">Шлях учня</p>', '')
rep('<img src="img/teen-code.jpg" alt="Підлітки програмують" loading="lazy" style="object-position:65% 40%">', '<img src="img/coding-class.jpg" alt="Учні програмують у комп\'ютерному класі" loading="lazy" style="object-position:50% 55%">')
rep('<img src="img/hands-up-class.jpg" alt="Учні STEP Junior на занятті піднімають руки">', '<img src="img/boys-pc.jpg" alt="Учні STEP Junior разом працюють за комп\'ютером" style="object-position:40% 22%">')
# hero photo full-bleed, no container
rep("frame.style.transform=`scale(${.88+.12*p})`;","")
rep('</style>','.hshot{max-width:none;padding:0;margin-top:72px}.hshot .frame{border-radius:0;aspect-ratio:21/8;transform:none!important}@media(max-width:760px){.hshot{padding:0;margin-top:48px}.hshot .frame{border-radius:0;aspect-ratio:4/3}}\n</style>')
# hero: classroom photo; programming tile: four boys
rep('<img src="img/boys-pc.jpg" alt="Учні STEP Junior разом працюють за комп\'ютером" style="object-position:40% 22%">','<img src="img/class-wide.jpg" alt="Учні STEP Junior на занятті в комп\'ютерному класі" style="object-position:50% 62%">')
rep('<img src="img/coding-class.jpg" alt="Учні програмують у комп\'ютерному класі" loading="lazy" style="object-position:50% 55%"','<img src="img/boys-pc.jpg" alt="Учні програмують у комп\'ютерному класі" loading="lazy" style="object-position:40% 30%"')
# trust photo strip: align with cards, 3 per row, arrows
rep('<div class="strip" aria-label="Фото з занять">','<div class="strip" id="tstrip" aria-label="Фото з занять">')
rep('img/code-screens.jpg" alt="Учні працюють над проєктом" loading="lazy"></figure>\n  </div>\n</section>','img/code-screens.jpg" alt="Учні працюють над проєктом" loading="lazy"></figure>\n  </div>\n  <div class="wrap snav"><button type="button" id="tsprev" aria-label="Попередні фото">‹</button><button type="button" id="tsnext" aria-label="Наступні фото">›</button></div>\n</section>')
rep('</style>','#tstrip{--pad:max(24px,calc((100vw - 1080px)/2 + 24px));padding:0 var(--pad) 4px;scroll-padding:0 var(--pad);margin-top:56px;scroll-behavior:smooth}#tstrip figure{flex:0 0 calc((min(100vw,1080px) - 48px - 40px)/3);scroll-snap-align:start;border-radius:22px;aspect-ratio:4/3.2}.snav{display:flex;justify-content:flex-end;gap:10px;margin-top:20px;padding-bottom:0!important}.snav button{width:44px;height:44px;border-radius:50%;border:1px solid #d9dbe3;background:#fff;font-size:24px;line-height:1;color:#111;cursor:pointer;transition:background .2s,opacity .2s}.snav button:hover{background:#111;color:#fff}.snav button:disabled{opacity:.35;pointer-events:none}@media(max-width:760px){#tstrip figure{flex-basis:78vw;border-radius:18px}}\n</style>')
rep('</body>','<script>(()=>{const s=document.getElementById(\'tstrip\'),p=document.getElementById(\'tsprev\'),n=document.getElementById(\'tsnext\');const st=()=>s.querySelector(\'figure\').offsetWidth+20;const u=()=>{p.disabled=s.scrollLeft<5;n.disabled=s.scrollLeft+s.clientWidth>=s.scrollWidth-5};p.onclick=()=>s.scrollBy({left:-st()});n.onclick=()=>s.scrollBy({left:st()});s.addEventListener(\'scroll\',u,{passive:true});addEventListener(\'resize\',u);u()})()</script>\n</body>')
# gallery: two more photos
rep('<figure><img src="img/teacher-girls.jpg" alt="Викладачка з ученицями" loading="lazy"></figure>','<figure><img src="img/teacher-girls.jpg" alt="Викладачка з ученицями" loading="lazy"></figure>\n    <figure><img src="img/teacher-laptops.jpg" alt="Викладач допомагає учням на занятті" loading="lazy"></figure>')
rep('<figure><img src="img/code-screens.jpg"','<figure><img src="img/laptops-class.jpg" alt="Учні працюють за ноутбуками" loading="lazy"></figure>\n    <figure><img src="img/code-screens.jpg"')
# gallery: big photos, auto marquee
rep('\n  <div class="wrap snav"><button type="button" id="tsprev" aria-label="Попередні фото">‹</button><button type="button" id="tsnext" aria-label="Наступні фото">›</button></div>','')
import re as _re
_m=_re.search(r"<script>\(\(\)=>\{const s=document.getElementById\('tstrip'\).*?</script>\n",s,_re.S);assert _m
s=s.replace(_m.group(0),"<script>(()=>{const s=document.getElementById('tstrip');const t=document.createElement('div');t.className='mq';[...s.children].forEach(f=>t.appendChild(f));[...t.children].forEach(f=>{const c=f.cloneNode(true);c.setAttribute('aria-hidden','true');t.appendChild(c)});s.appendChild(t)})()</script>\n")
rep('</style>','#tstrip{overflow:hidden;padding:0 0 10px;scroll-snap-type:none;margin-top:70px}#tstrip .mq{display:flex;gap:20px;width:max-content;animation:mq 60s linear infinite}#tstrip:hover .mq{animation-play-state:paused}#tstrip figure{flex:0 0 min(78vw,560px);aspect-ratio:4/3;border-radius:28px;margin:0}@keyframes mq{to{transform:translateX(calc(-50% - 10px))}}@media(prefers-reduced-motion:reduce){#tstrip{overflow-x:auto}#tstrip .mq{animation:none}}@media(max-width:760px){#tstrip figure{flex-basis:78vw;border-radius:20px}#tstrip .mq{animation-duration:45s}}\n</style>')
# hero eyebrow as pill
rep('<p class="eyebrow">IT-школа для дітей 1–8 класів</p>','<p class="hpill">Для дітей 1–8 класів</p>')
rep('</style>','.hpill{display:inline-flex;align-items:center;gap:8px;padding:8px 18px;border-radius:999px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.08);color:#fff;font-size:15px;font-weight:600;letter-spacing:.01em;margin:0 0 22px;backdrop-filter:blur(8px)}.hpill:before{content:"";width:8px;height:8px;border-radius:50%;background:linear-gradient(135deg,#5b6cff,#28c2a0)}\n</style>')
rep('href="#program">Програма за класами ›</a>','href="#program">Програма навчання ›</a>')
rep('aria-label="Програма за класами"','aria-label="Програма навчання"')
rep("Так. Ті самі корпуси, викладачі та програма. Змінилася назва: тепер це STEP Junior.","Так. Мала Комп\\'ютерна Академія виросла в STEP Junior: нова назва для програми, яку ми постійно оновлюємо під нові технології та інтереси дітей.")
assert 'WEF' not in s, 'WEF left'
open('index.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
