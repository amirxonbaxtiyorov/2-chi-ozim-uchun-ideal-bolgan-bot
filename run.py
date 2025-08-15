import asyncio
import logging

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
from config import TOKEN

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(massage: Message):
    await massage.answer("Assalomu Aleykum Hurmatli Foydalanuvchi Botimizga Hush Kelibsiz!")

@dp.message(Command('help'))
async def cmd_help(message: Message):
    await message.reply("Yordam Kerarkmi?")

@dp.message(F.text == 'Assalomu Aleykum')
async def echo_handler(message: Message):
    await message.reply("Kechirasiz Botimizda Bunaqa Buyruq Yoq!")

@dp.message(F.text == "ufoaga")
async def echo_handler(message: Message):
    await message.reply("https://t.me/agaofficial")

@dp.message(F.text == "Amirshox")
async def echo_handler(message: Message):
    await message.reply("Telegram Accaunt: \nhttps://t.me/holden_xxi")
    await message.reply("Telegram Channel: \nhttps://t.me/shoha_721")

@dp.message(F.text == "Imomali")
async def echo_handler(message: Message):
    await message.reply("Telegram Accaunt: \nhttps://t.me/Iimomali")
    await message.reply("Phone number for Call: \n+998 884521272")

@dp.message(F.text == "Asl Wayne")
async def echo_handler(message: Message):
    await message.reply("Telegram Channel: \nhttps://t.me/aslwayne")
    await message.reply("Instagram Accaunt: https://instagram.com/aslwaynee")
    await message.reply("YouTube Channel: \nhttps://youtube.com/ASLWAYNE")

@dp.message(F.text == "Massa")
async def echo_handler(message: Message):
    await message.reply("https://instagram.com/massa_38")

@dp.message(F.text == "Assalomu Aleykum")
async def echo_handler(message: Message):
    await message.reply("Valeykum Assalom, Assalomu Aleykum, Nima Xizmat?")

@dp.message(F.text == "Na Gap")
async def echo_handler(message: Message):
    await message.reply("Tinch Qu Jgar Gap Yoq Hudoga Shukur")

@dp.message(F.text == "Sanat")
async def echo_handler(message: Message):
    await message.reply("Telegram Accaunt: \nhttps://t.me/X_A_S_A_N_O_V_0_1")

@dp.message(F.text == "Salom")
async def echo_handler(message: Message):
    await message.reply("Salom Nima Xizmat?")

@dp.message(F.text == "Toyota")
async def echo_handler(message: Message):
    await message.reply("Yaponiya, dunyodagi eng katta avtomobil ishlab chiqaruvchi.")

@dp.message(F.text == "Volkswagen")
async def echo_handler(message: Message):
    await message.reply("Germaniya, mashhur Golf va Passat modellari bilan tanilgan.")

@dp.message(F.text == "Ford")
async def echo_handler(message: Message):
    await message.reply("AQSh, ommaviy ishlab chiqarishni birinchi bo‘lib joriy qilgan.")

@dp.message(F.text == "BMW")
async def echo_handler(message: Message):
    await message.reply("Nemis avtomobillari orasida premium toifada.")

@dp.message(F.text == "Mercedes-Benz")
async def echo_handler(message: Message):
    await message.reply("Dunyodagi eng qadimiy avtomobil markalaridan biri.")

@dp.message(F.text == "Tesla")
async def echo_handler(message: Message):
    await message.reply("Elektr avtomobillar bo‘yicha innovatsion kompaniya.")

@dp.message(F.text == "Hyundai")
async def echo_handler(message: Message):
    await message.reply("Janubiy Koreya, zamonaviy va arzon avtomobillar ishlab chiqaradi.")

@dp.message(F.text == "Kia")
async def echo_handler(message: Message):
    await message.reply("Hyundai’ning kichik bo‘lagi, yoshlar orasida mashhur.")

@dp.message(F.text == "Nissan")
async def echo_handler(message: Message):
    await message.reply("Yaponiyaning yana bir yirik avtomobil ishlab chiqaruvchisi.")

