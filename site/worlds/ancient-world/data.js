// The Crossroads: stop content and the small models behind each control. Pure data and functions (no rendering).
// Every fact here comes from the matching Grade 5 lesson page. The place itself is an illustrated composite.
// On the site the lessons sit beside this page. Anywhere else (a shared preview), point at the live site.
const onSite = typeof location === 'undefined' || /(^|\.)mrpolsky\.com$|\.github\.io$|^localhost$|^127\./.test(location.hostname);
export const LESSON_BASE = onSite ? '../../social/ancient-civilizations/' : 'https://gradefive.mrpolsky.com/social/ancient-civilizations/';

export const CLUES = [
  ['cities', 'Cities', 'Many people living close together'],
  ['food', 'Extra food', 'Farms that grow a surplus'],
  ['laws', 'Government and laws', 'Leaders and rules for everyone'],
  ['jobs', 'Special jobs', 'Potters, scribes, priests, builders'],
  ['writing', 'Writing or records', 'A way to remember and keep track'],
  ['beliefs', 'Shared beliefs', 'Gods, stories and festivals'],
  ['buildings', 'Big buildings', 'Temples, palaces and pyramids']
];
export const FINDS = [
  { id: 'coin', at: 12, label: 'Coin', note: 'A coin. People used it at the time, so it is a primary source.' },
  { id: 'pot', at: 45, label: 'Clay pot', note: 'A clay pot. It was made and used by people who lived then: a primary source.' },
  { id: 'tablet', at: 80, label: 'Clay tablet', note: 'A clay tablet with writing. It is a primary source, like an eyewitness, but it shows only one point of view.' }
];
export const JOBS = ['potters', 'weavers', 'builders', 'priests', 'scribes', 'soldiers', 'traders'];
export const CLASSES = [
  ['Pharaoh', 'One ruler at the very top. The most power.'],
  ['Officials, nobles and priests', 'They helped the pharaoh run the country and the temples.'],
  ['Scribes', 'They could read and write, so they kept the records.'],
  ['Soldiers', 'They guarded the country and fought its wars.'],
  ['Craftspeople and merchants', 'They made things and traded them.'],
  ['Farmers', 'They grew the food. There were many, many farmers.'],
  ['Enslaved people and servants', 'They were at the bottom. The most people, the least power.']
];
export const RISE = ['strong government', 'strong leaders', 'a strong army', 'new inventions', 'wealth'];
export const FALL = ['drought', 'rebellion', 'huge costs', 'power struggles', 'changing beliefs', 'invasion'];

export function seasonOf(v) {
  if (v < 22) return { key: 'dry', name: 'Low water', level: 0.12, note: 'The river is low. The fields are dry and pale. Farmers wait for the flood.' };
  if (v < 48) return { key: 'flood', name: 'The flood', level: 0.12 + 0.88 * Math.min(1, (v - 22) / 14), note: 'The river floods over its banks and covers the fields with muddy water.' };
  if (v < 72) return { key: 'silt', name: 'Silt left behind', level: 1 - 0.88 * Math.min(1, (v - 48) / 16), note: 'The water goes down. It leaves rich, dark soil called silt on the fields.' };
  return { key: 'grow', name: 'Growing season', level: 0.12, grow: (v - 72) / 28, note: 'Crops grow fast in the silt. Lots of food means people can stay and build cities.' };
}
export function jobsFor(v) {
  const people = 24, others = Math.round(v / 100 * 14), unlocked = Math.min(JOBS.length, Math.ceil(others / 2));
  return { people, farmers: people - others, others, unlocked, jobs: JOBS.slice(0, unlocked), houses: 6 + Math.round(v / 100 * 20), temple: Math.floor(v / 100 * 4.001) };
}
export function empireAt(v) {
  const rise = Math.min(RISE.length, Math.floor(v / 45 * 5.001)), fall = v <= 55 ? 0 : Math.min(FALL.length, Math.floor((v - 55) / 45 * 6.001));
  const strength = v <= 45 ? 0.35 + 0.65 * v / 45 : v <= 55 ? 1 : 1 - 0.85 * (v - 55) / 45;
  const phase = v < 45 ? 'Rising' : v <= 55 ? 'At its peak' : v < 100 ? 'In decline' : 'Fallen';
  return { rise, fall, strength, phase, rises: RISE.slice(0, rise), falls: FALL.slice(0, fall) };
}
const list = a => a.length < 2 ? a.join('') : a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1];

