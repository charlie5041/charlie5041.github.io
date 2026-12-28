#!/usr/bin/env python3
"""Writes the English and Chinese pages. Run: python3 build.py"""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
G = 'https://github.com/charlie5041'
SITE = 'https://charlie5041.github.io/'
ALT = {
 'baby-home': ('BabyCalendar home screen with time since the last feed and today’s timeline', '抱寶首頁，顯示距離上次餵奶的時間與今天的時間軸'),
 'baby-growth': ('Weight plotted against the WHO growth bands', '體重與 WHO 成長曲線對照'),
 'baby-vaccine': ('Vaccine schedule with due and overdue doses', '疫苗時程，列出可以打與逾期的劑次'),
 'baby-add': ('Quick add sheet for a 150 cc feed', '快速新增一筆 150 cc 的餵奶紀錄'),
 'trip-overview': ('Trip overview with an illustrated cover', '旅程總覽與插畫封面'),
 'trip-expenses': ('Shared expenses grouped by day', '依日期整理的共同花費'),
 'weather-rain': ('Rainy forecast for Fukuoka with ten days ahead', '福岡下雨天的十日預報'),
 'weather-tainan': ('Cloudy forecast for Tainan with ten days ahead', '臺南陰天的十日預報'),
 'serve-games': ('Volleyball games open for sign-up, with fee, net height and level', '可報名的排球臨打場次，列出費用、網高與程度'),
 'serve-calendar': ('Venue calendar for owners, by month', '館主使用的場館月曆'),
 'serve-templates': ('Weekday schedule templates for a venue', '場館的平日時段模板'),
 'serve-signup': ('Sign-up screen with the rules, a consent box and the total', '報名頁，列出須知、同意勾選框與總金額'),
 'weather-rides': ('Ride totals and tyre wear', '騎乘統計與輪胎保養'),
}
# slug, class, title, dates, one line, supporting line, images on the home page
WORK = [
 ('babycalendar', 'baby', ('BabyCalendar', '抱寶'), ('Jul 2026 – present', '2026/07 – 至今'),
  ('One record book for everyone who looks after the baby.', '照顧寶寶的每個人，共用同一本紀錄。'),
  ('148 merged pull requests, over 1,000 automated tests, and a Claude review on pull requests.', '已合併 148 個 PR，自動化測試超過 1,000 項，並由 Claude 審查 PR。'),
  ['baby-growth', 'baby-add']),
 ('weather', 'weather', ('一路晴, a weather app for the road', '一路晴'), ('Oct 2026 – present', '2026/10 – 至今'),
  ('The weather at each point of your route, at the time you will get there.', '路線上每一段的天氣，照你抵達的時間來算。'),
  ('Rain and speed camera warnings by voice, ride tracking and Android Auto. About 250 tests.', '以語音提醒降雨與測速照相，記錄騎乘足跡，並支援 Android Auto。約 250 項測試。'),
  ['weather-rain', 'weather-tainan']),
 ('tripshare', 'trip', ('同遊 TripShare', '同遊 TripShare'), ('Nov 2026 – present', '2026/11 – 至今'),
  ('Plan a trip together, and settle up to the last dollar.', '一起排行程、一起記帳，連一塊錢都算得清楚。'),
  ('Splits expenses across currencies on Android and the web, from one codebase. Over 80 tests.', 'Android 與網頁共用一套程式碼，支援多幣別分帳。測試超過 80 項。'),
  ['trip-overview', 'trip-expenses']),
 ('serve', 'serve', ('Serve', '發球 Serve'), ('Oct 2025 – present', '2025/10 – 至今'),
  ('Volleyball venue booking, built with a team.', '和團隊一起開發的排球場地預約服務。'),
  ('I am one of several developers, working on the Android app and the web platform.', '我是團隊開發者之一，參與 Android App 與網頁平台。'), ['serve-calendar', 'serve-games']),
]
SERVE_PARTS = [
 (('Android app', 'Android App'), ('Booking, ECPay payments, push notifications, and text in English and Chinese', '預約流程、綠界金流、推播通知與中英雙語')),
 (('Web platform', '網頁平台'), ('Coaching courses, and access control for owners and staff', '教練課功能，以及館主與員工的權限控管')),
 (('Checks', '自動檢查'), ('The first CI for the web platform, set up with Claude Code', '用 Claude Code 為網頁平台建立第一套 CI')),
 (('Claude skill', 'Claude skill'), ('Claude looks for an existing React component before writing a new one', '讓 Claude 先找現有的 React 元件，再考慮新寫')),
]
BUG = (('A bug Claude caught in review', 'Claude 在審查時抓到的錯誤'),
 ('In BabyCalendar, editing a nursing record that had no milk amount would have silently saved an invented one. The review I set up on pull requests flagged it before merge.', '在抱寶中，編輯一筆沒有奶量的親餵紀錄，會悄悄存進一個不存在的數字。我為 PR 設定的自動審查，在合併前就指出這個問題。'),
 ('Fixed, covered by a new test, then merged.', '修正並補上測試後才合併。'))