@dp.message(F.text == "Chevrolet")
async def echo_handler(message: Message):
    await message.reply("AQShning mashhur brendi, ayniqsa Camaro modeli bilan tanilgan.")

@dp.message(F.text == "Toyota Camry")
async def echo_handler(message: Message):
    await message.reply("Ishonchli va oilaviy sedan.")

@dp.message(F.text == "Ford Mustang")
async def echo_handler(message: Message):
    await message.reply("Sport mashinasi, AQSh avtomobil ramzi.")

@dp.message(F.text == "Chevrolet Camaro")
async def echo_handler(message: Message):
    await message.reply("Kuchli sport mashinasi, ZL1 modeli mashhur.")

@dp.message(F.text == "BMW M5")
async def echo_handler(message: Message):
    await message.reply("Sport klass, yuqori tezlik va komfort uyg‘unligi.")

@dp.message(F.text == "Mercedes S-Class")
async def echo_handler(message: Message):
    await message.reply("Premium lyuks sedan.")

@dp.message(F.text == "Audi A6")
async def echo_handler(message: Message):
    await message.reply("Nemis biznes-klass mashinasi.")

@dp.message(F.text == "Hyundai Sonata")
async def echo_handler(message: Message):
    await message.reply("Arzon va sifatli oilaviy mashina.")

@dp.message(F.text == "Kia Sportage")
async def echo_handler(message: Message):
    await message.reply("SUV toifasi, dizayn va narx jihatidan foydali.")

@dp.message(F.text == "Nissan GTR")
async def echo_handler(message: Message):
    await message.reply("Yaponiya sport mashinasi, kuchli motorli.")

@dp.message(F.text == "Tesla Model S")
async def echo_handler(message: Message):
    await message.reply("Premium elektr mashina, avtopilot bilan.")

@dp.message(F.text == "Lionel Messi")
async def echo_handler(message: Message):
    await message.reply("Argentina, 8 marta Ballon d'Or sohibi.")

@dp.message(F.text == "Cristiano Ronaldo")
async def echo_handler(message: Message):
    await message.reply("Portugaliya, eng ko‘p gol urgan futbolchi.")

@dp.message(F.text == "Kylian Mbappé")
async def echo_handler(message: Message):
    await message.reply("Fransiya, yosh yulduz, jahon chempioni.")

@dp.message(F.text == "Erling Haaland")
async def echo_handler(message: Message):
    await message.reply("Norvegiya, Manchester City hujumchisi.")

@dp.message(F.text == "Neymar Jr")
async def echo_handler(message: Message):
    await message.reply("Braziliya, texnikaga boy o‘yinchi.")

@dp.message(F.text == "Luka Modrić")
async def echo_handler(message: Message):
    await message.reply("Xorvatiya, 2018-yil Ballon d'Or g‘olibi.")

@dp.message(F.text == "Mohamed Salah")
async def echo_handler(message: Message):
    await message.reply("Misr, Liverpool yulduzi.")

@dp.message(F.text == "Robert Lewandowski")
async def echo_handler(message: Message):
    await message.reply("Polsha, kuchli hujumchi, Barcelona’da o‘ynaydi.")

@dp.message(F.text == "Harry Kane")
async def echo_handler(message: Message):
    await message.reply("Angliya, to‘purar, Bayern Munichda.")

@dp.message(F.text == "Kevin De Bruyne")
async def echo_handler(message: Message):
    await message.reply("Belgiyalik yarim himoyachi, ijodiy paslari bilan mashhur.")

@dp.message(F.text == "Eldor Shomurodov")
async def echo_handler(message: Message):
    await message.reply("Italiya A Seriyada o‘ynagan hujumchi.")

@dp.message(F.text == "Jaloliddin Masharipov")
async def echo_handler(message: Message):
    await message.reply("Yirik klublarda o‘ynagan yarim himoyachi.")