export const STOPS = [
  {
    id: 'gate', slug: 'what-is-a-civilization', lesson: 'What Makes a Civilization?', title: 'The Seven Stones', place: 'Hilltop gate',
    text: 'A civilization is a big group of people living together in an organized way. Seven stones stand here. Each one names a clue to look for.',
    think: 'Look down the valley. Which clues can you already see from here?',
    anchor: [0, 17], focus: [0, 4, 5],
    controls: [{ id: 'clues', type: 'toggles', label: 'Tap each stone to wake it', options: CLUES.map(c => ({ id: c[0], label: c[1], note: c[2] })) }],
    read: v => { const n = v.clues.length; return n === 7 ? 'All 7 clues are glowing. A place with these clues is a civilization. Now walk down and find them for real.' : n ? `${n} of 7 clues found. ${CLUES.find(c => c[0] === v.clues[n - 1])[1]}: ${CLUES.find(c => c[0] === v.clues[n - 1])[2].toLowerCase()}.` : 'No stones are glowing yet. Tap a stone, or use the buttons.'; }
  },
  {
    id: 'dig', slug: 'history-detectives', lesson: 'History Detectives: How Do We Know?', title: 'The Dig', place: 'Dig site on the hill',
    text: 'Archaeologists dig slowly and record everything. Things made by people who lived then are primary sources. Dig down and see what is hiding.',
    think: 'A textbook about this dig would be a secondary source. Why might it change after the scanner finds something new?',
    anchor: [-34, -18.0], focus: [-34, -26.5, 0.4],
    controls: [
      { id: 'depth', type: 'slider', label: 'Dig deeper', min: 0, max: 100, value: 0, unit: '%' },
      { id: 'tool', type: 'choice', label: 'Look with', options: [{ id: 'trowel', label: 'Trowel' }, { id: 'scanner', label: 'Scanner' }], value: 'trowel' }
    ],
    read: v => {
      const found = FINDS.filter(f => v.depth >= f.at);
      const s = found.length ? `${found[found.length - 1].note}` : 'Only soil so far. Keep digging.';
      return v.tool === 'scanner' ? s + ' The scanner shows a buried wall nobody had seen. New tools like LiDAR keep changing the story.' : s;
    }
  },
  {
    id: 'river', slug: 'rivers-and-coasts', lesson: 'Why Rivers? Where Civilizations Began', title: 'The River', place: 'River bank',
    text: 'Early civilizations grew in river valleys. Rivers gave drinking water and watered crops, and boats made them roads. Move the year along and watch the flood.',
    think: 'What three gifts did the river give? (Hint: water, soil, and a way to travel.)',
    anchor: [3, -46], focus: [14, -62, 3],
    controls: [{ id: 'season', type: 'slider', label: 'Move through the year', min: 0, max: 100, value: 8, unit: '' }],
    read: v => { const s = seasonOf(v.season); return `${s.name}. ${s.note}`; }
  },
  {
    id: 'survey', slug: 'latitude-and-longitude', lesson: 'Find It on the Map: Latitude, Longitude and Elevation', title: 'The Map Stone', place: "Surveyor's pillar",
    text: 'Imagine this pillar stands at 30°N, 31°E, about where the Giza pyramids are. Switch on the lines, then walk and watch your numbers change.',
    think: 'Walk toward the city. Does your latitude go up or down? Which way is north?',
    anchor: [30, -29], focus: [30, -38, 4],
    controls: [{ id: 'lines', type: 'choice', label: 'Draw on the land', options: [{ id: 'lat', label: 'Latitude' }, { id: 'lon', label: 'Longitude' }, { id: 'elev', label: 'Elevation' }, { id: 'none', label: 'Off' }], value: 'none', onOpen: 'lat' }],
    read: v => ({
      lat: 'Latitude lines run east to west like ladder rungs. They tell how far north or south of the equator you are.',
      lon: 'Longitude lines run from pole to pole. They tell how far east or west of the prime meridian you are.',
      elev: 'Elevation is how high a place is above sea level (0 m). Each line is 2 m higher. River cities were low and flat.',
      none: 'Lines off. Latitude first, then longitude: 30°N, 31°E.'
    })[v.lines]
  },
  {
    id: 'nature', slug: 'environment-and-change', lesson: 'When Nature Changes Everything', title: 'The Village and the Volcano', place: 'Village under the mountain',
    text: 'When the environment changes, people can adapt or move. Change the weather, or wake the volcano, then choose what the village does.',
    think: 'In 79 CE Vesuvius buried Pompeii in ash. Would you adapt or move? Why?',
    anchor: [-15, -77], focus: [-34, -90, 5],
    controls: [
      { id: 'env', type: 'choice', label: 'Nature', options: [{ id: 'normal', label: 'Good years' }, { id: 'drought', label: 'Drought' }, { id: 'eruption', label: 'Eruption' }], value: 'normal' },
      { id: 'response', type: 'choice', label: 'The village decides to', options: [{ id: 'adapt', label: 'Adapt' }, { id: 'move', label: 'Move' }], value: 'adapt' }
    ],
    read: v => {
      const a = { normal: 'Good years. Rain falls, the river is full, and the village grows.', drought: 'Drought. The land turns dry and the river runs low. A low flood meant hunger.', eruption: 'Eruption. Ash pours from the volcano. In 79 CE Vesuvius buried Pompeii in ash, and many fled.' }[v.env];
      const b = v.env === 'normal' ? '' : v.response === 'adapt' ? ' The village adapts: people build a stone aqueduct and a well to bring water in.' : ' The village moves: families pack up and walk to a safer place.';
      return a + b;
    }
  },
  {
    id: 'farms', slug: 'farms-to-cities', lesson: 'From Farms to Cities', title: 'Farms to City', place: 'Fields and the growing town',
    text: 'Better farming grows extra food. Extra food is a surplus. With a surplus, fewer people need to farm, so others can do special jobs.',
    think: 'Why does a city need farmers, even though most city people are not farmers?',
    anchor: [22, -82.5], focus: [22, -101, 5],
    controls: [{ id: 'surplus', type: 'slider', label: 'Grow a bigger surplus', min: 0, max: 100, value: 0, unit: '%' }],
    read: v => {
      const j = jobsFor(v.surplus);
      return j.others === 0 ? `A small village. All ${j.people} people farm. There is no extra food yet.` : `${j.farmers} of ${j.people} people still farm. ${j.others} have other jobs${j.jobs.length ? ': ' + list(j.jobs) : ''}. ${j.unlocked >= 7 ? 'The village is now a city, like Uruk.' : 'Getting really good at one job is specialization.'}`;
    }
  },
  {
    id: 'market', slug: 'markets-money-and-taxes', lesson: 'Markets, Money and Taxes', title: 'Market Day', place: 'Market outside the city gate',
    text: 'At the market, people trade what they have for what they need. Try three ways the ancient world handled it.',
    think: 'Why is money easier than barter when the baker does not need a pot?',
    anchor: [0, -109], focus: [0, -123, 3],
    controls: [{ id: 'pay', type: 'choice', label: 'How do we trade?', options: [{ id: 'barter', label: 'Barter' }, { id: 'money', label: 'Money' }, { id: 'taxes', label: 'Taxes' }], value: 'barter' }],
    read: v => ({
      barter: 'Barter is swapping goods, like pots for bread. But what if the baker does not need a pot?',
      money: 'People chose things everyone wanted: barley and weighed silver in Mesopotamia, cowrie shells in China and West Africa, then stamped coins from Lydia about 600 BCE.',
      taxes: 'Taxes are what people must give the government. Egyptian farmers gave part of the harvest or paid in work.'
    })[v.pay]
  },
  {
    id: 'caravan', slug: 'trade-routes', lesson: 'Roads of Trade: Silk Road, Royal Road and the Sahara', title: 'The Caravan Yard', place: 'Caravan yard',
    text: 'Each place had something different, so trade with far-away places was worth it. Choose a route and watch who sets out.',
    think: 'Goods travelled along these roads. What else travelled with the traders?',
    anchor: [23.5, -113.5], focus: [38, -127, 3],
    controls: [{ id: 'route', type: 'choice', label: 'Choose a route', options: [{ id: 'silk', label: 'Silk Road' }, { id: 'royal', label: 'Royal Road' }, { id: 'sahara', label: 'Sahara' }], value: 'silk' }],
    read: v => ({
      silk: 'The Silk Road was not one road but many routes linking China and the Mediterranean, about 6,400 km. Most traders went only part way and passed goods on.',
      royal: "Persia's Royal Road ran about 2,500 km from Sardis to Susa. Walking took about 90 days. Messengers on fresh horses took about a week.",
      sahara: 'Camel caravans carried West African gold north and desert salt south. The trade made Ghana, Mali and Songhai rich.'
    })[v.route]
  },
  {
    id: 'palace', slug: 'rulers-and-power', lesson: 'Who Was in Charge? Rulers and Power', title: 'The Palace Steps', place: 'Palace',
    text: 'In an authoritarian government, one ruler or a small group holds nearly all the power. People did not vote. So why does this ruler rule?',
    think: 'Which reason for following a ruler do you think lasted longest? Why?',
    anchor: [-30, -145], focus: [-32, -166, 6],
    controls: [
      { id: 'claim', type: 'choice', label: 'The ruler says', options: [{ id: 'gods', label: 'The gods chose me' }, { id: 'family', label: 'I was born to rule' }, { id: 'force', label: 'I took power' }], value: 'gods' },
      { id: 'follow', type: 'choice', label: 'The people follow because of', options: [{ id: 'tradition', label: 'Tradition' }, { id: 'stability', label: 'Stability' }, { id: 'fear', label: 'Fear' }], value: 'tradition' }
    ],
    read: v => ({
      gods: 'Many rulers said the gods chose them. Egyptians saw the pharaoh as a living god. In China, the Mandate of Heaven could be taken away from a bad ruler.',
      family: 'Most rulers were born into the ruling family. Power passed from parent to child. That is heredity, and a ruling family is a dynasty.',
      force: 'Some rulers used force to take power. A dictatorship is one leader, often taking power by force.'
    })[v.claim] + ' ' + ({
      tradition: 'Tradition: it had always been that way.',
      stability: 'Stability: a strong ruler kept order and organized food.',
      fear: 'Fear: rulers had armies and harsh punishments.'
    })[v.follow]
  },
  {
    id: 'classes', slug: 'social-classes', lesson: 'Pyramids of Power: Social Classes and Gender', title: 'The Pyramid of People', place: 'Stepped terraces',
    text: "Social classes are levels. Egypt's society is often drawn as a pyramid. The top had few people but most of the power, and it was very hard to move up.",
    think: 'Which level has the most people? Which has the most power? Is that fair?',
    anchor: [32, -146], focus: [32, -170, 8],
    controls: [{ id: 'level', type: 'choice', label: 'Light up a level', options: CLASSES.map((c, i) => ({ id: String(i), label: c[0] })), value: '0' }],
    read: v => { const c = CLASSES[+v.level]; return `${c[0]}. ${c[1]}`; }
  },
  {
    id: 'wall', slug: 'rise-and-fall-of-empires', lesson: 'Rise and Fall: Civilizations and Empires', title: 'The Great Wall and Gate', place: 'Far wall of the city',
    text: 'An empire is one ruler controlling many peoples and lands, usually by conquest. Move time forward and watch an empire rise, then fall.',
    think: 'Rome fell in the west in 476 CE. Which cause of decline do you think matters most?',
    anchor: [0, -172], focus: [0, -200, 6],
    controls: [{ id: 'time', type: 'slider', label: 'Move time forward', min: 0, max: 100, value: 0, unit: '' }],
    read: v => {
      const e = empireAt(v.time);
      if (e.phase === 'Rising') return `Rising. What helps: ${list(e.rises.length ? e.rises : ['a strong start'])}.`;
      if (e.phase === 'At its peak') return 'At its peak. Strong government, leaders, army, inventions and wealth all helped it rise.';
      return `${e.phase}. What brings it down: ${list(e.falls.length ? e.falls : ['small cracks at first'])}.`;
    }
  },
  {
    id: 'library', slug: 'ancient-ideas-we-still-use', lesson: 'Ancient Ideas We Still Use', title: 'The Hall of Ideas', place: 'Library on the hill',
    text: 'A legacy is something handed down from the past. Each stand here holds an ancient idea. Choose one and find out where you still meet it today.',
    think: 'Which ancient idea did you use today before lunch?',
    anchor: [0, -220], focus: [0, -234, 4],
    controls: [{ id: 'idea', type: 'choice', label: 'Choose an idea', options: [{ id: 'writing', label: 'Writing' }, { id: 'numbers', label: 'Numbers' }, { id: 'calendar', label: 'Calendar' }, { id: 'laws', label: 'Laws' }, { id: 'democracy', label: 'Democracy' }, { id: 'arches', label: 'Arches' }], value: 'writing' }],
    read: v => ({
      writing: 'Writing began about 3200 BCE. Phoenician letters became Greek, then Roman, then ours. You are reading its legacy right now.',
      numbers: 'Babylonians counted in 60s, so we have 60-minute hours. Our digits and zero came from India.',
      calendar: "Egypt's calendar had 365 days. Caesar's calendar of 46 BCE came next. Ours grew from them.",
      laws: "Hammurabi's laws were written down for everyone to see. Written laws are still how countries work.",
      democracy: 'Athenian citizens voted in the assembly. Only free men born in Athens counted. In Canada we elect representatives.',
      arches: 'Roman arches and concrete let builders span wide spaces. Look for arches in bridges and buildings near you.'
    })[v.idea]
  }
];
STOPS.forEach((s, i) => { s.n = i + 1; });

