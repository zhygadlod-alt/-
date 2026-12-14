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
    '<p class="lead">Щороку учні створюють власні ігри, роботів, мультфільми й сайти та працюють зі штучним інтелектом.</p>')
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
rep('<h2 class="rv">Творці,<br>а не скролери.</h2>', '<h2 class="rv">Вісім років.<br>Вісім рівнів.</h2>')
rep('<p class="lead rv d1">Щороку — новий рівень і власний проєкт. Ось шлях дитини з 1 по 8 клас.</p>',
    '<p class="lead rv d1">Щороку дитина опановує нові технології, розвиває навички та проходить шлях від Дослідника до Інженера.</p>')

rep('<p class="eyebrow rv" style="color:rgba(255,255,255,.8)">Що дитина вмітиме</p>','<p class="eyebrow rv" style="color:rgba(255,255,255,.8)">Шлях учня</p>')
# ---------- path ----------
rep('<h3>Мислить алгоритмами</h3><p>Складає перші програми через гру, оживляє робота LEGO і знає, що AI теж помиляється.</p><div class="res"><span>Створює</span>мультфільм і робота, що виконує його програму</div>',
    '<h3>Мислить алгоритмами</h3><p>Складає перші програми через гру у ScratchLab і Minecraft, збирає роботів LEGO та оживлює власних персонажів.</p><div class="res"><span>Створює</span>мультфільм і робота, що виконує його програму</div>')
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
    '<span>Групи до 18 учнів</span><span>Платформа MyStat</span><span>Диплом міжнародного зразка</span><span>Генератори та автономне опалення</span>')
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


# ---------- bleed: soft blur behind text ----------
rep('<div class="wrap">\n    <p class="eyebrow rv" style="color:rgba(255,255,255,.8)">Шлях учня</p>',
    '<div class="wrap"><div class="glass">\n    <p class="eyebrow rv" style="color:rgba(255,255,255,.8)">Шлях учня</p>')
rep('від Дослідника до Інженера.</p>\n  </div>\n</section>', 'від Дослідника до Інженера.</p>\n  </div></div>\n</section>')
rep('</style>', '.bleed:after{content:\"\";position:absolute;left:0;right:0;bottom:0;height:100%;z-index:1;pointer-events:none;background:linear-gradient(to top,rgba(0,0,0,.35),rgba(0,0,0,.15) 60%,transparent);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);-webkit-mask-image:linear-gradient(to top,#000 62%,transparent 92%);mask-image:linear-gradient(to top,#000 62%,transparent 92%)}\n@media(min-width:901px){.bleed:after{background:linear-gradient(to right,rgba(0,0,0,.35),transparent 70%);-webkit-mask-image:linear-gradient(to right,#000 55%,transparent 80%),linear-gradient(to top,#000 62%,transparent 92%);-webkit-mask-composite:source-in;mask-image:linear-gradient(to right,#000 55%,transparent 80%),linear-gradient(to top,#000 62%,transparent 92%);mask-composite:intersect}}\n.bleed .glass{max-width:none}\n.bleed .glass .lead{max-width:860px}\n</style>')

# ---------- AI -> ШІ in remaining body copy (nav, alt texts handled above) ----------
assert 'WEF' not in s, 'WEF left'
open('index.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