@dp.message(F.text == "Odil Ahmedov")
async def echo_handler(message: Message):
    await message.reply("Sobiq sardor, tajribali o‘yinchi.")

@dp.message(F.text == "Server Djeparov")
async def echo_handler(message: Message):
    await message.reply("Ikki karra Osiyoning eng yaxshi futbolchisi.")

@dp.message(F.text == "Ikrom Alibaev")
async def echo_handler(message: Message):
    await message.reply("K-Leadagi o‘yinlari bilan mashhur.")

@dp.message(F.text == "Sardor Rashidov")
async def echo_handler(message: Message):
    await message.reply("Tezlikka asoslangan qanot o‘yinchisi.")

@dp.message(F.text == "Dostonbek Khamdamov")
async def echo_handler(message: Message):
    await message.reply("U-23 Osiyo chempioni.")

@dp.message(F.text == "Sherzod Nasrullayev")
async def echo_handler(message: Message):
    await message.reply("Himoyadagi ishonchli o‘yinchi.")

@dp.message(F.text == "Abbosbek Fayzullayev")
async def echo_handler(message: Message):
    await message.reply("Yosh iqtidor, xorijda faol.")

@dp.message(F.text == "Timur Kapadze")
async def echo_handler(message: Message):
    await message.reply("Sobiq futbolchi, murabbiy.")

@dp.message(F.text == "Konsta")
async def echo_handler(message: Message):
    await message.reply("Jamiyat muammolarini yorituvchi repper.")

@dp.message(F.text == "S1mba")
async def echo_handler(message: Message):
    await message.reply("Angliyada yashaydi, xalqaro sahnada faol.")

@dp.message(F.text == "Shoxrux")
async def echo_handler(message: Message):
    await message.reply("O‘zbek hip-hop sahnasining veteranlaridan biri.")

@dp.message(F.text == "Alladin")
async def alladin_handler(message: Message):
    await message.reply("Alladin – Hissiy, dardli va lirik treklar ijrochisi.")

@dp.message(F.text == "Ummon")
async def ummon_handler(message: Message):
    await message.reply("Ummon – Pop-rap yo‘nalishida mashhur guruh.")

@dp.message(F.text == "Shaxriyor")
async def shaxriyor_handler(message: Message):
    await message.reply("Shaxriyor – Lirikaga asoslangan, ma'noli rep treklar ijrochisi.")

@dp.message(F.text == "Shohruhxon")
async def shohruhxon_handler(message: Message):
    await message.reply("Shohruhxon – Pop va rap uslublarini aralashtirgan ijodkor.")

@dp.message(F.text == "Man Go")
async def mango_handler(message: Message):
    await message.reply("Man Go – Yangi chiqqan guruh, trap va drill yo‘nalishida ijod qiladi.")

@dp.message(F.text == "BMB")
async def bmb_handler(message: Message):
    await message.reply("BMB – Black Moon Boyz. Yosh repchilar guruhi, street style’da ijod qiladi.")

@dp.message(F.text == "Apple")
async def apple_handler(message: Message):
    await message.reply("Apple – iPhone, MacBook va iOS bilan tanilgan. Steve Jobs tomonidan asos solingan.")

@dp.message(F.text == "Google")
async def google_handler(message: Message):
    await message.reply("Google – Qidiruv tizimi va Android operatsion tizimining yaratuvchisi. Chrome, Gmail kabi xizmatlarga ega.")

@dp.message(F.text == "Microsoft")
async def microsoft_handler(message: Message):
    await message.reply("Microsoft – Windows, Office va Xbox egasi. Dasturiy ta’minot bozorida yetakchi.")

@dp.message(F.text == "Amazon")
async def amazon_handler(message: Message):
    await message.reply("Amazon – Eng yirik onlayn savdo kompaniyasi. AWS orqali cloud xizmatlar ko‘rsatadi.")

@dp.message(F.text == "Samsung")
async def samsung_handler(message: Message):
    await message.reply("Samsung – Janubiy Koreyalik texnologik gigant. Telefon, televizor va chiplar ishlab chiqaradi.")

