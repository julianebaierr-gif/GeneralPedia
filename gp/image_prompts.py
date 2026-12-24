"""AI image prompts for GeneralPedia (generated in Google Flow, 16:9).

Each article has three images: cover, a, b. The alt text is what the image shows.
Images are saved to gp/photos/<slug>-<slot>.webp; build.py uses them when present.
Rules: no real people's likeness, no text or logos in the image, nothing graphic.
"""

STYLE = ("Photorealistic editorial photograph, natural light, shallow depth of field, 16:9 landscape, "
         "no text, no lettering, no logos, no watermark.")

P = {
    "12mm-to-inches-meaning-background-practical-facts": [
        ("A steel ruler and a digital caliper measuring a small metal bolt on a wooden workbench, millimeter and inch markings visible as plain ticks", "Caliper and ruler measuring a small bolt on a workbench"),
        ("Close-up of a socket set laid out in a row in an open toolbox, metric sockets of different sizes, garage setting", "Metric socket set in an open toolbox"),
        ("Hands measuring the thickness of a plywood sheet with a tape measure in a home workshop", "Measuring the thickness of a plywood sheet"),
    ],
    "2025-toyota-camry-features-fuel-economy-trim": [
        ("A modern silver mid-size sedan driving on a coastal highway at golden hour, generic design, no badges", "A mid-size hybrid sedan on a highway at sunset"),
        ("Interior of a modern mid-size sedan dashboard with a large central touchscreen and digital gauges, daylight, no readable text", "Modern sedan dashboard with a large touchscreen"),
        ("A driver's hand on a fuel pump nozzle at a clean gas station, sedan in the background, morning light", "Refueling a sedan at a gas station"),
    ],
    "2026-winter-olympics-location-schedule-sports-updates": [
        ("Snow-covered Dolomite mountain peaks above an Alpine town in Italy at sunrise, ski slopes visible", "Snowy Dolomite peaks above an Alpine town in northern Italy"),
        ("An alpine skier racing down a steep groomed slope through gates, snow spray, crowd blurred in the background", "Alpine skier racing through gates on a steep slope"),
        ("Ice hockey players in action on an indoor rink, motion blur, arena lights, no team logos", "Ice hockey game in an indoor arena"),
    ],
    "222-angel-number-meaning": [
        ("A digital bedside clock glowing in a dark calm bedroom, soft warm lamp light, minimal and peaceful", "Bedside clock glowing in a calm, dark bedroom"),
        ("A person writing in a journal at a wooden table with a cup of tea, morning light through a window, peaceful mood", "Writing in a journal with a cup of tea in morning light"),
        ("Two smooth balanced stones stacked on a beach at calm sunrise, symbol of balance", "Two balanced stones on a calm beach at sunrise"),
    ],
    "323-area-code-location-cities-served-lookup": [
        ("The Los Angeles skyline seen from the hills at dusk, city lights beginning to glow, palm trees in the foreground", "Los Angeles skyline at dusk seen from the hills"),
        ("A smartphone on a cafe table showing an incoming call screen with a blurred unknown number, coffee cup nearby", "Smartphone showing an incoming call on a cafe table"),
        ("A residential street in central Los Angeles with palm trees, small houses and parked cars, sunny afternoon", "Palm-lined residential street in central Los Angeles"),
    ],
    "air-conditioning-installation-what-means-key-facts": [
        ("An HVAC technician installing an outdoor air conditioning condenser unit beside a suburban house, sunny day", "Technician installing an outdoor AC condenser"),
        ("A modern white thermostat on a living room wall, cool comfortable room in the background, soft light", "Wall thermostat in a cool living room"),
        ("A ductless mini-split air conditioner mounted high on a bright bedroom wall", "Ductless mini-split unit on a bedroom wall"),
    ],
    "aspire-credit-card": [
        ("A plain unbranded credit card on a desk next to a laptop, a calculator and a notebook, home office, daylight", "Credit card, laptop and calculator on a desk"),
        ("A person reviewing a printed credit card statement with a pen at a kitchen table", "Reviewing a credit card statement at a kitchen table"),
        ("An opened envelope with a mailed credit card offer letter on a doormat, blank paper, no readable text", "A mailed credit card offer envelope"),
    ],
    "ast-blood-test-main-causes-diagnosis-recovery": [
        ("Several blood sample tubes in a rack in a clean medical laboratory, gloved hand, soft blue light", "Blood sample tubes in a laboratory rack"),
        ("A doctor discussing blood test results on a tablet with an adult patient in a bright clinic office", "Doctor explaining blood test results to a patient"),
        ("A healthy breakfast of oatmeal, berries and coffee on a table next to running shoes, morning light", "Healthy breakfast and running shoes"),
    ],
    "atlanta-hawks-vs-knicks-match-player-stats": [
        ("A professional basketball arena during a game seen from the upper seats, bright court lights, crowd, no logos", "Basketball arena during a professional game"),
        ("A basketball going through the hoop net, close-up, arena lights behind", "Basketball dropping through the net"),
        ("A fan checking game stats on a smartphone while sitting in arena seats, court blurred behind, no readable text", "Fan checking game stats on a phone in the arena"),
    ],
    "best-running-shoes-2025-printable-dates-holidays": [
        ("A pair of modern unbranded running shoes on a wet asphalt road at sunrise, close-up", "Running shoes on an asphalt road at sunrise"),
        ("A runner tying shoelaces on a park bench before a morning run", "Runner tying shoelaces before a run"),
        ("Several pairs of running shoes on display shelves in a sports store, no brand logos", "Running shoes on store shelves"),
    ],
    "best-ukulele-for-beginners": [
        ("A wooden soprano ukulele resting on a sofa with a chord book and a tuner, warm living room light", "Soprano ukulele with a chord book on a sofa"),
        ("Close-up of hands strumming a ukulele, fingers on the fretboard, soft background", "Hands strumming a ukulele"),
        ("Four ukuleles of different sizes lined up against a white wall, from small soprano to large baritone", "Ukuleles of four different sizes side by side"),
    ],
    "can-dogs-eat-bananas-safety-benefits-serving": [
        ("A happy golden retriever looking at a sliced banana on a plate in a bright kitchen", "Golden retriever looking at sliced banana in a kitchen"),
        ("A hand offering a small banana slice to a small terrier dog, close-up", "Offering a banana slice to a small dog"),
        ("Frozen banana and yogurt dog treats on a parchment-lined tray, kitchen counter", "Frozen banana and yogurt dog treats"),
    ],
    "chevy-equinox-ev-what-means-key-facts": [
        ("A modern compact electric SUV charging at a public fast charger in a parking lot, generic design, no badges", "Compact electric SUV at a public fast charger"),
        ("A Level 2 home EV charger mounted in a tidy garage with a charging cable plugged into an SUV", "Home EV charger plugged into an SUV in a garage"),
        ("A compact electric SUV driving on a mountain road through autumn trees", "Electric SUV driving on a mountain road"),
    ],
    "dog-years-to-human-essential-advice-methods": [
        ("A puppy and an older gray-muzzled dog of the same breed lying together on a rug", "A puppy beside an older gray-muzzled dog"),
        ("A veterinarian examining an older dog's teeth in a bright clinic", "Vet examining an older dog's teeth"),
        ("A senior labrador walking slowly on a forest path with its owner, autumn light", "Senior labrador on a gentle walk"),
    ],
    "dryer-vent-cleaning-what-know-tips-easy": [
        ("Hands pulling a lint screen full of gray lint out of a clothes dryer in a laundry room", "Removing a full lint screen from a dryer"),
        ("A homeowner using a long flexible brush to clean a dryer vent duct behind a dryer", "Cleaning a dryer vent duct with a brush"),
        ("An exterior dryer vent hood with a flap on the siding of a house, close-up", "Exterior dryer vent hood on a house wall"),
    ],
    "english-to-german-translation-what-means-key": [
        ("A laptop and an open English-German dictionary on a desk with notes, coffee cup, study setting, no readable text", "Laptop and dictionary for translation work"),
        ("A street in a German old town with half-timbered houses and a cafe, daytime", "Half-timbered street in a German old town"),
        ("Two colleagues discussing documents in a modern office meeting room", "Colleagues reviewing documents in a meeting"),
    ],
    "fatty-liver-disease-common-causes-home-remedies": [
        ("A colorful Mediterranean-style healthy meal with vegetables, fish, olive oil and whole grains on a table", "Mediterranean-style healthy meal"),
        ("A doctor performing an abdominal ultrasound on an adult patient in a clinic, tasteful, no exposed body detail", "Doctor doing an abdominal ultrasound"),
        ("A middle-aged couple walking briskly in a park in the morning, exercise clothes", "Couple walking briskly in a park"),
    ],
    "ford-explorer-st": [
        ("A dark blue three-row performance SUV driving on a winding mountain road, generic design, no badges", "Three-row performance SUV on a mountain road"),
        ("An SUV towing a small boat trailer on a lakeside road, summer", "SUV towing a boat trailer"),
        ("Interior of a three-row SUV with the rear seats folded and luggage in the cargo area", "SUV cargo area with seats folded"),
    ],
    "get-insurance-quotes-rates-financial-rules-key": [
        ("A person comparing insurance quotes on a laptop at home with papers and a coffee mug, no readable text", "Comparing insurance quotes on a laptop"),
        ("A family car parked in the driveway of a suburban house", "Family car in a suburban driveway"),
        ("An insurance agent talking with a couple across a desk in a small office", "Couple meeting an insurance agent"),
    ],
    "giardia-in-dogs-practical-tips-guide-solutions": [
        ("A veterinarian examining a young puppy on a clinic table", "Vet examining a puppy"),
        ("A dog drinking from a muddy puddle on a woodland trail", "Dog drinking from a puddle on a trail"),
        ("A person washing a dog bowl in a kitchen sink with soapy water", "Washing a dog bowl in hot soapy water"),
    ],
    "headache-in-back-of-head": [
        ("A person at a desk rubbing the back of their neck with a laptop in front, office, tired posture", "Person rubbing the back of the neck at a desk"),
        ("A person doing a gentle neck stretch in a bright living room", "Gentle neck stretch at home"),
        ("An ergonomic home office desk setup with a raised monitor and supportive chair", "Ergonomic desk with a raised monitor"),
    ],
    "high-school-musical-cast": [
        ("An empty high school stage with red curtains and spotlights, theater seats in the foreground", "School theater stage with red curtains"),
        ("A high school gym with a basketball court and bleachers, warm light", "High school gym and basketball court"),
        ("Teenagers rehearsing a dance number on a school stage, motion, seen from behind, faces not visible", "Students rehearsing a dance on stage"),
    ],
    "honda-civic-sport": [
        ("A sporty compact sedan parked on a city street at dusk, generic design, no badges", "Compact sport sedan on a city street at dusk"),
        ("A compact hatchback with its rear hatch open showing cargo space, urban parking spot", "Compact hatchback with the hatch open"),
        ("The steering wheel and paddle shifters of a compact car interior, close-up", "Compact car steering wheel and controls"),
    ],
    "honda-crv-2026-price-specs-features-trim": [
        ("A compact SUV driving on a suburban road with green trees, generic design, no badges", "Compact SUV on a suburban road"),
        ("A family loading groceries into the rear cargo area of a compact SUV in a parking lot", "Loading groceries into a compact SUV"),
        ("A compact SUV driving on a snowy road in winter", "Compact SUV driving on a snowy road"),
    ],
    "how-cook-bacon-oven": [
        ("Crispy bacon strips on a parchment-lined baking sheet fresh from the oven, kitchen counter", "Crispy oven-baked bacon on a baking sheet"),
        ("Raw bacon strips laid in a single layer on a wire rack over a baking sheet", "Bacon on a wire rack before baking"),
        ("A breakfast plate with bacon, eggs and toast on a sunny kitchen table", "Breakfast plate with bacon and eggs"),
    ],
    "how-old-is-elon-musk-explanations-practical": [
        ("A rocket lifting off from a launch pad at dawn with a bright exhaust plume, distant view", "A rocket launching at dawn"),
        ("A modern electric car charging at a charging station at night, generic design, no badges", "Electric car charging at night"),
        ("A birthday cake with candles on a table, warm light, celebration mood", "Birthday cake with candles"),
    ],
    "how-to-bake-sourdough-bread-practical-tips": [
        ("A freshly baked rustic sourdough loaf with a crisp scored crust on a wooden board", "Freshly baked sourdough loaf"),
        ("A jar of bubbly active sourdough starter on a kitchen counter", "Bubbly sourdough starter in a jar"),
        ("Hands stretching and folding sourdough dough in a glass bowl", "Stretching and folding sourdough dough"),
    ],
    "how-to-change-a-tire-meaning-background": [
        ("A person changing a flat tire on the side of a quiet rural road with a jack and lug wrench, hazard lights on", "Changing a flat tire on a quiet roadside"),
        ("Close-up of a lug wrench loosening lug nuts on a car wheel", "Loosening lug nuts with a wrench"),
        ("A compact spare tire and jack in the trunk of a car", "Spare tire and jack in a car trunk"),
    ],
    "how-to-clean-a-dishwasher": [
        ("An open dishwasher in a clean modern kitchen with the bottom rack pulled out", "Open dishwasher in a clean kitchen"),
        ("Hands rinsing a dishwasher filter under a running kitchen faucet", "Rinsing a dishwasher filter"),
        ("A cup of white vinegar standing upright on the top rack of an empty dishwasher", "Cup of vinegar on the top rack of a dishwasher"),
    ],
    "how-to-stop-snoring-what-do-common": [
        ("A person sleeping peacefully on their side in a calm bedroom at night, soft light", "Person sleeping on their side"),
        ("A partner awake in bed covering ears while the other person sleeps, gentle humorous mood, dim light", "Partner kept awake by snoring"),
        ("A bedside table with a glass of water, a nasal strip pack and a sleep mask, no readable text", "Bedside table with sleep aids"),
    ],
    "is-weed-legal-in-florida": [
        ("A sunny Florida beach boardwalk with palm trees, travelers walking", "Florida beach boardwalk with palm trees"),
        ("A pharmacist-style counter in a clean licensed medical dispensary, products in plain containers, no readable labels", "Counter of a licensed medical dispensary"),
        ("A judge's gavel on a wooden desk with law books", "Judge's gavel and law books"),
    ],
    "january-2026-calendar-dates-meaning-history-traditions": [
        ("A paper wall calendar and a planner on a desk with a pen and coffee, winter light, no readable text", "Planner and calendar on a desk in winter"),
        ("A snowy winter landscape with a full moon rising over pine trees at dusk", "Full moon rising over a snowy forest"),
        ("New Year's fireworks over a city skyline at night", "New Year's fireworks over a city"),
    ],
    "memorial-day-2026-dates-meaning-history-traditions": [
        ("Rows of white headstones with small American flags at a national cemetery, soft morning light", "Flags on headstones at a national cemetery"),
        ("A red poppy flower close-up in a field", "A red remembrance poppy"),
        ("An American flag at half-staff against a clear blue sky", "American flag at half-staff"),
    ],
    "oliver-platt-movies-tv-shows": [
        ("A busy restaurant kitchen with chefs working at the line, steam and warm light, faces not visible", "Busy restaurant kitchen"),
        ("An old movie theater interior with red seats and a glowing screen", "Classic movie theater interior"),
        ("A television on a living room wall showing a blurred drama scene, cozy evening", "Watching a TV drama at home"),
    ],
    "oz-to-gallon-explanations-practical-facts-overview": [
        ("A one-gallon plastic jug of water next to measuring cups and a quart jar on a kitchen counter", "Gallon jug and measuring cups"),
        ("Several reusable water bottles lined up on a kitchen counter, morning light", "Water bottles lined up on a counter"),
        ("Pouring milk from a jug into a measuring cup, close-up", "Pouring milk into a measuring cup"),
    ],
    "professional-liability-insurance-contribution-limits-rules-deadlines": [
        ("A freelance consultant working at a laptop in a bright home office with documents", "Consultant working in a home office"),
        ("A professional handshake across a desk in a modern office", "Business handshake in an office"),
        ("A signed contract and a pen on a desk, close-up, no readable text", "Signing a contract"),
    ],
    "queen-of-wands-card-meaning-symbolism-overview": [
        ("A tarot reading table with face-down cards, candles and a sunflower, warm mystical light, no readable text", "Tarot cards, candles and a sunflower"),
        ("A sunflower and a black cat sitting on a sunny windowsill", "Sunflower and black cat on a windowsill"),
        ("Hands shuffling a deck of tarot cards with ornate backs, close-up", "Hands shuffling tarot cards"),
    ],
    "right-triangle-calculator": [
        ("A wooden ladder leaning against a brick wall, forming a clear right triangle with the ground", "Ladder leaning against a wall"),
        ("A carpenter measuring a corner with a tape measure and a framing square on a building site", "Measuring a square corner on a building site"),
        ("A student's desk with a ruler, protractor, pencil and graph paper with a drawn triangle", "Geometry tools and a drawn triangle"),
    ],
    "rogue-credit-union-rules-limits-tax-rates": [
        ("A small-town bank branch interior with a friendly teller counter, generic, no logos", "Friendly branch counter at a local financial institution"),
        ("The Rogue River flowing through green hills in southern Oregon", "The Rogue River in southern Oregon"),
        ("A couple opening a savings account with a staff member at a desk", "Couple opening an account at a desk"),
    ],
    "roth-ira-calculator-how-works-formula-quick": [
        ("A retired couple walking on a beach at sunset, relaxed", "Retired couple on a beach at sunset"),
        ("A jar of coins with a small plant growing out of it on a table, symbol of growing savings", "Coin jar with a growing plant"),
        ("A person planning retirement savings at a laptop with a notebook, home office", "Planning retirement savings on a laptop"),
    ],
    "sell-my-car": [
        ("A clean used car with a for sale sign in the window parked on a residential street, sign blank", "Used car with a sale sign on a street"),
        ("A person photographing their car in a driveway with a smartphone", "Photographing a car to sell it"),
        ("Two people shaking hands next to a car, handing over keys", "Handing over car keys after a sale"),
    ],
    "sinus-infection-symptoms-main-causes-diagnosis-recovery": [
        ("A person resting on a sofa with a blanket and tissues, holding a warm mug, at home", "Resting at home with a blocked nose"),
        ("A saline nasal rinse bottle and a glass of water on a bathroom counter", "Saline nasal rinse bottle"),
        ("A doctor examining a patient's nose and sinuses with a small light in a clinic", "Doctor examining a patient's sinuses"),
    ],
    "skin-cancer-on-face-common-causes-home": [
        ("A dermatologist examining a patient's face with a magnifying lamp in a bright clinic", "Dermatologist examining a patient's skin"),
        ("A woman applying sunscreen to her face outdoors in sunlight", "Applying sunscreen to the face"),
        ("A wide-brimmed sun hat and sunglasses on a beach towel", "Sun hat and sunglasses for sun protection"),
    ],
    "tax-brackets-2025-key-dates-holidays-full": [
        ("Tax forms, a calculator and a pen on a desk, close-up, no readable text", "Tax forms and a calculator"),
        ("A couple doing their taxes together at a kitchen table with a laptop", "Couple preparing their taxes"),
        ("A piggy bank and stacks of coins on a desk", "Piggy bank and coins"),
    ],
    "tax-refund-status-rules-limits-rates-strategy": [
        ("A person checking a refund status on a smartphone at a kitchen table, papers nearby, no readable text", "Checking tax refund status on a phone"),
        ("A mailbox with an envelope sticking out, suburban street", "Mailbox with an envelope"),
        ("A laptop showing a blurred bank deposit screen next to a coffee cup", "Checking a bank deposit on a laptop"),
    ],
    "the-wizard-of-oz-classic-movie-facts": [
        ("A sparkling pair of red sequined shoes on a yellow brick path, magical light", "Red sequined shoes on a yellow brick path"),
        ("A Kansas farm with a wooden farmhouse under a dramatic stormy sky with a distant tornado", "Kansas farm under a stormy sky"),
        ("A vintage film projector beaming light in a dark room", "Vintage film projector"),
    ],
    "things-to-do-in-los-angeles": [
        ("An observatory building on a hill above Los Angeles at sunset with the city below", "Observatory above Los Angeles at sunset"),
        ("A pier with a Ferris wheel over the beach in Santa Monica at golden hour", "Santa Monica pier and Ferris wheel"),
        ("A busy indoor food market with food stalls and diners in downtown Los Angeles", "Food market in downtown Los Angeles"),
    ],
    "thrush-in-mouth-common-causes-home-remedies": [
        ("A dentist checking a patient's mouth with a small mirror in a bright dental clinic", "Dentist checking a patient's mouth"),
        ("A toothbrush, toothpaste and a glass of water on a bathroom shelf", "Toothbrush and glass of water"),
        ("A bowl of plain yogurt with a spoon on a kitchen table", "Bowl of plain yogurt"),
    ],
    "truck-accident-attorney": [
        ("A large semi-truck driving on an interstate highway at dusk, generic, no logos", "Semi-truck on an interstate highway"),
        ("A lawyer reviewing case files with a client in an office", "Lawyer reviewing documents with a client"),
        ("Police cones and flashing lights on a highway shoulder at night, no visible injuries", "Highway shoulder with cones and emergency lights"),
    ],
    "twilight-movies-in-order": [
        ("A misty evergreen forest in the Pacific Northwest with moss-covered trees, moody light", "Misty evergreen forest"),
        ("A rainy small town main street in the Pacific Northwest at dusk", "Rainy small-town street at dusk"),
        ("A cozy movie night setup with popcorn and a blanket in front of a TV, warm light", "Movie night with popcorn"),
    ],
    "used-cars-for-sale-real-specs-performance": [
        ("Rows of used cars on a dealer lot on a sunny day, no logos", "Used cars on a dealer lot"),
        ("A mechanic inspecting the underside of a car on a lift in a garage", "Mechanic inspecting a car on a lift"),
        ("A buyer checking the tire tread of a used car with a coin", "Checking tire tread on a used car"),
    ],
    "what-does-pmo-mean-in-text": [
        ("A teenager's hands typing a message on a smartphone, colorful chat bubbles blurred, no readable text", "Typing a text message on a phone"),
        ("Friends laughing together while looking at a phone on a sofa", "Friends laughing at a phone"),
        ("A smartphone screen with emoji reactions blurred, close-up, no readable text", "Phone with emoji reactions"),
    ],
    "what-is-doxycycline-used-for": [
        ("A pharmacist handing a prescription bag to a customer at a pharmacy counter, no readable labels", "Pharmacist handing over a prescription"),
        ("A tablet and a full glass of water on a table, close-up", "Tablet with a glass of water"),
        ("A person applying sunscreen on their arm outdoors on a sunny day", "Applying sunscreen in the sun"),
    ],
    "what-is-my-rising-sign": [
        ("A starry night sky over a desert horizon with the Milky Way rising", "Milky Way rising over the horizon"),
        ("An antique astrology chart wheel on a table with a candle and brass astrolabe, no readable text", "Astrology chart and astrolabe"),
        ("A person lying on grass stargazing at night", "Person stargazing at night"),
    ],
    "when-does-lent-start-what-means-key": [
        ("A quiet church interior with wooden pews and soft light through stained glass windows", "Church interior with stained glass"),
        ("A small bowl of ashes and a candle on a wooden altar table", "Bowl of ashes for Ash Wednesday"),
        ("A stack of pancakes with lemon and sugar on a table, Shrove Tuesday", "Pancakes for Shrove Tuesday"),
    ],
    "where-is-cape-verde-geography-country-map": [
        ("A turquoise ocean bay with a sandy beach and colorful fishing boats on a dry volcanic island in the Atlantic", "Beach and fishing boats on a Cape Verde island"),
        ("A dramatic volcanic cone with lava fields under a blue sky on an Atlantic island", "Volcano on Fogo island"),
        ("Green mountain valleys with terraced fields and a hiking trail on an Atlantic island", "Green mountains of Santo Antao"),
    ],
    "where-watch-summer-i-turned": [
        ("A beach house with a wooden deck overlooking the ocean at sunset, summer", "Beach house at sunset"),
        ("Friends' bicycles leaning against a fence by sand dunes on a summer evening", "Bicycles by the dunes in summer"),
        ("A person watching a show on a laptop on a porch swing in summer", "Watching a show on a laptop in summer"),
    ],
    "whole-life-insurance-contribution-limits-rules-deadlines": [
        ("A multigenerational family having a picnic in a park on a sunny day", "Family picnic in the park"),
        ("A couple reviewing a life insurance policy document with a financial advisor, no readable text", "Couple reviewing a policy with an advisor"),
        ("An hourglass beside a small house model and coins on a desk, symbol of long-term planning", "Hourglass, house model and coins"),
    ],
    "wisdom-teeth-removal": [
        ("A dentist showing a dental X-ray on a screen to a young adult patient in a modern clinic, blurred X-ray", "Dentist showing an X-ray to a patient"),
        ("A bowl of soup, yogurt and a smoothie on a table, soft foods", "Soft foods after dental surgery"),
        ("A young adult resting on a sofa holding a cold pack to the cheek", "Resting with a cold pack after surgery"),
    ],
    "yellowjackets-season-4": [
        ("A dense snowy wilderness forest at dusk with a small cabin in the distance, eerie mood", "Snowy wilderness forest with a distant cabin"),
        ("A worn soccer ball lying in snow among pine trees", "Soccer ball in the snow in a forest"),
        ("A cozy living room at night with a TV glowing, dramatic show playing, blurred screen", "Watching a drama series at night"),
    ],
}
