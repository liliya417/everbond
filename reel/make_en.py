# Builds reel_en.html (English version) from reel.html by translating cues, sync words and on-screen labels.
import re, json
s = open('reel.html', encoding='utf-8').read()

CUES = [
 ["Here are three things a woman should do","if she depends completely on her husband."],
 ["Especially if you have kids","and nowhere else to go."],
 ["First."],
 ["Save at least","three months of living expenses."],
 ["Mortgage or rent, food, utilities, car."],
 ["Why?","If he leaves or something happens to him,"],
 ["you'll have three months","to get back on your feet.","Not three days."],
 ["Second."],
 ["This semester, sign up","for at least one class."],
 ["Where? Your local community college.","It's affordable."],
 ["Or take it online, from home."],
 ["Where do you start?","With classes that don't expire.","Math, English, art."],
 ["Save biology and chemistry for last.","For medical programs,","they often expire after five years."],
 ["Choose a career in healthcare.","It's always needed."],
 ["I've been a nurse for twenty years.","No one can take your profession away."],
 ["Third."],
 ["Almost nobody talks about this."],
 ["Together, get life insurance","on your husband."],
 ["But you must be the owner.","Not just the beneficiary.","The owner."],
 ["Why? If he dies,","the money comes to you.","You can pay for the house","and raise your kids."],
 ["And if he leaves?","He can't cancel the policy","or take you off it.","Because it's yours."],
 ["And if something happens to him later,","there's no more child support.","But the insurance stays."],
 ["How much does it cost?","For a healthy, non-smoking man of forty,","a one million dollar policy for twenty years","usually costs fifty to a hundred dollars a month."],
 ["This isn't about distrust.","It's about your kids."],
 ["Follow me.","I help women protect themselves."],
]
blocks = list(re.finditer(r"cues:\[[^\]]*\]", s))
assert len(blocks) == len(CUES)
for m, c in reversed(list(zip(blocks, CUES))):
    s = s[:m.start()] + "cues:" + json.dumps(c, ensure_ascii=False) + s[m.end():]

AT = {"0,'Ипотека'":"0,'Mortgage'","0,'биологию'":"0,'biology'","0,'ближайшем'":"0,'local'","0,'владелицей'":"0,'must'",
"0,'вместе'":"0,'Together,'","0,'двадцать'":"0,'twenty'","0,'дети'":"0,'kids'","0,'дома.'":"0,'home.'","0,'еда,'":"0,'food,'",
"0,'конец.'":"0,'last.'","0,'машина.'":"0,'car.'","0,'минимум'":"0,'least'","0,'никто'":"0,'nobody'","0,'свет,'":"0,'utilities,'",
"0,'ты.'":"0,'owner.'","0,'химию'":"0,'chemistry'","1,'Здоровому'":"1,'healthy,'","1,'встать'":"1,'get'","1,'детей.'":"1,'kids.'",
"1,'зависит'":"1,'depends'","1,'курс.'":"1,'class.'","1,'мужа.'":"1,'husband.'","1,'не'":"1,'no'","1,'некурящему'":"1,'non-smoking'",
"1,'один'":"1,'one'","1,'отменить'":"1,'cancel'","1,'переехать'":"1,'go.'","1,'случится,'":"1,'happens'","1,'сорока'":"1,'forty,'",
"1,'тебе.'":"1,'you.'","1,'уйдёт'":"1,'leaves'","2,'Математика,'":"2,'Math,'","2,'английский,'":"2,'English,'","2,'вычеркнуть'":"2,'take'",
"2,'двадцать'":"2,'twenty'","2,'искусство.'":"2,'art.'","2,'миллион'":"2,'million'","2,'останется.'":"2,'stays.'","2,'пять'":"2,'five'",
"2,'сгорают'":"2,'expire'","3,'месяц.'":"3,'month.'","3,'твоя.'":"3,'yours.'"}
for k, v in AT.items():
    assert ("at(" + k + ")") in s, k
    s = s.replace("at(" + k + ")", "at(" + v + ")")