@dp.message(F.text == "Intel")
async def intel_handler(message: Message):
    await message.reply("Intel – Kompyuter protsessorlari ishlab chiqaruvchisi. Core i3/i5/i7/i9 seriyalari mashhur.")

@dp.message(F.text == "IBM")
async def ibm_handler(message: Message):
    await message.reply("IBM – Sun’iy intellekt, bulutli texnologiyalar va IT xizmatlar bo‘yicha ilg‘or kompaniya.")

@dp.message(F.text == "Sony")
async def sony_handler(message: Message):
    await message.reply("Sony – PlayStation ishlab chiqaruvchisi. Shuningdek, audio va video mahsulotlarga ixtisoslashgan.")

@dp.message(F.text == "Huawei")
async def huawei_handler(message: Message):
    await message.reply("Huawei – Xitoyning yirik texnologik kompaniyasi. Smartfonlar, 5G texnologiyasi bilan tanilgan.")

@dp.message(F.text == "Xiaomi")
async def xiaomi_handler(message: Message):
    await message.reply("Xiaomi – Arzon va sifatli gadjetlar ishlab chiqaradi. MIUI operatsion tizimiga ega.")

@dp.message(F.text == "Apple")
async def apple_handler(message: Message):
    await message.reply("Apple – iPhone, MacBook va iOS bilan tanilgan. Steve Jobs tomonidan asos solingan.")

@dp.message(F.text == "Google")
async def google_handler(message: Message):
    await message.reply("Google – Qidiruv tizimi va Android operatsion tizimining yaratuvchisi. Chrome, Gmail kabi xizmatlarga ega.")

@dp.message(F.text == "Microsoft")
async def microsoft_handler(message: Message):
    await message.reply("Microsoft – Windows, Office va Xbox egasi. Dasturiy ta’minot bozorida yetakchi.")

@dp.message(F.text == "Amazon")
async def amazon_handler(message: Message):
    await message.reply("Amazon – Eng yirik onlayn savdo kompaniyasi. AWS orqali cloud xizmatlar ko‘rsatadi.")

@dp.message(F.text == "Samsung")
async def samsung_handler(message: Message):
    await message.reply("Samsung – Janubiy Koreyalik texnologik gigant. Telefon, televizor va chiplar ishlab chiqaradi.")

@dp.message(F.text == "Intel")
async def intel_handler(message: Message):
    await message.reply("Intel – Kompyuter protsessorlari ishlab chiqaruvchisi. Core i3/i5/i7/i9 seriyalari mashhur.")

@dp.message(F.text == "IBM")
async def ibm_handler(message: Message):
    await message.reply("IBM – Sun’iy intellekt, bulutli texnologiyalar va IT xizmatlar bo‘yicha ilg‘or kompaniya.")

@dp.message(F.text == "Sony")
async def sony_handler(message: Message):
    await message.reply("Sony – PlayStation ishlab chiqaruvchisi. Shuningdek, audio va video mahsulotlarga ixtisoslashgan.")

@dp.message(F.text == "Huawei")
async def huawei_handler(message: Message):
    await message.reply("Huawei – Xitoyning yirik texnologik kompaniyasi. Smartfonlar, 5G texnologiyasi bilan tanilgan.")

@dp.message(F.text == "Xiaomi")
async def xiaomi_handler(message: Message):
    await message.reply("Xiaomi – Arzon va sifatli gadjetlar ishlab chiqaradi. MIUI operatsion tizimiga ega.")

@dp.message(F.text == "Nikola Tesla")
async def tesla_handler(message: Message):
    await message.reply("Nikola Tesla – Elektr toki va elektromagnit maydonlar ustasi. AC tok tizimini yaratgan.")

@dp.message(F.text == "Thomas Edison")
async def edison_handler(message: Message):
    await message.reply("Thomas Edison – Chiroq, fonograf va yuzlab patentlar egasi.")