export const PEOPLE = [
  ['enheduanna', 'Enheduanna', 'High priestess and poet', 'The first author we know by name', [-5, -8]],
  ['hammurabi', 'Hammurabi', 'King of Babylon', 'The Babylonian king of the famous laws', [5, -26]],
  ['hatshepsut', 'Hatshepsut', 'Pharaoh of Egypt', 'The woman who ruled Egypt as pharaoh', [-4, -44]],
  ['bead-maker', 'The Bead-maker of Mohenjo-daro', 'Bead-maker (an imagined person)', 'A bead-maker in a busy, planned Indus city', [6, -80]],
  ['qin-shi-huang', 'Qin Shi Huang', 'First Emperor of China', 'He joined warring lands into one empire', [-7, -98]],
  ['ashoka', 'Ashoka', 'Emperor of the Mauryan Empire', 'An emperor who chose peace after war', [6, -112]],
  ['pericles', 'Pericles', 'Leader of Athens', 'The leader who helped Athens shine', [-5, -136]],
  ['terentius-neo', 'Terentius Neo', 'Baker of Pompeii', 'The Pompeii baker whose portrait survived the volcano', [5, -150]],
  ['claudia-severa', 'Claudia Severa', "Roman officer's wife", 'Her birthday invitation survives after 1,900 years', [-5, -176]],
  ['cyrus', 'Cyrus the Great', 'Founder of the Persian Empire', 'He built the largest empire the world had seen', [5, -188]],
  ['amanirenas', 'Amanirenas', 'Queen (Kandake) of Kush', 'The queen who stood up to Rome', [-5, -208]],
  ['mansa-musa', 'Mansa Musa', 'Mansa (king) of Mali', 'The king who gave away so much gold', [5, -216]]
].map(p => ({ slug: p[0], name: p[1], role: p[2], tagline: p[3], x: p[4][0], z: p[4][1] }));