SOLO = ('Personal project, built with Claude Code', '個人專案，以 Claude Code 開發')
CLAUDE = ('How Claude was used', '如何使用 Claude')
PROBLEM = ('The problem', '要解決的問題')
BUILT = ('What it does', '它做什麼')
# sections: (heading, paragraphs, optional block); gallery: (image, caption, marked area in % or None)
CASE = {
 'babycalendar': dict(role=SOLO, stack='Flutter, Kotlin Multiplatform, Firebase, GitHub Actions', repo=None,
  gallery=[('baby-home', ('Speak one sentence, get one entry per event', '說一句話，拆成一筆筆紀錄'), (3, 90.6, 76, 8.4)),
           ('baby-growth', ('Growth against the WHO bands', '對照 WHO 百分位的成長曲線'), (6, 53, 88, 31)),
           ('baby-vaccine', ('Doses dated from the birth date', '依出生日期排出的疫苗時程'), (4, 14, 92, 9))],
  note=('Screens use the app’s built-in sample data.', '畫面使用 App 內建的示範資料。'),
  sections=[
   (PROBLEM, [('Several people look after one baby, each with their own phone. Records kept on one phone never reached the others, so nobody had the whole day in view.', '照顧寶寶的人不只一個，每個人各拿一支手機。紀錄只留在自己的手機裡，沒有人看得到完整的一天。')]),
   (BUILT, [('A record logged on one phone appears on the others within seconds, and logging still works offline. Mandarin voice input handles feeds, naps and nappies when hands are full. Home screen widgets log a feed without opening the app.', '一支手機記下的紀錄，幾秒內就會出現在其他手機上，沒有網路時也能記。騰不出手時，用中文說一句就能記下餵奶、睡眠與尿布。桌面小工具不用打開 App 也能記一筆。'),
     ('It also covers growth curves, Taiwan’s vaccine schedule, a family diary and Excel export.', '另外還有成長曲線、臺灣的疫苗時程、家庭日記與 Excel 匯出。')]),
   (('One decision: no sync engine of my own', '一個決定：不自己寫同步'), [('The spec compares three options: Firestore, a self-hosted server, and syncing files through cloud storage. Writing sync by hand means handling retries, duplicates and conflicts, and the bugs there look like records quietly disappearing.', '規格裡比較了三種做法：Firestore、自架伺服器，以及用雲端硬碟同步檔案。自己寫同步，就得處理重試、重複與衝突，而這類錯誤的表現往往是紀錄默默不見。'),
     ('Firestore became the single source of data. The first version had no server code, so security rules decide who may join a family, and those rules have their own tests.', '最後以 Firestore 作為唯一的資料來源。第一版沒有伺服器程式，所以由安全規則決定誰能加入家庭，這些規則也有自己的測試。')]),
   (CLAUDE, [('The repository keeps 37 written specs and plans. Claude Code works from them, CI runs the tests, and a Claude Code GitHub Action has run 133 pull request reviews since November 2026.', '程式庫裡保存了 37 份規格與計畫，Claude Code 依照它們實作，CI 執行測試。2026 年 11 月起，Claude Code GitHub Action 已執行 133 次 PR 審查。')], 'bug')]),
 'weather': dict(role=SOLO, stack='Kotlin, Jetpack Compose, Firebase, Android Auto', repo='weather_android',
  gallery=[('weather-rain', ('The background follows the weather', '背景隨天氣變化'), None),
           ('weather-tainan', ('Hour by hour, then ten days', '先看逐時，再看十日'), (3, 28, 94, 20)),
           ('weather-rides', ('Ride totals and tyre wear', '騎乘統計與輪胎保養'), None)], note=None,
  sections=[
   (PROBLEM, [('A city forecast says little to someone on a scooter. What matters is whether it will rain where you will be in forty minutes.', '對騎機車的人來說，只看一個城市的預報幫助不大。重要的是四十分鐘後，你騎到的地方會不會下雨。')]),
   (BUILT, [('The app samples points along a route and checks each one at the time you should pass it. It compares departure times and marks one that is clearly drier. For trips leaving within the hour, it uses the Central Weather Administration’s radar rainfall forecast.', 'App 沿路線取點，依預計經過的時間查每一點的天氣，並比較不同出發時間，標出明顯比較不會淋雨的那一個。一小時內出發時，改用中央氣象署的雷達降雨預報判斷。'),
     ('During a ride it speaks up about rain and speed cameras ahead. Recorded rides stay on the phone, and a shared ride card hides the route around home.', '騎乘中會用語音提醒前方降雨與測速照相。足跡只存在手機裡，分享時會藏起住家附近的路線。')]),
   (('One decision: when to stay quiet', '一個決定：什麼時候不要提醒'), [('Warnings about cameras on the other side of the road teach people to ignore warnings. A camera counts only within 60 metres of the route, and only if it faces within 75 degrees of your direction.', '如果連對向車道的測速照相都提醒，使用者很快就會忽略提醒。照相要離路線 60 公尺內，而且拍攝方向與行進方向相差不到 75 度，才會提醒。'),
     ('An elevated road can run directly above a street, so the app also compares road names to tell the two levels apart. When the data is unclear, it keeps the warning.', '高架道路常常就在平面道路正上方，所以 App 也會比對路名來分辨上下層。資料看不清楚時，就保留提醒。')]),
   (CLAUDE, [('I built it with Claude Code. About 250 tests cover the route, camera and rain logic, and screenshot tests render the screens with made-up data. On development branches CI also prints small screenshots into its log, so layout can be checked without downloading files.', '這個 App 以 Claude Code 開發。約 250 項測試涵蓋路線、測速照相與降雨邏輯，畫面截圖測試則用假資料產生畫面。開發分支的 CI 也會把縮小的截圖印在紀錄裡，不必下載檔案就能檢查排版。')])]),
 'tripshare': dict(role=SOLO, stack='Kotlin Compose Multiplatform, Firebase', repo='sharetrip',
  gallery=[('trip-overview', ('Flights, stays and lists in one place', '航班、住宿與清單放在一起'), None),
           ('trip-expenses', ('Total and share per person', '總花費與每人分攤'), (3, 6.4, 94, 14.6))], note=None,
  sections=[
   (PROBLEM, [('On a group trip the plan, the bookings and the money tend to sit in different places, and the currencies change along the way.', '一群人出遊時，行程、訂位和花費常常散在不同地方，途中還會換幣別。')]),
   (BUILT, [('Friends join with an invite code and pick their name from the list. Everyone shares the itinerary, flights, stays, checklists and expenses, and the app suggests who should pay whom at the end.', '朋友用邀請碼加入，從名單選自己的名字。行程、航班、住宿、清單與花費全部共用，最後由 App 建議誰該轉多少錢給誰。'),
     ('Android and the web run from one Kotlin codebase. iPhone users add the web version to their home screen.', 'Android 與網頁共用一套 Kotlin 程式碼，iPhone 使用者把網頁版加到主畫面即可。')]),
   (('One decision: money is never a decimal', '一個決定：金額不用小數儲存'), [('Decimals drift when added up. Every amount is stored as a whole number of the currency’s smallest unit, and the exchange rate is fixed when the expense is recorded.', '小數加總會產生誤差，所以每一筆金額都以該幣別最小單位的整數儲存，匯率也在記帳當下固定。'),
     ('When a split does not divide evenly, the leftover units go to the people who were rounded down the most.', '除不盡的時候，剩下的單位會分給被捨去最多的人。')], 'split'),
   (CLAUDE, [('A written spec sets the scope and the data model, and lists what is left out. Claude Code built the app from it, with over 80 tests that use made-up data only.', '一份書面規格訂出範圍與資料模型，也列出不做的項目。Claude Code 依規格實作，並寫了超過 80 項測試，全部使用假資料。')])]),
 'serve': dict(role=('Team side project, one of several developers', '團隊副業專案，開發者之一'), stack='Kotlin, Jetpack Compose, Django, React', repo=None,
  gallery=[('serve-games', ('A full game with a waitlist, in the Android app', 'Android App：額滿的場次可以候補'), (4, 67.2, 92, 5)),
           ('serve-signup', ('Agree to the rules and see the total before signing up', 'Android App：先同意須知、看到總金額再報名'), None),
           ('serve-calendar', ('Web platform: the month at a venue', '網頁平台：場館的月曆'), None),
           ('serve-templates', ('Web platform: schedule templates for weekdays', '網頁平台：平日時段模板'), None)],
  note=('Screens show the team’s product, not my work alone. Addresses and settings are hidden.', '畫面是團隊共同開發的產品，並非全由我完成。地址與場館設定已遮住。'),
  sections=[
   (('The product', '產品'), [('Players find a court and book a place in a game. Venue owners and their staff manage schedules and bookings from a web platform.', '球友找場地、報名臨打，館主與員工則在網頁平台管理場次與預約。')]),
   (('My part', '我負責的部分'), [], 'parts'),
   (('One decision: make Claude look first', '一個決定：讓 Claude 先找再寫'), [('An AI assistant can easily write another version of a component the team already has. I created a Claude skill that makes it search the existing React components first, then reuse or extend a close match.', 'AI 助理很容易把團隊已經有的元件再寫一份。我建立了一個 Claude skill，要求它先搜尋現有的 React 元件，找到相近的就重用或擴充。')]),
   (CLAUDE, [('I used Claude Code to add coaching courses and to set up the first CI. The checks cover the backend tests, database migrations on an empty database, and the builds of both front ends. A pull request runs only the checks for the parts it touches.', '我用 Claude Code 加入教練課功能，並建立第一套 CI。檢查包含後端測試、在空資料庫上執行 migration，以及兩個前端的建置。PR 只會執行有改到的部分。')])]),
}
STEPS = [
 (('Spec and plan', '規格與計畫'), ('I agree the behaviour in writing before any code.', '動手寫程式前，先把行為寫清楚。')),
 (('Claude implements', 'Claude 實作'), ('Claude Code writes the change and its tests on a separate branch.', 'Claude Code 在獨立分支上寫程式與測試。')),
 (('Automated checks', '自動檢查'), ('CI runs the tests, and a Claude Code GitHub Action reviews the pull request.', 'CI 執行測試，Claude Code GitHub Action 審查 PR。')),
 (('I decide', '由我決定'), ('Each finding gets a fix or a reason it is wrong. Then I merge.', '每一項審查意見都要修正，或說明為什麼不成立，然後由我合併。'))]