@dp.message(F.text == "Alexander Graham Bell")
async def bell_handler(message: Message):
    await message.reply("Alexander Graham Bell – Telefon ixtirochisi, aloqa sohasida inqilob qilgan.")

@dp.message(F.text == "Elon Musk")
async def musk_handler(message: Message):
    await message.reply("Elon Musk – SpaceX, Tesla va Neuralink asoschisi. Zamonaviy innovatsiyalar yetakchisi.")

@dp.message(F.text == "Steve Jobs")
async def jobs_handler(message: Message):
    await message.reply("Steve Jobs – Apple kompaniyasining asoschisi. iPhone va Mac'ni dunyoga tanitgan.")

@dp.message(F.text == "Tim Berners-Lee")
async def berners_lee_handler(message: Message):
    await message.reply("Tim Berners-Lee – WWW (Internet) ixtirochisi.")

@dp.message(F.text == "James Watt")
async def watt_handler(message: Message):
    await message.reply("James Watt – Bug‘ dvigatelini takomillashtirgan. Industrial inqilobga katta hissa qo‘shgan.")

@dp.message(F.text == "Galileo Galilei")
async def galileo_handler(message: Message):
    await message.reply("Galileo Galilei – Teleskop yordamida astronomiyani rivojlantirgan. 'Zamonaviy fizikaning otasi'.")

@dp.message(F.text == "Johannes Gutenberg")
async def gutenberg_handler(message: Message):
    await message.reply("Johannes Gutenberg – Bosmaxona ixtirochisi, kitoblarni ommalashtirgan.")

@dp.message(F.text == "Marie Curie")
async def curie_handler(message: Message):
    await message.reply("Marie Curie – Radiatsiya sohasining kashfiyotchisi. Nobel mukofotini ikki bor olgan.")

@dp.message(F.text == "Tokyo")
async def tokyo_handler(message: Message):
    await message.reply("Tokyo – Yaponiya poytaxti, dunyodagi eng ko‘p aholi yashaydigan shahar.")

@dp.message(F.text == "Delhi")
async def delhi_handler(message: Message):
    await message.reply("Delhi – Hindistonning siyosiy va madaniy markazi, aholi soni juda katta.")

@dp.message(F.text == "Shanghai")
async def shanghai_handler(message: Message):
    await message.reply("Shanghai – Xitoyning moliyaviy yuragi, mega shahar.")

@dp.message(F.text == "São Paulo")
async def sao_paulo_handler(message: Message):
    await message.reply("São Paulo – Braziliyaning eng yirik shahri, Janubiy Amerikaning moliyaviy markazi.")

@dp.message(F.text == "Mexico City")
async def mexico_handler(message: Message):
    await message.reply("Mexico City – Meksika poytaxti, tarixiy va zamonaviy markaz.")

@dp.message(F.text == "Cairo")
async def cairo_handler(message: Message):
    await message.reply("Cairo – Misrning poytaxti, tarixiy yodgorliklarga boy.")

@dp.message(F.text == "Mumbai")
async def mumbai_handler(message: Message):
    await message.reply("Mumbai – Hindistonning moliyaviy markazi, Bollivud yuragi.")

@dp.message(F.text == "Beijing")
async def beijing_handler(message: Message):
    await message.reply("Beijing – Xitoy poytaxti, siyosiy va madaniy markaz.")

@dp.message(F.text == "New York")
async def newyork_handler(message: Message):
    await message.reply("New York – AQShning eng mashhur shahri, moliya, madaniyat va media markazi.")

@dp.message(F.text == "Istanbul")
async def istanbul_handler(message: Message):
    await message.reply("Istanbul – Turkiyaning eng yirik shahri, Yevropa va Osiyoni bog‘lovchi shahar.")

@dp.message(F.text == "Emirates")
async def emirates_handler(message: Message):
    await message.reply("Emirates – Dubay markazli aviakompaniya, dunyoda eng qulay xizmatlari bilan mashhur.")

