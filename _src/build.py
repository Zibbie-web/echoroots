#!/usr/bin/env python3
"""Builds the EchoRoots.org static site (v2) into ./site
Edit the CONFIG block below to change numbers, prices or products, then re-run."""
import os, html, json
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('ECHO_OUT') or os.path.join(HERE, 'site')
import sys; sys.path.insert(0, HERE)
from skills_data import SKILLS

# ---------------------------------------------------------------- CONFIG
EMAIL = 'info@echoroots.org'
WA_MAIN = '263716385758'        # orders, bookings, support (owner's WhatsApp)
WA_MAIN_SHOW = '+263 71 638 5758'
WA_BOOKS = '263771340168'       # automatic ebook bot (delivers PDF after payment)
YEAR = 2026
BASE = 'https://echoroots.org/'

SERVICES = [
    {'id': 'websites', 'name': 'Website Design', 'icon': 'web',
     'blurb': 'Fast, mobile-first websites for businesses, schools, churches and NGOs, with no monthly hosting fees on our free-hosting setup.',
     'packages': [
         ('Starter Page', 120, 'One-page site, your domain connected, WhatsApp button, contact links, Google-ready.'),
         ('Business Site', 280, 'Up to 6 pages, services or menu, gallery, basic SEO, 30 days of free changes.'),
         ('Shop & Booking', 450, 'Product catalogue or booking pages with WhatsApp ordering and EcoCash instructions.'),
     ]},
    {'id': 'design', 'name': 'Logo & Graphic Design', 'icon': 'pen',
     'blurb': 'Brand identities and marketing graphics that look professional on a phone screen and in print.',
     'packages': [
         ('Logo Design', 35, '3 concepts, 2 rounds of changes, files for print, web and social media.'),
         ('Brand Starter Kit', 80, 'Logo, colour palette, fonts, business card and WhatsApp/Facebook profile set.'),
         ('Social Media Pack', 40, '10 branded post designs for Facebook, Instagram or WhatsApp Status.'),
     ]},
    {'id': 'photo-video', 'name': 'Photography & Video', 'icon': 'cam',
     'blurb': 'Portraits, events, ceremonies and short promotional videos, with documentary-style storytelling.',
     'packages': [
         ('Portrait Session', 40, '1 hour, 15 edited high-resolution photos, ideal for profiles and families.'),
         ('Event Coverage', 100, 'Half-day coverage of weddings, graduations, funerals, church or cultural events.'),
         ('Promo Video', 150, '60-90 second edited video for your business, ready for Facebook and WhatsApp.'),
     ]},
    {'id': 'training', 'name': 'Digital Skills Training', 'icon': 'learn',
     'blurb': 'Practical, patient training in computers, phones and earning online, for individuals, schools and groups.',
     'packages': [
         ('One-on-One Lesson', 10, 'Per hour. Computer basics, Microsoft Office, email, online safety: you choose.'),
         ('Group Workshop', 60, 'Up to 15 people, 3 hours, at your school, church or office.'),
         ('Earn Online Course', 40, '4 weekly sessions: selling on WhatsApp & Facebook, design with Canva, freelancing.'),
     ]},
]