SKILLS = [
 (('Development', '開發'), [
  ('Claude Code, Claude Code GitHub Actions, custom skills, spec-driven development', 'Claude Code、Claude Code GitHub Actions、自訂 skill、規格驅動開發'),
  ('Python, C++, Kotlin, Dart, Flutter, Jetpack Compose, Firebase, Django',) * 2,
  ('PyTorch, OpenCV, scikit-learn, NumPy, object detection, segmentation, anomaly detection, OCR', 'PyTorch、OpenCV、scikit-learn、NumPy、物件偵測、影像分割、異常檢測、OCR')]),
 (('Languages', '語言'), [('Chinese (native), English (conversational)', '中文（母語）、英文（可對話）')])]

# Steps of each scroll card on the home page: (image, caption, marked area in % or None)
BEATS = {
 'babycalendar': CASE['babycalendar']['gallery'],
 'weather': [
  ('weather-rain', ('The background follows the weather', '背景隨天氣變化'), None),
  ('weather-tainan', ('Hour by hour, then ten days', '先看逐時，再看十日'), (3, 28, 94, 20))],
 'tripshare': [
  ('trip-overview', ('The whole trip in one place', '整趟旅程放在一起'), None),
  ('trip-overview', ('Bring in a plan from a spreadsheet', '從試算表匯入現有的行程'), (3, 75, 94, 13.6)),
  ('trip-expenses', ('Total and share per person', '總花費與每人分攤'), (3, 6.4, 94, 14.6))],
 'serve': [
  ('serve-games', ('Android app: a full game has a waitlist', 'Android App：額滿的場次可以候補'), (4, 67.2, 92, 5)),
  ('serve-signup', ('Android app: agree to the rules, see the total', 'Android App：先同意須知、看到總金額'), (4, 83.5, 92, 15.5)),
  ('serve-calendar', ('Web platform: the month at a venue', '網頁平台：場館的月曆'), None),
  ('serve-templates', ('Web platform: templates for weekdays', '網頁平台：平日時段模板'), None)],
}