LABELS = [  # quoted string literals, longest/most specific first
 ("'3 ВЕЩИ'","'3 THINGS'"),("'которые должна сделать женщина'","'every woman should do'"),("'МИНИМУМ'","'AT LEAST'"),
 ("'3 МЕСЯЦА'","'3 MONTHS'"),("'Ипотека / аренда'","'Mortgage / rent'"),("'Еда'","'Food'"),("'Свет'","'Utilities'"),("'Машина'","'Car'"),
 ("'× 3 месяца'","'× 3 months'"),("'МЕСЯЦА'","'MONTHS'"),("'ДНЯ'","'DAYS'"),
 ("'ПЕРВОЕ','Финансовая подушка'","'FIRST','Emergency fund'"),("'ВТОРОЕ','Учёба и профессия'","'SECOND','Education & career'"),
 ("'ТРЕТЬЕ','Страховка жизни'","'THIRD','Life insurance'"),
 ("'ЭТОТ СЕМЕСТР'","'THIS SEMESTER'"),("'КУРС'","'CLASS'"),("'КОЛЛЕДЖ'","'COLLEGE'"),("'$ недорого'","'$ affordable'"),
 ("'ОНЛАЙН-КУРС'","'ONLINE CLASS'"),("'ИЗ ДОМА'","'FROM HOME'"),("'С ЧЕГО НАЧАТЬ?'","'WHERE TO START?'"),
 ("'✓ НЕ СГОРАЮТ'","'✓ NEVER EXPIRE'"),("'Математика'","'Math'"),("'Английский'","'English'"),("'Искусство'","'Art'"),
 ("'начни с базовых предметов'","'start with the basics'"),("'Биология'","'Biology'"),("'Химия'","'Chemistry'"),
 ("'→ В КОНЦЕ'","'→ AT THE END'"),("'ЛЕТ'","'YEARS'"),("'НУЖНА ВСЕГДА'","'ALWAYS NEEDED'"),("'Тсс…'","'Shhh…'"),
 ("'СЕКРЕТ'","'SECRET'"),("'СТРАХОВКА ЖИЗНИ'","'LIFE INSURANCE'"),("'ПОЛИС СТРАХОВАНИЯ'","'LIFE INSURANCE'"),("'ЖИЗНИ'","'POLICY'"),
 ("'Застрахованный','Муж'","'Insured','Husband'"),("'Получатель','Ты'","'Beneficiary','You'"),("'Владелец','ТЫ'","'Owner','YOU'"),
 ("'ВЛАДЕЛИЦА'","'OWNER'"),("'Владелец: ТЫ'","'Owner: YOU'"),("'ПОЛИС'","'POLICY'"),("'ТВОЯ'","'YOURS'"),
 ("'Алименты'","'Child support'"),("'Страховка'","'Insurance'"),("'ОСТАЁТСЯ ✓'","'STAYS ✓'"),("'СКОЛЬКО СТОИТ?'","'HOW MUCH?'"),
 ("'♥ здоров'","'♥ healthy'"),("'не курит'","'non-smoker'"),("'сумма'","'coverage'"),("'срок'","'term'"),("'20 лет'","'20 years'"),
 ("'в месяц'","'per month'"),("'$1 000 000'","'$1,000,000'"),("'*ориентировочно; цена зависит от здоровья, возраста и страховой компании'","'*estimate; actual price depends on health, age and insurer'"),
 ("'НЕ ПРО НЕДОВЕРИЕ'","'NOT ABOUT DISTRUST'"),("'ПРО ДЕТЕЙ'","'ABOUT THE KIDS'"),("'ПОДПИСАТЬСЯ'","'FOLLOW'"),("'✓ ВЫ С НАМИ'","'✓ FOLLOWING'"),
 ("'СОВЕТ 1 ИЗ 3'","'TIP 1 OF 3'"),("'СОВЕТ 2 ИЗ 3'","'TIP 2 OF 3'"),("'СОВЕТ 3 ИЗ 3'","'TIP 3 OF 3'"),
]
for a, b in LABELS:
    assert a in s, a
    s = s.replace(a, b)
s = s.replace('<html lang="ru">','<html lang="en">').replace('<title>Рилс: 3 вещи для финансовой защиты женщины</title>','<title>Reel: 3 things for a woman\'s financial safety</title>')
s = s.replace('src="voice.js"','src="voice_en.js"').replace("new Audio('voice.mp3')","new Audio('voice_en.mp3')")
s = s.replace("'⏸ Пауза'","'⏸ Pause'").replace("'▶ Играть'","'▶ Play'").replace('⏸ Пауза','⏸ Pause').replace('↺ Сначала','↺ Restart')
left = sorted(set(re.findall(r"'[^'\n]*[А-Яа-яЁё][^'\n]*'", s)))
print('remaining Cyrillic literals:', left)
open('reel_en.html','w',encoding='utf-8').write(s)