PRODUCTS = [
    {'id': 'posters', 'name': 'Tsumo Proverb Poster Pack', 'price': 3, 'img': 'img/shop/posters.jpg', 'tag': 'EchoRoots original',
     'blurb': '14 beautifully designed A4 posters of Shona proverbs with English meanings. Print for classrooms, homes and churches.',
     'pages': '16-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi EchoRoots, I want to buy the Tsumo Proverb Poster Pack ($3).'},
    {'id': 'tsumo-bank', 'name': 'Tsumo Bank: 603 Shona Proverbs', 'price': 2, 'img': 'img/shop/bank.jpg', 'tag': 'New · Students & teachers',
     'blurb': '603 Shona proverbs from A to Z in one handy book: perfect for Shona compositions, exam revision, lessons and speeches.',
     'pages': '28-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi EchoRoots, I want to buy the Tsumo Bank: 603 Shona Proverbs book ($2).'},
    {'id': 'cook', 'name': 'Cook & Bake at Home', 'price': 1, 'img': 'img/shop/cook.jpg', 'tag': 'Bestseller',
     'blurb': '30 easy recipes for every Zimbabwean kitchen: everyday meals, baking with no oven, and how to sell your baking.',
     'pages': '38-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Cook & Bake at Home ebook'},
    {'id': 'poultry', 'name': 'Broiler Profits', 'price': 3, 'img': 'img/shop/poultry.jpg', 'tag': 'Business',
     'blurb': 'Raise 50-100 broilers at home and get paid every 6 weeks: feeding plan, vaccination calendar, costs and selling.',
     'pages': '23-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Broiler Profits poultry ebook'},
    {'id': 'lunchbox', 'name': 'Lunchbox Meals', 'price': 1, 'img': 'img/shop/lunchbox.jpg', 'tag': 'Family',
     'blurb': '30 cheap, healthy lunchbox recipes and snacks, a 4-week lunch plan and shopping lists.',
     'pages': '27-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Lunchbox Meals ebook'},
    {'id': 'soap', 'name': 'Making Money with Liquid Soap', 'price': 3, 'img': 'img/shop/soap.jpg', 'tag': 'Business',
     'blurb': 'Make dishwashing liquid at home and sell it for profit: a clear 20-litre recipe, safety, costing and selling.',
     'pages': '15-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Making Money with Liquid Soap ebook'},
    {'id': 'cakes', 'name': 'Cakes for Every Occasion', 'price': 2, 'img': 'img/shop/cakes.jpg', 'tag': 'New · Christmas',
     'blurb': '8 reliable cakes (with or without an oven), 4 icings, 7 easy designs that sell, Christmas fruit cake, costing and taking orders.',
     'pages': '24-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Cakes for Every Occasion ebook'},
    {'id': 'mushroom', 'name': 'Making Money with Mushrooms', 'price': 3, 'img': 'img/shop/mushroom.jpg', 'tag': 'New · Farm guide',
     'blurb': 'Grow and sell oyster mushrooms from a small room or backyard: growing house, straw prep, fruiting, fixing mould, costing and where to sell.',
     'pages': '21-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Making Money with Mushrooms ebook'},
    {'id': 'rabbit', 'name': 'Make Money with the Rabbit Business', 'price': 3, 'img': 'img/shop/rabbit.jpg', 'tag': 'New · Farm guide',
     'blurb': 'Breed, grow and sell rabbits for meat: breeds, cages and a cool shed, feeding, kits, health, a budget for 10 does and selling.',
     'pages': '21-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Make Money with the Rabbit Business ebook'},
    {'id': 'drinks', 'name': 'Smoothies, Juices & Cappuccino', 'price': 2, 'img': 'img/shop/drinks.jpg', 'tag': 'New',
     'blurb': '36 easy drinks: 14 smoothies, 12 fresh juices and 10 coffee drinks, café-style cappuccino with no machine, and how to sell by the cup.',
     'pages': '34-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Smoothies, Juices & Cappuccino ebook'},    {'id': 'detergent', 'name': 'Make Money with Dish Washing Detergent', 'price': 3, 'img': 'img/shop/detergent.jpg', 'tag': 'New · Business',
     'blurb': 'Make and sell dishwashing liquid, hand wash, foam bath, car wash and pine gel: safe 20-litre recipes, fixing batches, costing and selling to shops.',
     'pages': '28-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Make Money with Dish Washing Detergent ebook'},
    {'id': 'eggs', 'name': 'Make Money in the Egg Layers Business', 'price': 3, 'img': 'img/shop/eggs.jpg', 'tag': 'New · Farm guide',
     'blurb': 'Keep laying hens and sell fresh eggs daily: housing, feed, light, vaccination, grading, budgets for 100 and 300 hens, and selling off-layers.',
     'pages': '30-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Make Money in the Egg Layers Business ebook'},
    {'id': 'freezits', 'name': 'Make Money with Freezits', 'price': 2, 'img': 'img/shop/freezits.jpg', 'tag': 'New · Summer',
     'blurb': '14 freezit and ice-lolly recipes (juice, real fruit, creamy), hygiene, freezer and power-cut planning, costing per 100 and where to sell.',
     'pages': '28-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Make Money with Freezits ebook'},
    {'id': 'garden', 'name': 'Making Money with Market Gardening', 'price': 3, 'img': 'img/shop/garden.jpg', 'tag': 'New · Farm guide',
     'blurb': 'Grow and sell tomatoes, onions, covo and rape: seedlings, transplanting, fertiliser, pests and safe spraying, budgets, markets and staggered planting.',
     'pages': '29-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Making Money with Market Gardening ebook'},
    {'id': 'cakedeco', 'name': 'Cake Decorating Pro', 'price': 4, 'img': 'img/shop/cakedeco.jpg', 'tag': 'New · Level 2',
     'blurb': 'Decorate cakes that sell for more: sharp edges, heat-proof buttercream, piped roses and wreaths, fondant and bows, drip, number, bento and tiered wedding cakes, pricing and photographing.',
     'pages': '24-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Cake Decorating Pro ebook'},
    {'id': 'peanut', 'name': 'Make Money with Peanut Butter', 'price': 3, 'img': 'img/shop/peanut.jpg', 'tag': 'New · Kitchen money',
     'blurb': 'Turn groundnuts into jars that sell every week: safe sorting, roasting and grinding, 6 recipes including cooking dovi, labels, costing and where to sell.',
     'pages': '24-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Make Money with Peanut Butter ebook'},
    {'id': 'maputi', 'name': 'Make Money with Maputi & Popcorn', 'price': 2, 'img': 'img/shop/maputi.jpg', 'tag': 'New · Kitchen money',
     'blurb': 'Cheap snacks that sell every day: maputi in a pot or by machine, popcorn with sweet, caramel, cheese and chilli flavours, crunchy packing, costing and where to sell.',
     'pages': '25-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Make Money with Maputi & Popcorn ebook'},
    {'id': 'bread', 'name': 'Make Money with Bread & Buns', 'price': 3, 'img': 'img/shop/bread.jpg', 'tag': 'New · Kitchen money',
     'blurb': 'Bake soft loaves and buns for tuckshops, schools and your street: with or without an oven, 8 recipes, packing, costing loaves vs buns and daily delivery.',
     'pages': '25-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Make Money with Bread & Buns ebook'},
    {'id': 'driedveg', 'name': 'Make Money with Dried Vegetables', 'price': 2, 'img': 'img/shop/driedveg.jpg', 'tag': 'New · Kitchen money',
     'blurb': 'Turn cheap rainy-season vegetables into mufushwa and dried tomatoes that sell all year: blanching, sun racks and a solar dryer, packing, costing and selling.',
     'pages': '26-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Make Money with Dried Vegetables ebook'},
    {'id': 'herbal', 'name': 'Herbal Remedies ZW', 'price': 2, 'img': 'img/shop/herbal.jpg', 'tag': 'New · Herbal Level 1',
     'blurb': 'Kitchen herbs and home remedies for everyday wellness: ginger, garlic, lemon and honey, golden milk, zumbani, moringa, guava, aloe, with safe amounts and danger signs.',
     'pages': '26-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Herbal Remedies ZW ebook'},
    {'id': 'baobab', 'name': 'Baobab & Wild Superfoods ZW', 'price': 3, 'img': 'img/shop/baobab.jpg', 'tag': 'New · Herbal Level 2',
     'blurb': 'Mawuyu powder, drinks, porridge and seeds, plus mazhanje, mutamba, masawu, marula and roselle: recipes, jams, a harvest calendar and a family superfood menu.',
     'pages': '23-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Baobab & Wild Superfoods ZW ebook'},
    {'id': 'herbbiz', 'name': 'Make Money with Herbal Teas & Powders', 'price': 5, 'img': 'img/shop/herbbiz.jpg', 'tag': 'New · Herbal Level 3',
     'blurb': 'Start a herbal tea and powder business: sourcing, drying, milling, blending, packing, honest legal labels, costing, pricing and selling to markets, shops and online.',
     'pages': '23-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Make Money with Herbal Teas & Powders ebook'},
    {'id': 'salads', 'name': 'Fresh Salads for Every Braai', 'price': 1, 'img': 'img/shop/salads.jpg', 'tag': 'New · Braai Level 1',
     'blurb': 'Coleslaw, chakalaka, potato, pasta, three-bean, beetroot and fruit salads, 4 cheap homemade dressings and how much to make for 10, 20 or 50 guests.',
     'pages': '21-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Fresh Salads for Every Braai ebook'},
    {'id': 'marinade', 'name': 'The Marinating Guide', 'price': 2, 'img': 'img/shop/marinade.jpg', 'tag': 'New · Braai Level 2',
     'blurb': 'How marinades work, exact times for every meat, peri-peri chicken, steak, sticky ribs, lamb, goat and bream, plus 3 dry rubs you can sell.',
     'pages': '19-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the The Marinating Guide ebook'},
    {'id': 'braai', 'name': 'Braai Like a Pro & Make Money', 'price': 4, 'img': 'img/shop/braai.jpg', 'tag': 'New · Braai Level 3',
     'blurb': 'Master the fire, cuts and doneness temperatures, then earn from braai packs, a braai stand and event catering, with real costings and a 30-day plan.',
     'pages': '21-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Braai Like a Pro & Make Money ebook'},
    {'id': 'claude', 'name': 'Master Claude Like a Pro', 'price': 4, 'img': 'img/shop/claude.jpg', 'tag': 'New · AI Skills Level 2',
     'blurb': 'Get real work done with AI: the prompt formula, 10 prompt patterns, projects, files, artifacts, research, skills, saving usage and a 30-day plan. Independent guide.',
     'pages': '28-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Master Claude Like a Pro ebook'},
    {'id': 'airev', 'name': 'AI Revolution', 'price': 2, 'img': 'img/shop/airev.jpg', 'tag': 'New · AI Skills Level 1',
     'blurb': 'AI for everyday life and work: the free AI apps, how to ask well, 50 prompts for home, school, farm and business, and how to spot AI scams.',
     'pages': '18-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the AI Revolution ebook'},
    {'id': 'aibiz', 'name': 'Build an AI-Powered Side Business', 'price': 5, 'img': 'img/shop/aibiz.jpg', 'tag': 'New · AI Skills Level 3',
     'blurb': '12 AI-powered services to sell in Zimbabwe, step-by-step workflows and prompts, pricing packages, finding clients and a 30-day launch plan.',
     'pages': '20-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Build an AI-Powered Side Business ebook'},
    {'id': 'poultrypro', 'name': 'Poultry Business Pro', 'price': 5, 'img': 'img/shop/poultrypro.jpg', 'tag': 'New · Farm Level 3',
     'blurb': 'Scale from 100 birds to 500–1,000 per batch: housing, biosecurity, the numbers that matter, a full 500-bird costing, buyers, loans and records.',
     'pages': '19-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Poultry Business Pro ebook'},
    {'id': 'festive', 'name': 'Festive Baking', 'price': 2, 'img': 'img/shop/festive.jpg', 'tag': 'New · Christmas',
     'blurb': 'A boiled fruit cake that never fails, ginger stars, shortbread, festive cupcakes, simple decorating, gift boxes and a Christmas order calendar.',
     'pages': '16-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Festive Baking ebook'},
    {'id': 'goats', 'name': 'Goat Farming for Profit', 'price': 3, 'img': 'img/shop/goats.jpg', 'tag': 'New · Farm guide',
     'blurb': 'Breeds for Zimbabwe, buying a healthy herd, raised housing, dry-season feeding, breeding and kidding, a health calendar and a 10-doe costing.',
     'pages': '21-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Goat Farming for Profit ebook'},
    {'id': 'pigs', 'name': 'Pig Farming for Profit', 'price': 3, 'img': 'img/shop/pigs.jpg', 'tag': 'New · Farm guide',
     'blurb': 'Start with 2 sows: pens, feeding each pig, breeding and farrowing, strong piglets, African swine fever protection and a full costing.',
     'pages': '19-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Pig Farming for Profit ebook'},
    {'id': 'solar', 'name': 'Solar & Backup Power at Home', 'price': 3, 'img': 'img/shop/solar.jpg', 'tag': 'New · Beat load-shedding',
     'blurb': 'Work out your power needs, panels, inverters and batteries in plain language, 3 ready-made system sizes with budgets, avoiding fakes and safe installation.',
     'pages': '17-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Solar & Backup Power at Home ebook'},
    {'id': 'bakerybiz', 'name': 'Home Bakery Business Masterclass', 'price': 5, 'img': 'img/shop/bakerybiz.jpg', 'tag': 'New · Kitchen Level 3',
     'blurb': 'From your kitchen to 100 orders a week: cost and price every product, weekly production, equipment upgrades, shops, schools, helpers and cash flow.',
     'pages': '18-page PDF', 'wa': WA_BOOKS, 'msg': 'Hi, I want the Home Bakery Business Masterclass ebook'},
]

# EchoRoots Reading Club levels (same as the WhatsApp bot's CLUB_TIERS). Each level includes the ones below.
CLUB = [
    ('bronze', 'Bronze', 3, ['cook', 'lunchbox', 'tsumo-bank', 'drinks', 'cakes', 'freezits', 'maputi', 'driedveg', 'salads', 'marinade', 'festive'],
     'Everyday kitchen money and family favourites.'),
    ('gold', 'Gold', 6, ['poultry', 'soap', 'mushroom', 'rabbit', 'detergent', 'eggs', 'garden', 'peanut', 'bread', 'herbal', 'baobab', 'airev', 'goats', 'pigs', 'solar'],
     'Adds our money-making farm, home business, herbal and AI guides.'),
    ('diamond', 'Diamond', 10, ['posters', 'cakedeco', 'herbbiz', 'claude', 'braai', 'aibiz', 'poultrypro', 'bakerybiz'],
     'Adds every advanced Level 2 and 3 guide, plus every new book we publish.'),
]

SUPPORT_TIERS = [
    ('Seed', 5, 'Helps record and publish one new proverb or story.'),
    ('Root', 20, 'Funds a printed proverb poster set for a rural school.'),
    ('Baobab', 50, 'Sponsors a free digital-skills workshop for young people.'),
]