@dp.message(F.text == "Qatar Airways")
async def qatar_handler(message: Message):
    await message.reply("Qatar Airways – 5 yulduzli xizmat darajasiga ega, eng mukammal aviakompaniyalardan biri.")

@dp.message(F.text == "Turkish Airlines")
async def turkish_handler(message: Message):
    await message.reply("Turkish Airlines – Eng ko‘p yo‘nalishga ega aviakompaniyalardan biri, Istanbul markazida joylashgan.")

@dp.message(F.text == "Lufthansa")
async def lufthansa_handler(message: Message):
    await message.reply("Lufthansa – Germaniyaning yirik va ishonchli aviakompaniyasi.")

@dp.message(F.text == "Singapore Airlines")
async def singapore_handler(message: Message):
    await message.reply("Singapore Airlines – Osiyo mintaqasidagi eng yuqori darajali xizmat ko‘rsatuvchi aviakompaniya.")

@dp.message(F.text == "Delta Airlines")
async def delta_handler(message: Message):
    await message.reply("Delta Airlines – AQShdagi yirik aviakompaniyalardan biri.")

@dp.message(F.text == "British Airways")
async def british_handler(message: Message):
    await message.reply("British Airways – Buyuk Britaniyaning asosiy milliy aviakompaniyasi.")

@dp.message(F.text == "Etihad Airways")
async def etihad_handler(message: Message):
    await message.reply("Etihad Airways – Birlashgan Arab Amirliklarining premium aviakompaniyasi.")

@dp.message(F.text == "Air France")
async def airfrance_handler(message: Message):
    await message.reply("Air France – Fransiyaning milliy havo yo‘llari, xalqaro yo‘nalishlarga boy.")

@dp.message(F.text == "American Airlines")
async def american_handler(message: Message):
    await message.reply("American Airlines – Eng ko‘p samolyotga ega aviakompaniya.")

@dp.message(F.text == "FIFA 25")
async def fifa_handler(message: Message):
    await message.reply("FIFA 25 – EA Sports tomonidan ishlab chiqilgan mashhur futbol o‘yini.")

@dp.message(F.text == "Call of Duty")
async def cod_handler(message: Message):
    await message.reply("Call of Duty – Urush va harakat janridagi o‘yin, ko‘p yillik seriya.")

@dp.message(F.text == "PUBG")
async def pubg_handler(message: Message):
    await message.reply("PUBG – Battle Royale janridagi o‘yin, omon qolish asosida qurilgan.")

@dp.message(F.text == "Minecraft")
async def minecraft_handler(message: Message):
    await message.reply("Minecraft – Yaratuvchanlik va eksploratsiyaga asoslangan blokli o‘yin.")

@dp.message(F.text == "GTA V")
async def gta_handler(message: Message):
    await message.reply("GTA V – Ochiq dunyo janridagi eng mashhur o‘yin, jinoyat va sarguzashtlarga boy.")

@dp.message(F.text == "Fortnite")
async def fortnite_handler(message: Message):
    await message.reply("Fortnite – Multfilm uslubida yaratilgan onlayn battle royale o‘yini.")

@dp.message(F.text == "Apex Legends")
async def apex_handler(message: Message):
    await message.reply("Apex Legends – Respawn tomonidan ishlab chiqilgan tezkor battle royale o‘yini.")

@dp.message(F.text == "Counter-Strike")
async def cs_handler(message: Message):
    await message.reply("Counter-Strike – Klassik onlayn otishma o‘yini, professional kibersportda keng qo‘llaniladi.")

@dp.message(F.text == "Assassin’s Creed")
async def ac_handler(message: Message):
    await message.reply("Assassin’s Creed – Tarixiy sarguzashtlarga asoslangan o‘yin seriyasi.")

@dp.message(F.text == "The Witcher 3")
async def witcher_handler(message: Message):
    await message.reply("The Witcher 3 – CD Projekt Red tomonidan ishlab chiqilgan RPG o‘yini, kuchli syujetga ega.")

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())