ICON = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%2312303f'/%3E%3Cpath d='M7 13V7h6M19 7h6v6M25 19v6h-6M13 25H7v-6' fill='none' stroke='%23e39a00' stroke-width='3'/%3E%3C/svg%3E"


WIDE = {'serve-calendar', 'serve-templates'}  # web pages, shown without a phone frame


def size(name):
    if name in WIDE:
        return 1200, 600
    return (540, 635) if name == 'weather-rides' else (640, 1268)


def render(z, slug=None):
    """One page. z is 0 for English, 1 for Chinese."""
    def t(pair): return pair[z]
    up = '../' * (z + bool(slug))           # to the site root
    home = '../index.html' if slug else ''  # to this language's home page
    sub = f'{slug}/' if slug else ''
    other = up + ('' if z else 'zh/') + sub + 'index.html'

    def phone(name, mark=None, eager=False):
        w, h = size(name)
        frame = 'screen' if name in WIDE else 'phone'
        m = '<i class="mark" style="left:%s%%;top:%s%%;width:%s%%;height:%s%%"></i>' % mark if mark else ''
        lazy = '' if eager else ' loading="lazy"'
        return f'<div class="{frame}"><img src="{up}img/{name}.jpg" width="{w}" height="{h}" alt="{t(ALT[name])}"{lazy}>{m}</div>'

    parts = '<dl class="parts">' + ''.join(f'<div><dt>{t(a)}</dt><dd>{t(b)}</dd></div>' for a, b in SERVE_PARTS) + '</dl>'
    label = t(('Simplified code with the faulty line marked', '簡化後的程式碼，已標出有問題的那一行'))
    code = f'<pre class="code" aria-label="{label}">onRecord(\n  <span class="hit">milkMl: ml.toDouble()</span>\n)</pre>'
    split = f'<figure class="split"><p>100 = 34 + 33 + 33</p><figcaption>{t(("100 TWD shared by three people", "三個人分 100 元"))}</figcaption></figure>'
    bug = f'<div class="bug">{code}<div><h3>{t(BUG[0])}</h3><p>{t(BUG[1])}</p><p class="fixed">{t(BUG[2])}</p></div></div>'

    def scene(slug):
        """Devices and captions for one scroll card. data-from and data-to are the steps a part shows in."""
        beats, devices = BEATS[slug], []    # a device is [is it a web page, its (step, image, mark) list]
        for i, (name, _, mark) in enumerate(beats):
            if not devices or devices[-1][0] != (name in WIDE):
                devices.append([name in WIDE, []])
            devices[-1][1].append((i, name, mark))
        live = ''
        for wide, steps in devices:
            first, last = steps[0][0], steps[-1][0]
            inner, seen = '', set()
            for i, name, mark in steps:
                w, h = size(name)
                if name not in seen:        # an image stays under the ones that follow it
                    seen.add(name)
                    inner += f'<img src="{up}img/{name}.jpg" width="{w}" height="{h}" alt="{t(ALT[name])}" data-from="{i}" data-to="{last}">'
            for i, name, mark in steps:
                if mark:
                    inner += '<i class="mark" data-from="%d" data-to="%d" style="left:%s%%;top:%s%%;width:%s%%;height:%s%%"></i>' % ((i, i) + mark)
            live += f'<div class="device {"screen" if wide else "phone"}" data-from="{first}" data-to="{last}"><div class="glass">{inner}</div></div>'
        caps = '<ol class="beats">' + ''.join(f'<li data-from="{i}" data-to="{i}">{t(b[1])}</li>' for i, b in enumerate(beats)) + '</ol>'
        return len(beats), f'<div class="live">{live}</div>', caps

    if slug:
        i = [w[0] for w in WORK].index(slug)
        w, c, nxt = WORK[i], CASE[slug], WORK[(i + 1) % len(WORK)]
        extra = {'bug': bug, 'split': split, 'parts': parts}
        secs = ''.join(
            f'<section class="wrap part"><h2>{t(s[0])}</h2><div>' + ''.join(f'<p>{t(p)}</p>' for p in s[1])
            + (extra[s[2]] if len(s) > 2 else '') + '</div></section>\n' for s in c['sections'])
        gal = ''
        if c['gallery']:
            gal = '<div class="gallery wrap">' + ''.join(
                f'<figure{" class=wide" if n in WIDE else ""}>{phone(n, m, True)}<figcaption>{t(cap)}</figcaption></figure>' for n, cap, m in c['gallery']) + '</div>'
            if c['note']:
                gal += f'<p class="wrap note">{t(c["note"])}</p>'
        repo = f'<a href="{G}/{c["repo"]}">{t(("View on GitHub", "在 GitHub 查看"))}</a>' if c['repo'] else t(('Private repository', '私有程式庫'))
        facts = [(('Role', '角色'), t(c['role'])), (('Dates', '時間'), t(w[3])), (('Built with', '技術'), c['stack']), (('Code', '程式碼'), repo)]
        title = t((f'{w[2][0]}, built with Claude Code', f'{w[2][1]}｜用 Claude Code 開發'))
        desc = t(w[4])
        nx = t(('Next project', '下一個作品'))
        main = f'''<header class="case-top {w[1]}"><div class="wrap"><h1>{t(w[2])}</h1><p class="lead">{t(w[4])}</p>
<dl class="facts">{''.join(f'<div><dt>{t(a)}</dt><dd>{b}</dd></div>' for a, b in facts)}</dl></div>{gal}</header>
{secs}<nav class="next {nxt[1]}" aria-label="{nx}"><a class="wrap" href="../{nxt[0]}/index.html"><span>{nx}</span><b>{t(nxt[2])}</b></a></nav>'''
    else:
        title = t(('Charlie, apps built with Claude Code', 'Charlie｜用 Claude Code 開發的作品'))
        desc = t(('Charlie’s portfolio: apps built and checked with Claude Code.', 'Charlie 的作品集：以 Claude Code 開發並把關的 App。'))
        more = t(('Read how it was built', '看看怎麼做的'))
        bands = ''
        for s, cl, name, when, line, pts, imgs in WORK:
            art = f'<div class="art{" duo" if imgs[0] in WIDE else ""}">' + ''.join(phone(n) for n in imgs) + '</div>'
            steps, live, caps = scene(s)
            bands += (f'<article class="band scene {cl}" style="--steps:{steps}"><div class="wrap"><div class="say"><h3>{t(name)}</h3><p class="line">{t(line)}</p>{caps}<p class="pts">{t(pts)}</p>'
                      f'<p class="go"><a href="{s}/index.html">{more}<span class="sr">{t((": ", "："))}{t(name)}</span></a></p></div>{art}{live}</div></article>\n')
        skills = ''.join(f'<article class="row"><h3>{t(a)}</h3><div>' + ''.join(f'<p>{t(x)}</p>' for x in xs) + '</div></article>\n' for a, xs in SKILLS)
        main = f'''<header class="hero"><div class="wrap"><div><h1>{t(('Apps I built with Claude Code', '<span>我用 Claude Code</span> <span>做出來的 App</span>'))}</h1>
<p class="lead">{t(('I’m Charlie, a software engineer in Taiwan. I direct Claude through specs, tests and reviews to ship software.', '我是 Charlie，在臺灣的軟體工程師。我用規格、測試與審查帶著 Claude 交付軟體。'))}</p>
<p>{t(('Working remotely, UTC+8.', '可遠端工作，時區 UTC+8。'))}</p>
<p class="cue">{t(('Marked on the phone: say “fed 120 at seven, wet nappy” in Mandarin, and BabyCalendar turns it into separate entries.', '手機上框起來的按鈕：說「七點餵奶120，有尿布」，抱寶就會拆成一筆筆紀錄。'))}</p></div>
<div class="trio">{phone('trip-overview', None, True)}{phone('baby-home', (3, 90.6, 76, 8.4), True)}{phone('weather-rain', None, True)}</div></div></header>
<section id="work" aria-labelledby="w"><h2 id="w" class="wrap">{t(('Work', '作品'))}</h2>
{bands}</section>
<section class="wrap sec" id="how"><h2>{t(('How I work with Claude', '我如何與 Claude 合作'))}</h2><ol class="steps">{''.join(f'<li><b>{t(a)}</b>{t(b)}</li>' for a, b in STEPS)}</ol>{bug}</section>
<section class="wrap sec" id="skills"><h2>{t(('Skills', '技能'))}</h2>{skills}</section>'''
    return f'''<!DOCTYPE html>
<html lang="{t(('en', 'zh-Hant'))}">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="alternate" hreflang="en" href="{SITE}{sub}">
<link rel="alternate" hreflang="zh-Hant" href="{SITE}zh/{sub}">
<link rel="icon" href="{ICON}">
<link rel="stylesheet" href="{up}style.css">{'' if slug else f'<script src="{up}scroll.js" defer></script>'}
</head>
<body>
<nav class="wrap top" aria-label="{t(('Main', '主選單'))}"><a class="me" href="{home or 'index.html'}">Charlie</a><a href="{home}#work">{t(('Work', '作品'))}</a><a href="{home}#skills">{t(('Skills', '技能'))}</a><a href="#contact">{t(('Contact', '聯絡'))}</a><a href="{other}" lang="{t(('zh-Hant', 'en'))}">{t(('中文', 'English'))}</a></nav>
<main>
{main}
</main>
<footer id="contact"><div class="wrap"><h2>{t(('Contact', '聯絡'))}</h2><p><a href="{G}">github.com/charlie5041</a></p></div></footer>
</body>
</html>
'''


for z in (0, 1):
    for slug in [None] + [w[0] for w in WORK]:
        folder = os.path.join(ROOT, *(['zh'] if z else []), *([slug] if slug else []))
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(render(z, slug))