CATS = ['Kitchen Money', 'Farm Money', 'Health & Herbal', 'Home Business', 'Home & Energy', 'Heritage & Learning', 'Digital Skills']
LEVELS = ['Starter', 'Intermediate', 'Advanced']
PMETA = {
    'cook': ('Kitchen Money', 'Starter'), 'cakes': ('Kitchen Money', 'Starter'), 'cakedeco': ('Kitchen Money', 'Intermediate'), 'lunchbox': ('Kitchen Money', 'Starter'),
    'drinks': ('Kitchen Money', 'Starter'), 'freezits': ('Kitchen Money', 'Starter'), 'maputi': ('Kitchen Money', 'Starter'),
    'driedveg': ('Kitchen Money', 'Starter'), 'peanut': ('Kitchen Money', 'Intermediate'), 'bread': ('Kitchen Money', 'Intermediate'),
    'garden': ('Farm Money', 'Starter'), 'mushroom': ('Farm Money', 'Starter'), 'rabbit': ('Farm Money', 'Starter'),
    'poultry': ('Farm Money', 'Intermediate'), 'eggs': ('Farm Money', 'Intermediate'),
    'soap': ('Home Business', 'Starter'), 'detergent': ('Home Business', 'Intermediate'),
    'salads': ('Kitchen Money', 'Starter'), 'marinade': ('Kitchen Money', 'Intermediate'), 'braai': ('Kitchen Money', 'Advanced'),
    'claude': ('Digital Skills', 'Intermediate'), 'airev': ('Digital Skills', 'Starter'), 'aibiz': ('Digital Skills', 'Advanced'),
    'herbal': ('Health & Herbal', 'Starter'), 'baobab': ('Health & Herbal', 'Intermediate'), 'herbbiz': ('Health & Herbal', 'Advanced'),
    'posters': ('Heritage & Learning', 'Starter'), 'tsumo-bank': ('Heritage & Learning', 'Starter'),
    'poultrypro': ('Farm Money', 'Advanced'), 'festive': ('Kitchen Money', 'Starter'), 'goats': ('Farm Money', 'Starter'),
    'pigs': ('Farm Money', 'Starter'), 'solar': ('Home & Energy', 'Starter'), 'bakerybiz': ('Kitchen Money', 'Advanced'),
}
COMING = [
    ('Home Business', 'Advanced', 'Cleaning Products Factory', 7, 'Bulk production, standards, labels and barcodes, supplying supermarkets and building a brand.'),
    ('Heritage & Learning', 'Intermediate', 'Shona Composition Masterclass', 3, 'Plan, write and polish top-mark Shona compositions with model essays and marking guides.'),
    ('Digital Skills', 'Starter', 'Earn Online from Zimbabwe', 3, 'Real ways to earn in US dollars online, getting paid safely and avoiding scams.'),
    ('Digital Skills', 'Intermediate', 'Canva Design for Money', 4, 'Design flyers, logos and posts on your phone and sell design services to local businesses.'),
    ('Digital Skills', 'Advanced', 'Facebook & WhatsApp Ads That Sell', 7, 'Run ads from $1 a day, build an automatic WhatsApp sales funnel and track every dollar.'),
]

PORTF = '<p><a class="link" href="https://chimangaphoto.my.canva.site" target="_blank" rel="noopener">See our photographer’s portfolio →</a></p>'
NAV = [('index.html', 'Home'), ('services.html', 'Services'), ('shop.html', 'Shop'), ('club.html', 'Reading Club'), ('skills.html', 'Skills'),
       ('proverbs.html', 'Proverbs'), ('heritage.html', 'Heritage'), ('about.html', 'About')]

PROVERBS = [
    ("Rume rimwe harikombi churu", "One man cannot surround an anthill.", "Big tasks need many hands. Progress is a shared effort.", "Community"),
    ("Chara chimwe hachitswanyi inda", "One thumb cannot crush a louse.", "We need each other, even for small things. Co-operation beats going it alone.", "Community"),
    ("Ukama igasva hunozadziswa nekudya", "Kinship is incomplete until it is sealed by sharing food.", "Relationships grow through generosity and time spent together.", "Family"),
    ("Kandiro kanoenda kunobva kamwe", "A small plate goes where another came from.", "Kindness is returned. Give, and giving finds its way back to you.", "Family"),
    ("Kugara hunzwana", "Living together depends on understanding one another.", "Peace in a home or community is built on listening.", "Community"),
    ("Kuziva mbuya huudzwa", "To know your grandmother, you must be told.", "Knowledge is passed down. Ask, listen, and learn from those before you.", "Learning"),
    ("Chinokura chinokotama", "What grows, bends.", "Growth and age bring humility. The fullest ear of grain bows lowest.", "Wisdom"),
    ("Gudo guru peta muswe, vaduku vagokutya", "Big baboon, fold your tail so the young will respect you.", "Leaders and elders teach best by example.", "Leadership"),
    ("Rina manyanga hariputirwe", "What has horns cannot be wrapped up.", "The truth always shows itself in the end.", "Wisdom"),
    ("Chakafukidza dzimba matenga", "The roof hides what is inside the house.", "Every home has its private struggles. Do not judge by appearances.", "Family"),
    ("Seka urema wafa", "Only laugh at disability once you are dead.", "Never mock another person's misfortune; it could be yours tomorrow.", "Wisdom"),
    ("Mwana washe muranda kumwe", "A chief's child is a servant elsewhere.", "Status at home does not travel. Be humble wherever you go.", "Leadership"),
    ("Kure kwegava ndokusina mutsubvu", "Far, for the jackal, is where there is no mutsubvu fruit.", "Distance is measured by desire. When we truly want something, no road is too long.", "Learning"),
    ("Chisi hachieri musi wacharimwa", "The sacred rest day does not punish on the day it is broken.", "Consequences may be delayed, but they come. Act with integrity.", "Wisdom"),
]
BANK = json.load(open(os.path.join(HERE, 'bank_raw.json'), encoding='utf-8'))
# ---------------------------------------------------------------- /CONFIG

ICONS = {
    'web': '<path d="M3 5h18v14H3z"/><path d="M3 9h18M7 7h.01M10 7h.01"/>',
    'pen': '<path d="M12 19l7-7 3 3-7 7-3-3z"/><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"/><path d="M2 2l7.586 7.586"/><circle cx="11" cy="11" r="2"/>',
    'cam': '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>',
    'learn': '<path d="M22 10L12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
    'wa': '<path d="M20.5 3.5A11.8 11.8 0 0 0 2.2 17.7L1 23l5.4-1.4A11.8 11.8 0 0 0 20.5 3.5zM12 21.3c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.2.8.9-3.1-.2-.4a9.6 9.6 0 1 1 7.9 4.3zm5.3-7.2c-.3-.1-1.7-.9-2-1s-.5-.1-.7.1-.8 1-.9 1.2-.3.2-.6.1a7.9 7.9 0 0 1-3.9-3.4c-.3-.5.3-.5.8-1.6.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1.1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.2 4.6c1.9.8 2.7.9 3.6.8a3.1 3.1 0 0 0 2-1.4 2.5 2.5 0 0 0 .2-1.4c-.1-.1-.3-.2-.6-.3z"/>',
    'check': '<path d="M20 6L9 17l-5-5"/>',
    'globe': '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
    'heart': '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1.1L12 21l7.8-7.5 1-1.1a5.5 5.5 0 0 0 0-7.8z"/>',
    'book': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5v15z"/><path d="M6.5 17A2.5 2.5 0 0 0 4 19.5 2.5 2.5 0 0 0 6.5 22H20v-5"/>',
    'bolt': '<path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"/>',
    'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
}


def icon(name, cls='ic', fill=False):
    st = 'fill="currentColor" stroke="none"' if fill else 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
    return f'<svg class="{cls}" viewBox="0 0 24 24" {st} aria-hidden="true">{ICONS[name]}</svg>'


def wa(number, text):
    return f'https://wa.me/{number}?text={quote(text)}'


E = html.escape

HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="EchoRoots">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{base}img/og.jpg">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1a120b">
<link rel="icon" href="img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v=6">
{jsonld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap bar">
    <a class="brand" href="index.html" aria-label="EchoRoots home">
      <img src="img/emblem.png" alt="" width="44" height="33">
      <img class="word" src="img/wordmark.png" alt="EchoRoots" width="138" height="22">
    </a>
    <nav id="nav" class="nav" aria-label="Main">{nav}<a class="nav-cta" href="services.html#quote">Get a quote</a></nav>
    <button class="menu-btn" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">
"""

FOOT = """</main>
<section class="prefoot"><div class="wrap prefoot-in">
  <div><p class="eyebrow light">Ready when you are</p><h2>Let’s build something that lasts.</h2>
  <p>Websites, design, photography, training, or a heritage project for your school. Tell us what you need and get a reply on WhatsApp.</p></div>
  <div class="prefoot-btns"><a class="btn" href="{wa_hello}">{wa_icon} Chat on WhatsApp</a><a class="btn ghost light" href="mailto:{email}">Email us</a></div>
</div></section>
<footer class="site-footer">
  <div class="wrap foot-grid">
    <div class="foot-brand">
      <img src="img/wordmark.png" alt="EchoRoots" width="160" height="26">
      <p>Heritage learning, creative services and practical guides from Zimbabwe, for Zimbabweans at home and around the world.</p>
      <p class="tag"><em>Midzi yeNhaka, Mazwi eRamangwana</em></p>
    </div>
    <div><h3>Studio</h3><ul>
      <li><a href="services.html#websites">Website design</a></li><li><a href="services.html#design">Logo &amp; graphics</a></li>
      <li><a href="services.html#photo-video">Photo &amp; video</a></li><li><a href="services.html#training">Digital training</a></li><li><a href="https://chimangaphoto.my.canva.site" target="_blank" rel="noopener">Photo portfolio</a></li></ul></div>
    <div><h3>Explore</h3><ul>
      <li><a href="shop.html">Shop</a></li><li><a href="skills.html">Skills &amp; how-tos</a></li><li><a href="proverbs.html">Proverb archive</a></li>
      <li><a href="learn.html">Learn</a></li><li><a href="heritage.html">Heritage</a></li><li><a href="support.html">Support our work</a></li></ul></div>
    <div><h3>Contact</h3><ul>
      <li><a href="{wa_hello}">WhatsApp {wa_show}</a></li><li><a href="{wa_buy}">Instant book orders: 0771 340 168</a></li><li><a href="mailto:{email}">{email}</a></li>
      <li>Kadoma, Zimbabwe</li><li><a href="contact.html">Contact &amp; get involved</a></li></ul></div>
  </div>
  <div class="wrap foot-base">
    <p>&copy; {year} EchoRoots.org — Wisdom carried forward.</p>
    <p><a href="terms.html">Terms</a> · <a href="privacy.html">Privacy</a></p>
  </div>
</footer>
<div class="wa-wrap"><div class="wa-menu" id="wa-menu" hidden>
  <p class="wa-menu-h">How can we help?</p>
  <a class="wa-opt" href="{wa_buy}"><strong>Buy a guide or book</strong><span>Automatic: pay by EcoCash or InnBucks and get your PDF in minutes, day or night.</span></a>
  <a class="wa-opt" href="{wa_hello}"><strong>Talk to a person</strong><span>Quotes, websites, design, photography, training and questions.</span></a>
</div>
<button class="wa-float" type="button" aria-expanded="false" aria-controls="wa-menu">{wa_icon_fill}<span>Chat with us</span></button></div>
<script src="site.js?v=6" defer></script>
</body>
</html>
"""

ORG = {
    "@context": "https://schema.org", "@type": "Organization", "name": "EchoRoots", "url": BASE,
    "logo": BASE + "img/logo-full.png", "email": EMAIL, "telephone": "+" + WA_MAIN,
    "slogan": "Rooted in Heritage. Echoing Forward.",
    "address": {"@type": "PostalAddress", "addressLocality": "Kadoma", "addressCountry": "ZW"},
}


def nav_html(page):
    return ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == page else ""}>{l}</a>' for h, l in NAV)


def write(page, title, desc, body, jsonld=None):
    ld = jsonld if jsonld is not None else ORG
    url = BASE + ('' if page == 'index.html' else page)
    doc = HEAD.format(title=E(title), desc=E(desc), url=url, base=BASE, nav=nav_html(page),
                      jsonld=f'<script type="application/ld+json">{json.dumps(ld)}</script>') + body + FOOT.format(
        email=EMAIL, year=YEAR, wa_show=WA_MAIN_SHOW, wa_hello=wa(WA_MAIN, 'Hello EchoRoots, '),
        wa_icon=icon('wa', 'ic', True), wa_icon_fill=icon('wa', 'ic', True), wa_buy=wa(WA_BOOKS, 'Hi, I want to see your ebooks'))
    open(os.path.join(OUT, page), 'w', encoding='utf-8').write(doc)


def note(text):
    return f'<aside class="hnote"><span>Heritage Note</span><p>{text}</p></aside>'


def page_hero(kicker, title, lead, extra=''):
    return f'''<section class="phero"><div class="rings" aria-hidden="true"></div><div class="wrap">
<p class="eyebrow light">{kicker}</p><h1>{title}</h1><p class="lead light">{lead}</p>{extra}</div></section>'''


def pay_box():
    return f'''<div class="pay">
  <div><h3>{icon('bolt')} In Zimbabwe</h3><p>Pay with <strong>EcoCash</strong> or <strong>InnBucks</strong>. You get the payment details on WhatsApp, send your proof of payment, and receive your order.</p></div>
  <div><h3>{icon('globe')} Outside Zimbabwe</h3><p>Send with <strong>Mukuru</strong> to <strong>Cuthbert Chimanga, +263 77 320 5748</strong> (the same number as our EcoCash). Then send a photo of your Mukuru receipt on WhatsApp and we deliver your order. Using WorldRemit or another service? Message us for details.</p></div>
  <div><h3>{icon('shield')} Simple &amp; safe</h3><p>Talk to a real person before you pay. Digital products are delivered straight to your WhatsApp or email.</p></div>
</div>'''


def product_card(p, small=False):
    cat, lvl = PMETA.get(p['id'], ('', ''))
    return f'''<article class="prod" id="{p['id']}" data-cat="{E(cat)}">
  <a class="prod-img" href="{wa(p['wa'], p['msg'])}"><img src="{p['img']}" alt="{E(p['name'])} cover" loading="lazy" width="350" height="496"></a>
  <div class="prod-body"><p class="prod-tag">{p['tag']}</p>{f'<span class="lvl lvl-{lvl.lower()}">{lvl}</span>' if lvl else ''}<h3>{E(p['name'])}</h3>
  {'' if small else f"<p>{E(p['blurb'])}</p>"}
  <p class="prod-meta">{p['pages']} · instant delivery</p>
  <div class="prod-buy"><span class="price">${p['price']}</span><a class="btn sm" href="{wa(p['wa'], p['msg'])}">{icon('wa', 'ic', True)} Buy now</a></div></div>
</article>'''


import datetime as _dt
def nice_date(d):
    return _dt.date.fromisoformat(d).strftime('%-d %B %Y')


def skill_card(a):
    return f'''<a class="skill" href="skill-{a['slug']}.html"><p class="skill-cat">{E(a['cat'])}</p><h3>{E(a['title'])}</h3><p>{E(a['desc'])}</p><span class="skill-meta">{a['mins']} min read · {nice_date(a['date'])}</span></a>'''


def skills_pages():
    cats = sorted({a['cat'] for a in SKILLS})
    chips = '<button class="chip on" data-f="all">All</button>' + ''.join(f'<button class="chip" data-f="{E(c)}">{E(c)}</button>' for c in cats)
    cards = ''.join(f'<div class="sk-wrap" data-cat="{E(a["cat"])}">{skill_card(a)}</div>' for a in SKILLS)
    body = page_hero('Skills &amp; how-tos', 'Learn something useful today.', 'Free, practical guides on business, farming, language and digital skills, written for real Zimbabwean homes and budgets. New skills are added regularly.') + f'''
<section class="sec"><div class="wrap">
  <div class="chips sk-chips" role="group" aria-label="Filter by topic">{chips}</div>
  <div class="skill-cards" id="sk">{cards}</div>
  <div class="submit-box"><h3>What should we teach next?</h3><p>Tell us the skill you want to learn and we will write a guide on it.</p><a class="btn" href="{wa(WA_MAIN, 'Hi EchoRoots, please write a guide on: ')}">Suggest a skill</a></div>
</div></section>'''
    write('skills.html', 'Free Skills & How-to Guides — EchoRoots', 'Free practical how-to guides: small business, broiler farming, dishwashing liquid, Shona compositions, phone design skills and more.', body)
    for i, a in enumerate(SKILLS):
        kind, ref = a['cta']
        if kind == 'product':
            p = next(x for x in PRODUCTS if x['id'] == ref)
            cta = f'''<div class="upsell"><img src="{p['img']}" alt="" width="350" height="496" loading="lazy"><div><p class="eyebrow">Go further</p><h2>{E(p['name'])}</h2><p>{E(p['blurb'])}</p>
<div class="prod-buy"><span class="price">${p['price']}</span><a class="btn" href="{wa(p['wa'], p['msg'])}">{icon('wa', 'ic', True)} Get it now</a></div></div></div>'''
        else:
            sv = next(x for x in SERVICES if x['id'] == ref)
            lo = min(q[1] for q in sv['packages'])
            cta = f'''<div class="submit-box"><p class="eyebrow light">Rather have a professional do it?</p><h3>{sv['name']} by EchoRoots, from ${lo}</h3><p>{sv['blurb']}</p><a class="btn" href="services.html#{sv['id']}">See packages</a></div>'''
        more = ''.join(skill_card(b) for b in [x for x in SKILLS if x is not a][:3])
        url = BASE + f"skill-{a['slug']}.html"
        share = f'''<div class="share"><span>Share this skill:</span><a href="https://wa.me/?text={quote(a['title'] + ' ' + url)}">{icon('wa', 'ic', True)} WhatsApp</a><a href="https://www.facebook.com/sharer/sharer.php?u={quote(url)}">Facebook</a></div>'''
        body = f'''<section class="phero"><div class="rings" aria-hidden="true"></div><div class="wrap narrow"><p class="eyebrow light"><a class="crumb" href="skills.html">Skills</a> · {E(a['cat'])}</p><h1 class="art-h1">{E(a['title'])}</h1>
<p class="lead light">{E(a['desc'])}</p><p class="art-meta">{a['mins']} min read · {nice_date(a['date'])} · EchoRoots</p></div></section>
<section class="sec"><div class="wrap narrow"><article class="article">{a['body']}</article>{share}{cta}
<h2 class="more-h">More skills</h2><div class="skill-cards">{more}</div></div></section>'''
        ld = [ORG, {"@context": "https://schema.org", "@type": "Article", "headline": a['title'], "description": a['desc'], "datePublished": a['date'],
                    "author": {"@type": "Organization", "name": "EchoRoots"}, "publisher": {"@type": "Organization", "name": "EchoRoots", "logo": {"@type": "ImageObject", "url": BASE + "img/logo-full.png"}},
                    "mainEntityOfPage": url, "image": BASE + "img/og.jpg"}]
        write(f"skill-{a['slug']}.html", f"{a['title']} — EchoRoots", a['desc'], body, ld)


# ---------------------------------------------------------------- pages
def home():
    svc = ''.join(f'''<a class="svc" href="services.html#{s['id']}"><span class="svc-ic">{icon(s['icon'])}</span><h3>{s['name']}</h3>
<p>{s['blurb']}</p><span class="from">From <strong>${min(p[1] for p in s['packages'])}</strong></span></a>''' for s in SERVICES)
    prods = ''.join(product_card(p, small=True) for k in ['cook', 'cakes', 'cakedeco', 'poultry'] for p in PRODUCTS if p['id'] == k)
    pv = PROVERBS[0]
    body = f'''
<section class="hero"><div class="rings" aria-hidden="true"></div>
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <p class="eyebrow light">Heritage · Learning · Creative studio</p>
      <h1>Rooted in heritage.<br><em>Built for the world.</em></h1>
      <p class="lead light">EchoRoots carries Zimbabwean wisdom into the digital age. We publish proverbs, stories and practical guides, and we build websites, brands and skills for people and businesses at home and in the diaspora.</p>
      <div class="actions"><a class="btn" href="services.html">Hire our studio</a><a class="btn ghost light" href="shop.html">Browse the shop</a></div>
      <ul class="hero-points"><li>{icon('check')} No monthly hosting fees on our websites</li><li>{icon('check')} Pay by EcoCash, InnBucks or Mukuru from abroad</li><li>{icon('check')} Reply on WhatsApp, usually the same day</li></ul>
    </div>
    <div class="hero-art"><img src="img/logo-full.png" alt="EchoRoots emblem: roots growing from an open book into a spear carrying two USB drives" width="512" height="512"></div>
  </div>
</section>

<section class="strip"><div class="wrap strip-in">
  <div><strong>4</strong><span>creative &amp; digital services</span></div>
  <div><strong>{len(PRODUCTS)}</strong><span>practical guides &amp; packs</span></div>
  <div><strong>{len(BANK)}</strong><span>Shona proverbs in the archive</span></div>
  <div><strong>2</strong><span>languages: English &amp; Shona</span></div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">The EchoRoots studio</p><h2>Professional work at honest prices</h2>
  <p>Clear packages, real people and modern tools. Every project carries the same care we give our heritage work.</p></div>
  <div class="svcs">{svc}</div>
  <p class="center more"><a class="btn outline" href="services.html">See all packages &amp; prices</a></p>
</div></section>

<section class="sec alt"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">The shop</p><h2>Guides that pay for themselves</h2>
  <p>Practical, beautifully designed PDF guides, delivered to your WhatsApp in minutes.</p></div>
  <div class="prods">{prods}</div>
  <p class="center more"><a class="btn outline" href="shop.html">Visit the shop</a></p>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">Learn a skill today</p><h2>Practical skills, free to read</h2><p>Short, clear guides on business, farming, language and digital skills, with new ones added regularly.</p></div>
  <div class="skill-cards">{''.join(skill_card(a) for a in SKILLS[:3])}</div>
  <p class="center more"><a class="btn outline" href="skills.html">See all skills</a></p>
</div></section>

<section class="pvband"><div class="wrap pv-week" id="pv-week">
  <p class="eyebrow light">Proverb of the week · Tsumo yevhiki</p>
  <blockquote><p lang="sn" class="pvw-sn">{pv[0]}</p><p class="pvw-en">“{pv[1]}”</p><footer class="pvw-mean">{pv[2]}</footer></blockquote>
  <a class="link light" href="proverbs.html">Explore the proverb archive →</a>
</div></section>

<section class="sec"><div class="wrap two">
  <div>
    <p class="eyebrow">Our roots</p>
    <h2>A tree without roots cannot stand.</h2>
    <p>EchoRoots began in Kadoma with a simple belief: our heritage is not something to leave behind on the way to the future. It is how we get there.</p>
    <p>We keep Shona proverbs, stories and traditions alive in clear English for a global audience, and we use the same skills to help people and businesses grow online. Every page carries a <strong>Heritage Note</strong>, a small reminder of where we come from.</p>
    <a class="link" href="about.html">Read our story →</a>
  </div>
  <figure class="symbol">
    <img src="img/emblem.png" alt="" width="456" height="342" loading="lazy">
    <figcaption><strong>The spear that carries USBs.</strong> The spear stands for protection, memory and courage; the USB drives are the tools of today. Together they say: we defend our heritage by carrying it into the digital world.</figcaption>
  </figure>
</div></section>

<section class="sec alt"><div class="wrap support-cta">
  <span class="big-ic">{icon('heart')}</span>
  <div><h2>Help keep the roots alive</h2><p>Your support funds new proverbs, stories, printed posters for rural schools and free digital-skills workshops for young people.</p></div>
  <a class="btn" href="support.html">Support EchoRoots</a>
</div></section>
'''
    write('index.html', 'EchoRoots — Zimbabwean Heritage, Learning & Creative Studio',
          'EchoRoots: Shona proverbs and heritage learning, practical guides, and a creative studio for websites, logos, photography and digital training. Based in Zimbabwe, serving the world.', body)


def services():
    blocks = []
    for s in SERVICES:
        pk = ''.join(f'''<div class="pkg{' featured' if i == 1 else ''}">{'<p class="badge">Most popular</p>' if i == 1 else ''}<h4>{E(n)}</h4>
<p class="pkg-price"><span>from</span> ${p}</p><p>{E(d)}</p>
<a class="btn {'sm' if i == 1 else 'sm outline'}" href="{wa(WA_MAIN, f'Hi EchoRoots, I am interested in: {s["name"]} - {n} (from ${p}).')}">Book this</a></div>'''
                     for i, (n, p, d) in enumerate(s['packages']))
        blocks.append(f'''<section class="svc-block" id="{s['id']}"><div class="svc-intro"><span class="svc-ic">{icon(s['icon'])}</span><div><h2>{s['name']}</h2><p>{s['blurb']}</p>{PORTF if s['id']=='photo-video' else ''}</div></div>
<div class="pkgs">{pk}</div></section>''')
    steps = [('Tell us what you need', 'Send a WhatsApp message or email with your idea, budget and deadline.'),
             ('Get a clear quote', 'We reply with a fixed price, what is included and a delivery date.'),
             ('Pay a deposit', '50% to start (EcoCash, InnBucks or international transfer), balance on delivery.'),
             ('Receive & review', 'You check the work and request changes before final delivery.')]
    st = ''.join(f'<li><span>{i+1}</span><h3>{a}</h3><p>{b}</p></li>' for i, (a, b) in enumerate(steps))
    faqs = [('Do you work with clients outside Zimbabwe?', 'Yes. Websites, design and training can all be done remotely. Diaspora clients pay by money-transfer service, and we work over WhatsApp, email and video calls.'),
            ('Are there monthly fees for websites?', 'Our standard setup uses free, fast hosting, so you only pay for your domain name (usually about $10-20 a year). If you need special features, we explain any costs upfront.'),
            ('How fast can you deliver?', 'Logos in 3-5 days, starter websites in about a week, business sites in 2-3 weeks. Urgent work is possible; ask us.'),
            ('Are these prices fixed?', 'They are starting prices. Larger or more complex projects are quoted individually, always before any work starts.')]
    fq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faqs)
    body = page_hero('The EchoRoots studio', 'Creative &amp; digital services', 'Websites, brands, photography and training, done properly, priced clearly and delivered on time.',
                     f'<div class="actions"><a class="btn" href="#quote">Get a free quote</a><a class="btn ghost light" href="{wa(WA_MAIN, "Hello EchoRoots, I have a question about your services.")}">Ask a question</a></div>') + f'''
<section class="sec"><div class="wrap">{''.join(blocks)}</div></section>
<section class="sec alt"><div class="wrap"><div class="sec-head"><p class="eyebrow">How it works</p><h2>Four simple steps</h2></div><ol class="steps">{st}</ol>
{pay_box()}</div></section>
<section class="sec"><div class="wrap narrow"><div class="sec-head"><p class="eyebrow">Questions</p><h2>Frequently asked</h2></div><div class="faq">{fq}</div></div></section>
<section class="sec alt" id="quote"><div class="wrap narrow quote">
  <h2>Get a free quote</h2><p>Fill this in and press send. It opens WhatsApp with your message ready to go.</p>
  <form id="quote-form" class="qform" data-wa="{WA_MAIN}">
    <label>Your name<input name="name" required autocomplete="name"></label>
    <label>Service<select name="service">{''.join(f"<option>{s['name']}</option>" for s in SERVICES)}<option>Something else</option></select></label>
    <label>Budget (USD)<input name="budget" inputmode="numeric" placeholder="e.g. 150"></label>
    <label class="full">Tell us about your project<textarea name="details" rows="4" required placeholder="What do you need, and by when?"></textarea></label>
    <button class="btn full" type="submit">{icon('wa', 'ic', True)} Send on WhatsApp</button>
  </form>
  {note('“Kandiro kanoenda kunobva kamwe.” A small plate goes where another came from. Good work returns good work.')}
</div></section>
'''
    ld = [ORG] + [{"@context": "https://schema.org", "@type": "Service", "name": s['name'], "provider": {"@type": "Organization", "name": "EchoRoots"},
                   "areaServed": "Worldwide", "offers": [{"@type": "Offer", "name": n, "price": p, "priceCurrency": "USD"} for n, p, d in s['packages']]} for s in SERVICES]
    write('services.html', 'Website Design, Logos, Photography & Training — EchoRoots Studio',
          'Affordable website design, logo and graphic design, photography, video and digital skills training from EchoRoots in Zimbabwe. Clear packages from $10.', body, ld)


def ladder():
    cols = []
    for c in CATS:
        rows = []
        for lv in LEVELS:
            have = [p for p in PRODUCTS if PMETA.get(p['id']) == (c, lv)]
            soon = [x for x in COMING if x[0] == c and x[1] == lv]
            items = ''.join(f'<li><a href="#{p["id"]}">{E(p["name"])}</a> <span class="lp-price">${p["price"]}</span></li>' for p in have)
            items += ''.join(f'<li class="soon"><a href="{wa(WA_BOOKS, "Hi, please RESERVE " + x[2] + " for me when it is ready")}" title="{E(x[4])}">{E(x[2])}</a> <span class="lp-price">${x[3]}</span> <span class="lp-soon">Coming soon · reserve</span></li>' for x in soon)
            if items:
                rows.append(f'<div class="lp-step"><span class="lvl lvl-{lv.lower()}">{lv}</span><ul>{items}</ul></div>')
        cols.append(f'<div class="lp-col"><h3>{E(c)}</h3>{"".join(rows)}</div>')
    return f'''<div class="paths" id="paths"><p class="eyebrow">Learning paths</p><h2>Start where you are. Grow step by step.</h2>
<p class="muted">Every topic now has levels. Begin with a <strong>Starter</strong> guide, move up to <strong>Intermediate</strong> once you are selling, and use <strong>Advanced</strong> to grow into a real business. Books marked “coming soon” can be reserved on WhatsApp: you will be the first to get them.</p>
<div class="lp-grid">{"".join(cols)}</div></div>'''


def shop():
    cards = ''.join(product_card(p) for p in PRODUCTS)
    chips = '<div class="chips sh-chips"><button class="chip on" data-f="all">All guides</button>' + ''.join(f'<button class="chip" data-f="{E(c)}">{E(c)}</button>' for c in CATS if any(PMETA.get(p['id'], ('',))[0] == c for p in PRODUCTS)) + '</div>'
    body = page_hero('The EchoRoots shop', 'Practical guides &amp; heritage packs', 'Download, print and use today. Every guide is written for real Zimbabwean homes and budgets, and delivered straight to your WhatsApp.') + f'''
<section class="sec"><div class="wrap">
  <div class="bundle club"><div><p class="eyebrow">New &middot; EchoRoots Reading Club</p><h2>Read more, pay less: from $3 a month</h2><p><strong>Bronze</strong> $3 ({club_n(0)} books) &middot; <strong>Gold</strong> $6 ({club_n(1)} books, most popular) &middot; <strong>Diamond</strong> $10 (all {len(PRODUCTS)} books plus every new one). Each level includes the one below, and upgrading costs only the difference.</p></div>
  <a class="btn" href="club.html">See the levels</a></div>
  <div class="bundle"><div><p class="eyebrow">Best value</p><h2>All 5 home &amp; business guides for $7</h2><p>Cook &amp; Bake, Broiler Profits, Lunchbox Meals, Making Money with Liquid Soap and Smoothies, Juices &amp; Cappuccino together, worth $10.</p></div>
  <a class="btn" href="{wa(WA_BOOKS, 'Hi, I want the bundle of all books')}">{icon('wa', 'ic', True)} Get the bundle</a></div>
  <div class="bundle club" style="background:#7a1f45"><div><p class="eyebrow" style="color:#f2b134">Free &middot; EchoRoots Cake Doctor</p><h2>Why did my cake fail?</h2><p>Our free guide to 19 common cake problems, why they happen and how to fix them, plus what to do in a power cut and how altitude affects your baking. Sent free to your WhatsApp.</p></div>
  <a class="btn" href="{wa(WA_BOOKS, 'CAKE TIPS')}">{icon('wa', 'ic', True)} Get it free</a></div>
  {ladder()}
  {chips}
  <div class="prods five" id="shopgrid">{cards}</div>
  <div class="how"><h3>How buying works</h3><ol><li>Press <strong>Buy now</strong>. WhatsApp opens with your order ready.</li><li>Send the message: our automatic assistant replies with the payment details, day or night.</li><li>Pay, send your payment screenshot, and your PDF arrives in minutes.</li></ol></div>
  {pay_box()}
</div></section>
'''
    ld = [ORG] + [{"@context": "https://schema.org", "@type": "Product", "name": p['name'], "image": BASE + p['img'], "description": p['blurb'],
                   "brand": {"@type": "Brand", "name": "EchoRoots"},
                   "offers": {"@type": "Offer", "price": p['price'], "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": BASE + 'shop.html#' + p['id']}} for p in PRODUCTS]
    write('shop.html', 'Shop — Practical Guides & Proverb Posters | EchoRoots',
          f'{len(PRODUCTS)} practical PDF guides for Zimbabwe, from Starter to Advanced: baking, cakes, peanut butter, broilers, egg layers, gardening, soap and Shona proverbs. From $1, delivered on WhatsApp.', body, ld)


def club_books(i):
    ids = [x for t in CLUB[:i + 1] for x in t[3]]
    return [p for p in PRODUCTS if p['id'] in ids]


def club_n(i):
    return len(club_books(i))


def club():
    byid = {p['id']: p for p in PRODUCTS}
    medals = ['🥉', '🥇', '💎']
    cards = []
    for i, (key, name, price, ids, line) in enumerate(CLUB):
        books = club_books(i)
        worth = sum(p['price'] for p in books)
        adds = ''.join(f'<li>{E(byid[x]["name"])}</li>' for x in ids if x in byid)
        extra = f'<p class="tier-inc">Everything in {CLUB[i - 1][1]}, plus:</p>' if i else ''
        top = ' <strong>+ every new book</strong>' if i == len(CLUB) - 1 else ''
        pop = '<span class="tier-pop">Most popular</span>' if key == 'gold' else ''
        cards.append(f'''<div class="tier tier-{key}">{pop}<p class="tier-name">{medals[i]} {name}</p>
<p class="tier-price"><b>${price}</b> / 30 days</p>
<p class="tier-books">{len(books)} ebooks, worth ${worth}{top}</p>
<p class="muted">{E(line)}</p>{extra}<ul class="tier-list">{adds}</ul>
<a class="btn{'' if key == 'gold' else ' outline'}" href="{wa(WA_BOOKS, 'join ' + key)}">{icon('wa', 'ic', True)} Join {name}</a></div>''')
    rows = ''.join(f'<tr><td>{E(p["name"])}</td>' + ''.join(f'<td>{"✓" if p in club_books(j) else "—"}</td>' for j in range(len(CLUB))) + '</tr>' for p in PRODUCTS)
    css = '''<style>.tiers{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px;margin:10px 0 30px}
.tier{position:relative;border-radius:18px;padding:22px;background:#fffaf0;border:2px solid #e8dcc0;display:flex;flex-direction:column;justify-content:flex-start!important;align-content:flex-start;gap:8px}.tier>*{flex:0 0 auto}.tier .tier-list{flex:1 1 auto}
.tier-bronze{border-color:#b07a45}.tier-gold{border-color:#d6a21e;box-shadow:0 10px 30px rgba(214,162,30,.25)}.tier-diamond{border-color:#1d3f8f;background:linear-gradient(160deg,#0f1f47,#1d3f8f);color:#fff}
.tier-diamond,.tier-diamond p,.tier-diamond li,.tier-diamond b,.tier-diamond .tier-name,.tier-diamond .tier-books{color:#fff!important}.tier-diamond .muted,.tier-diamond .tier-inc{color:#dfe6ff!important}.tier p{margin:0}.tier-name{font-size:1.35rem;font-weight:800;margin:0}.tier-price b{font-size:2.2rem}.tier-price{margin:0}
.tier-books{font-weight:700;margin:0}.tier-inc{font-weight:700;margin:6px 0 0}.tier-list{margin:0 0 12px 18px;padding:0;font-size:.92rem;flex:1}
.tier-pop{position:absolute;top:-12px;right:16px;background:#d6a21e;color:#1a1306;font-weight:800;font-size:.78rem;padding:4px 10px;border-radius:999px}
.tier .btn{align-self:flex-start}.tier-diamond .btn.outline{color:#fff;border-color:#f2b134}
.ctable{width:100%;border-collapse:collapse;font-size:.9rem}.ctable th,.ctable td{padding:6px 8px;border-bottom:1px solid #eadfca;text-align:center}.ctable td:first-child,.ctable th:first-child{text-align:left}
.ctable-wrap{overflow-x:auto;max-height:520px;overflow-y:auto;border:1px solid #eadfca;border-radius:12px}</style>'''
    body = css + page_hero('EchoRoots Reading Club', 'Read more. Pay less. Grow faster.', f'One monthly membership, three levels. Every step up unlocks more books, never just a higher price. Upgrade any time and pay only the difference.') + f'''
<section class="sec"><div class="wrap">
  <div class="tiers">{"".join(cards)}</div>
  <div class="how"><h3>How the Reading Club works</h3><ol>
    <li>Press <strong>Join</strong> on the level you want. WhatsApp opens with your choice ready: just send it.</li>
    <li>Our assistant replies with the payment details. Pay with EcoCash or InnBucks and send your payment screenshot.</li>
    <li>Your membership starts straight away. Reply with a book number to get any book in your level, as many as you like, for 30 days.</li>
    <li>We remind you before it ends. No automatic charges. Renew, upgrade or stop: your choice.</li></ol>
    <p class="muted">Upgrading? You only pay the difference (Bronze to Gold $3, Gold to Diamond $4) and keep the same end date. Already a member? Message <strong>BOOKS</strong> to see your list.</p></div>
  <h2 style="margin-top:30px">Which books are in each level?</h2>
  <div class="ctable-wrap"><table class="ctable"><thead><tr><th>Book</th>{"".join(f"<th>{t[1]}</th>" for t in CLUB)}</tr></thead><tbody>{rows}</tbody></table></div>
  <p class="muted" style="margin-top:14px">Prefer just one book? Every guide can still be bought on its own in the <a class="link" href="shop.html">shop</a>.</p>
  {pay_box()}
</div></section>
'''
    write('club.html', 'EchoRoots Reading Club — Bronze, Gold & Diamond Ebook Membership',
          f'Join the EchoRoots Reading Club: Bronze $3, Gold $6 or Diamond $10 a month for up to all {len(PRODUCTS)} practical Zimbabwean ebooks, delivered on WhatsApp.', body)


def support():
    tiers = ''.join(f'''<div class="tier{' featured' if i == 1 else ''}"><h3>{n}</h3><p class="pkg-price">${a}</p><p>{d}</p>
<a class="btn sm{'' if i == 1 else ' outline'}" href="{wa(WA_MAIN, f'Hi EchoRoots, I would like to support you with the {n} gift (${a}).')}">Give ${a}</a></div>''' for i, (n, a, d) in enumerate(SUPPORT_TIERS))
    body = page_hero('Support our work', 'Help keep the roots alive', 'EchoRoots is independent. Your gift funds new proverbs and stories, printed posters for rural schools and free digital-skills workshops for young people.') + f'''
<section class="sec"><div class="wrap">
  <div class="tiers">{tiers}</div>
  <p class="center muted">Any amount helps. <a href="{wa(WA_MAIN, 'Hi EchoRoots, I would like to support your work.')}">Choose your own amount →</a></p>
  {pay_box()}
  <div class="two-cards">
    <div class="card"><h3>Sponsor a school</h3><p>Fund a set of printed Tsumo proverb posters and a heritage lesson for a school of your choice, a meaningful gift from the diaspora to your home area.</p><a class="link" href="{wa(WA_MAIN, 'Hi EchoRoots, I want to sponsor posters for a school.')}">Talk to us →</a></div>
    <div class="card"><h3>Partner with us</h3><p>Organisations, schools and businesses can partner on heritage projects, workshops and content. We credit partners on our site.</p><a class="link" href="contact.html#partner">Partnership details →</a></div>
  </div>
  {note('“Rume rimwe harikombi churu.” One man cannot surround an anthill. Together, we can.')}
</div></section>
'''
    write('support.html', 'Support EchoRoots — Keep Zimbabwean Heritage Alive', 'Support EchoRoots with a gift from Zimbabwe or abroad. Fund proverbs, school posters and free digital-skills workshops.', body)


def about():
    body = page_hero('About EchoRoots', 'Where heritage meets digital resilience.', 'We are building a home for indigenous wisdom on the internet, and helping people grow with the tools of tomorrow.') + f'''
<section class="sec"><div class="wrap two">
  <div>
    <h2>Our mission</h2><p>To empower learners and communities through indigenous languages, visual storytelling and digital skills.</p>
    <h2>Our vision</h2><p>A multilingual, culturally rooted digital future where every voice echoes with pride.</p>
    <h2>What we do</h2>
    <ul class="ticks">
      <li>{icon('book')} <span><strong>Heritage publishing:</strong> Shona proverbs, stories and lessons in clear English, free to read.</span></li>
      <li>{icon('pen')} <span><strong>Creative studio:</strong> websites, logos, photography and video for people and businesses.</span></li>
      <li>{icon('learn')} <span><strong>Digital skills:</strong> practical training so more people can learn, work and earn online.</span></li>
      <li>{icon('bolt')} <span><strong>Practical guides:</strong> affordable PDF guides on cooking, farming and small business.</span></li>
    </ul>
  </div>
  <figure class="symbol">
    <img src="img/logo-full.png" alt="EchoRoots logo" width="512" height="512" loading="lazy">
    <figcaption><strong>Our emblem.</strong> Roots grow from an open book of knowledge (<em>Liber Scientiae</em>, the book of knowledge; <em>Arbor Cognitionis</em>, the tree of understanding). From the roots rises a spear carrying two USB drives: heritage, defended and carried forward with modern tools.</figcaption>
  </figure>
</div></section>
<section class="sec alt"><div class="wrap narrow">
  <h2>The meaning of the name</h2>
  <p><strong>Echo</strong>: voices, stories and proverbs that travel from one generation to the next. <strong>Roots</strong>: the ancestral wisdom and languages that hold us steady. EchoRoots is where those voices are recorded, taught and passed on, and where that same spirit of craft is offered as a service.</p>
  <h2>Our values</h2>
  <div class="values"><div><h3>Honesty</h3><p>Clear prices, real timelines, no surprises.</p></div><div><h3>Craft</h3><p>Work we are proud to sign, every time.</p></div><div><h3>Community</h3><p>Part of what we earn goes back into free heritage content.</p></div></div>
  {note('“Chinokura chinokotama.” What grows, bends. As we grow, we stay humble and keep learning.')}
</div></section>
'''
    write('about.html', 'About EchoRoots — Our Story, Mission & Symbol', 'The story, mission and symbol behind EchoRoots: Zimbabwean heritage carried into the digital age.', body)


def proverbs():
    import itertools
    themes = sorted({p[3] for p in PROVERBS})
    chips = '<button class="chip on" data-f="all">All</button>' + ''.join(f'<button class="chip" data-f="{t}">{t}</button>' for t in themes)
    cards = ''.join(f'''<article class="pv" data-theme="{E(t)}" data-text="{E((sn + ' ' + en + ' ' + m).lower())}">
<p class="pv-theme">{t}</p><h3 lang="sn">{E(sn)}</h3><p class="pv-en">“{E(en)}”</p><p class="pv-mean">{E(m)}</p></article>''' for sn, en, m, t in PROVERBS)
    groups = [(k, list(g)) for k, g in itertools.groupby(enumerate(BANK, 1), key=lambda x: x[1][0].upper())]
    letters = ''.join(f'<a href="#l-{k}">{k}</a>' for k, _ in groups)
    bank = ''.join(f'''<section class="bank-l" id="l-{k}"><h3 class="bank-letter">{k}</h3><ol class="bank-list" start="{g[0][0]}">''' +
                   ''.join(f'<li lang="sn" data-text="{E(p.lower())}">{E(p)}</li>' for i, p in g) + '</ol></section>' for k, g in groups)
    book = next(p for p in PRODUCTS if p['id'] == 'tsumo-bank')
    poster = PRODUCTS[0]
    body = page_hero('Tsumo · Shona proverb archive', f'{len(BANK)} Shona proverbs, from A to Z.', 'The largest free Shona proverb bank online that we know of, with featured proverbs explained in English. Search, browse by letter, and use them in class, at work or at home.',
                     '<div class="actions"><a class="btn" href="#bank">Browse all proverbs</a><a class="btn ghost light" href="#featured">Proverbs with meanings</a></div>') + f'''
<section class="sec" id="featured"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">Featured</p><h2>Proverbs explained in English</h2><p>Each one with a translation and its meaning today.</p></div>
  <div class="tools"><label class="search"><span class="sr">Search featured proverbs</span><input id="q" type="search" placeholder="Search: family, truth, anthill…"></label><div class="chips" role="group" aria-label="Filter by theme">{chips}</div></div>
  <p id="count" class="muted" aria-live="polite"></p>
  <div class="pvs" id="pvs">{cards}</div>
</div></section>
<section class="sec alt" id="bank"><div class="wrap">
  <div class="sec-head"><p class="eyebrow">Tsumo Bank</p><h2>All {len(BANK)} proverbs, A to Z</h2><p>In Shona. Know the meaning of one? <a href="{wa(WA_MAIN, 'Hi EchoRoots, here is the meaning of a proverb: ')}">Send it to us</a> and help build the English edition.</p></div>
  <div class="bank-tools"><label class="search"><span class="sr">Search all proverbs</span><input id="bq" type="search" placeholder="Search all {len(BANK)} proverbs, e.g. mombe, mwana, zuva"></label><p id="bcount" class="muted" aria-live="polite"></p></div>
  <nav class="letters" aria-label="Jump to letter">{letters}</nav>
  <div class="bank">{bank}</div>
  <div class="upsell"><img src="{book['img']}" alt="" width="350" height="496" loading="lazy"><div><p class="eyebrow">Take it with you</p><h2>The Tsumo Bank book: all {len(BANK)} proverbs in one PDF</h2><p>{book['blurb']} Read it offline, print it, or keep it on your phone for revision.</p>
  <div class="prod-buy"><span class="price">${book['price']}</span><a class="btn" href="{wa(book['wa'], book['msg'])}">{icon('wa', 'ic', True)} Buy the book</a></div>
  <p class="muted small">Also available: <a href="shop.html#posters">{poster['name']}</a>, {len(PROVERBS)} illustrated A4 posters for ${poster['price']}.</p></div></div>
  <div class="submit-box"><h3>Know a proverb we don’t have?</h3><p>Send it in Shona (or any Zimbabwean language) with its meaning and where you learned it. Contributors are credited.</p><a class="btn" href="{wa(WA_MAIN, 'Hi EchoRoots, here is a proverb for the archive: ')}">Submit a proverb</a></div>
</div></section>
'''
    write('proverbs.html', f'{len(BANK)} Shona Proverbs (Tsumo) A–Z with English Meanings — EchoRoots',
          f'Free archive of {len(BANK)} Shona proverbs (tsumo) from A to Z, with featured proverbs explained in English. For Shona compositions, exam revision, teachers and families.', body)


def section_page(page, kicker, title, lead, items, notetext, desc, cta):
    cards = ''.join(f'''<article class="item" id="{i[0]}"><p class="status s-{i[3].lower()}">{i[3]}</p><h3>{i[1]}</h3><p>{i[2]}</p></article>''' for i in items)
    body = page_hero(kicker, title, lead) + f'''
<section class="sec"><div class="wrap"><div class="items">{cards}</div>{cta}{note(notetext)}</div></section>'''
    write(page, f'{title} — EchoRoots', desc, body)


def learn():
    cta = f'''<div class="submit-box"><h3>Learn with a real teacher</h3><p>Book one-on-one lessons, a group workshop or our 4-week Earn Online course.</p><a class="btn" href="services.html#training">See training options</a></div>'''
    section_page('learn.html', 'Dzidzo · Learning', 'Learning through language, legacy and light.',
                 'English-first learning enriched with heritage, plus practical digital skills for learners, parents and educators.',
                 [('training', 'Digital Skills Training', 'Computers, phones, online safety and earning online, taught in person or remotely.', 'Available'),
                  ('posters', 'Proverb Poster Pack', '14 print-ready Shona proverb posters with English meanings for classrooms and homes.', 'Available'),
                  ('lesson-kits', 'Bilingual Lesson Kits', 'Handouts and slides that pair a Shona proverb or story with an English lesson.', 'Coming soon'),
                  ('english', 'English Through Heritage', 'Reading and writing practice built around our own stories, so English feels familiar.', 'Coming soon'),
                  ('offline', 'Offline Packs', 'Lightweight printable lesson packs for learners with little or no connectivity.', 'Planned'),
                  ('educators', 'Educator Guides', 'Discussion questions and activities for every proverb, for teachers and learning circles.', 'Planned')],
                 '“Kure kwegava ndokusina mutsubvu.” Far, for the jackal, is only where there is no fruit. When we truly want to learn, no road is too long.',
                 'Dzidzo: digital skills training, proverb posters, bilingual lesson kits and English through heritage from EchoRoots.', cta)


def heritage():
    cta = f'''<div class="submit-box"><h3>Share your family’s story</h3><p>Do you know a folk tale, a custom or an elder whose memories should be recorded? We would love to hear from you.</p><a class="btn" href="{wa(WA_MAIN, 'Hi EchoRoots, I have a heritage story to share: ')}">Share a story</a></div>'''
    section_page('heritage.html', 'Nhaka · Heritage', 'What our ancestors left us.', 'Stories, echoes and traditions, gathered with respect and kept for the generations to come.',
                 [('proverbs', 'Proverbs (Tsumo)', f'{len(BANK)} Shona proverbs from A to Z, free to read, with featured proverbs explained in English.', 'Available'),
                  ('stories', 'Stories (Ngano)', 'Folk tales, family histories and lessons told around the fire, written down so they are not lost.', 'Coming soon'),
                  ('echoes', 'Echoes', 'Voices of elders: recorded memories, songs of work and play, and the meanings behind them.', 'Coming soon'),
                  ('hidden-heritage-secrets', 'Hidden Heritage Secrets', 'Customs, crafts and everyday knowledge that are fading: how things were made, grown and celebrated.', 'Planned'),
                  ('third-kind', '3rd Kind Encounters', 'Mysteries, legends and unexplained stories from across Zimbabwe, told as they are told.', 'Planned'),
                  ('herbal', 'Traditional Plant Knowledge', 'How our grandparents used local plants, recorded as heritage, not medical advice. Always consult a qualified health worker.', 'Planned')],
                 '“Chakafukidza dzimba matenga.” The roof hides what is inside the house. Every family carries stories worth uncovering.',
                 'Nhaka: Zimbabwean heritage, Shona proverbs, folk tales, echoes of elders and hidden heritage secrets.', cta)


def contact():
    opts = [('Hire the studio', 'Websites, logos, photography or training: get a free quote.', 'services.html#quote', 'Get a quote'),
            ('Submit a proverb or story', 'Share a proverb, folk tale, song or tradition and its meaning.', wa(WA_MAIN, 'Hi EchoRoots, I want to share a proverb/story: '), 'Send it'),
            ('Join our educator network', 'Teachers and facilitators: help shape lesson kits and test them with learners.', wa(WA_MAIN, 'Hi EchoRoots, I want to join the educator network.'), 'Join'),
            ('Host a workshop', 'Bring a heritage or digital-skills session to your school, church or group.', wa(WA_MAIN, 'Hi EchoRoots, I would like to host a workshop.'), 'Request')]
    cards = ''.join(f'<article class="item"><h3>{a}</h3><p>{b}</p><a class="link" href="{c}">{d} →</a></article>' for a, b, c, d in opts)
    body = page_hero('Contact', 'Let’s talk.', 'The fastest way to reach us is WhatsApp. We usually reply the same day.') + f'''
<section class="sec"><div class="wrap">
  <div class="contact-cards">
    <a class="ccard" href="{wa(WA_MAIN, 'Hello EchoRoots, ')}">{icon('wa', 'ic big', True)}<h3>WhatsApp</h3><p>{WA_MAIN_SHOW}</p></a>
    <a class="ccard" href="mailto:{EMAIL}">{icon('globe', 'ic big')}<h3>Email</h3><p>{EMAIL}</p></a>
    <div class="ccard">{icon('shield', 'ic big')}<h3>Based in</h3><p>Kadoma, Zimbabwe · working worldwide</p></div>
  </div>
  <div class="items">{cards}</div>
  <div class="submit-box" id="partner"><h3>Partner with EchoRoots</h3><p>Schools, cultural organisations, businesses and funders: let’s build something lasting together. We credit partners on our site.</p><a class="btn" href="{wa(WA_MAIN, 'Hi EchoRoots, I would like to discuss a partnership.')}">Start a conversation</a></div>
  {note('“Kugara hunzwana.” Living together depends on understanding one another. Every conversation starts with hello.')}
</div></section>
'''
    write('contact.html', 'Contact EchoRoots — WhatsApp, Email & Partnerships', 'Contact EchoRoots on WhatsApp or email to hire the studio, submit a proverb, join the educator network or partner with us.', body)


def legal(page, title, intro, sections, closing):
    parts = []
    for h, items, n in sections:
        parts.append(f'<h2>{h}</h2><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul>' + (note(n) if n else ''))
    body = page_hero('Legal', title, intro) + f'''<section class="sec"><div class="wrap narrow legal">{''.join(parts)}
<h2>Heritage Note</h2><p>{closing}</p><p class="muted">Last updated: December {YEAR}.</p></div></section>'''
    write(page, f'{title} — EchoRoots', f'{title} for EchoRoots.org.', body)


def terms():
    legal('terms.html', 'Terms &amp; Conditions', 'Welcome to EchoRoots.org. By using our website or services, you agree to these terms.',
          [('1. Use of our platform', ['EchoRoots provides educational and cultural content, digital products and creative services. You agree not to misuse the platform or disrupt its operation.', 'Unauthorised reproduction, distribution or modification of our content is prohibited.'], '“The drum calls for harmony, not discord.”'),
           ('2. Digital products', ['Digital products (PDF guides and poster packs) are delivered by WhatsApp or email after payment is confirmed.', 'Products are licensed for personal, household, classroom and church use. They may not be resold, shared publicly or redistributed.', 'If a file does not open or arrives damaged, contact us and we will resend it.'], None),
           ('3. Services', ['Service prices on our site are starting prices. A written quote (by WhatsApp or email) confirms the final price, scope and delivery date before work begins.', 'Projects normally require a 50% deposit, with the balance due on delivery. Deposits cover work already started and are not refundable once work has begun.', 'Changes beyond the agreed scope may be quoted separately.'], None),
           ('4. Donations and refunds', ['Donations are voluntary gifts that support our heritage work.', 'Refund requests for products or services may be made within 14 days and are reviewed case by case.'], None),
           ('5. Intellectual property', ['All content, including text, images and storytelling tools, is the property of EchoRoots.org unless otherwise credited. Contributors keep credit for proverbs and stories they share.', 'Client work becomes the client’s property once paid in full. We may show it in our portfolio unless you ask us not to.'], '“The spear carries memory; it must not be broken.”'),
           ('6. Limitation of liability', ['Content is provided “as is” for educational purposes. Practical guides are general information; follow safety instructions and local regulations.', 'EchoRoots is not liable for damages arising from use of the site or its content.'], '“The river flows as it wills; we guide but do not control.”'),
           ('7. Changes and governing law', ['We may update these terms from time to time. Continued use of the site means you accept the updated terms.', 'These terms are governed by the laws of Zimbabwe.'], '“The sun rises for all, under one sky.”'),
           ('8. Contact', [f'Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a> or WhatsApp {WA_MAIN_SHOW}.'], None)],
          'EchoRoots.org is rooted in the belief that education carries the wisdom of heritage. Our storytelling, design and mission remain guided by the spirit of community, resilience and identity.')


def privacy():
    legal('privacy.html', 'Privacy Policy', 'EchoRoots.org values your privacy. This policy explains how we collect, use and protect your information.',
          [('1. Information we collect', ['We collect personal details (such as your name, phone number and email) only when you contact us, place an order, book a service, submit content or make a donation.', 'Orders and enquiries are handled on WhatsApp or by email, so those services also process your messages under their own privacy policies.', 'This website does not use advertising trackers or cookies of its own.'], '“The basket holds what is given, with care and respect.”'),
           ('2. How we use it', ['To reply to you, deliver products and services, confirm payments and improve our content.'], '“The storyteller shares wisdom, not secrets.”'),
           ('3. Sharing', ['We do not sell your information.', 'We share data only as needed with trusted providers (such as payment and messaging services) that help us operate.'], '“The village shares the burden, but never betrays trust.”'),
           ('4. Your rights', ['You may ask to see, correct or delete your data, and opt out of messages at any time.', f'Email <a href="mailto:{EMAIL}">{EMAIL}</a> to make a request.'], '“The path is open to all who walk with dignity.”'),
           ('5. Security and changes', ['We protect your information through secure systems and trusted partners; no system is completely free from risk.', 'We may update this policy from time to time.'], '“The seasons change, yet the roots remain.”')],
          'EchoRoots.org believes privacy is a matter of dignity and trust. Protecting your information is part of honouring the relationships that sustain our work.')


def notfound():
    body = page_hero('404', 'This path has no roots yet.', 'The page you are looking for does not exist or has moved.', '<div class="actions"><a class="btn" href="index.html">Back to home</a></div>')
    write('404.html', 'Page not found — EchoRoots', 'Page not found.', body)


def redirects():
    for old, new in (('enterprise.html', 'services.html'), ('get-involved.html', 'contact.html')):
        open(os.path.join(OUT, old), 'w').write(f'<!DOCTYPE html><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{BASE}{new}"><meta http-equiv="refresh" content="0; url={new}"><a href="{new}">This page has moved.</a>')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for fn in (home, services, shop, club, skills_pages, support, about, proverbs, learn, heritage, contact, terms, privacy, notfound, redirects):
        fn()
    json.dump(PROVERBS, open(os.path.join(OUT, 'proverbs.json'), 'w'), ensure_ascii=False)
    open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    pages = ['index.html', 'services.html', 'shop.html', 'club.html', 'skills.html'] + [f"skill-{a['slug']}.html" for a in SKILLS] + ['proverbs.html', 'learn.html', 'heritage.html', 'about.html', 'support.html', 'contact.html', 'terms.html', 'privacy.html']
    with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for p in pages:
            f.write(f'  <url><loc>{BASE}{"" if p == "index.html" else p}</loc><lastmod>{YEAR}-12-02</lastmod></url>\n')
        f.write('</urlset>\n')
    print('built', len(os.listdir(OUT)), 'items')
