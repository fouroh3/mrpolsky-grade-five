"""Real photos for the Ancient Civilizations lessons. Every file is on Wikimedia Commons under a licence that allows reuse on an
ad-supported site with credit (CC0, public domain, CC BY, CC BY-SA, all shown unchanged). Licences and artists were read from each file's
Commons page on Dec 8 2026. Images are hot-linked from Wikimedia (640 px thumbnails); `page` links to the original and its full licence.
To self-host later, download each `src` into site/assets/units/ancient-civilizations/photos/ and change the src."""
T = 'https://upload.wikimedia.org/wikipedia/commons/thumb/'
U = 'https://upload.wikimedia.org/wikipedia/commons/'
C = 'https://commons.wikimedia.org/wiki/File:'

def ph(src, w, h, alt, caption, notice, artist, lic, page, pos='50% 50%'):
    return {'src': src, 'w': w, 'h': h, 'alt': alt, 'caption': caption, 'notice': notice, 'credit': artist, 'license': lic, 'page': C + page, 'pos': pos}

PHOTOS = {
 'what-is-a-civilization': [
  ph(T + '7/79/Ziggurat_of_Ur_Site_in_Nasiriyah_16.jpg/960px-Ziggurat_of_Ur_Site_in_Nasiriyah_16.jpg', 640, 427, 'The huge stepped brick Ziggurat of Ur under a blue sky',
     'The Ziggurat of Ur in Iraq. It was built about 4,100 years ago as a temple.', 'It is made of mud brick, and it still stands.', 'Alli Khalil', 'CC BY-SA 4.0', 'Ziggurat_of_Ur_Site_in_Nasiriyah_16.jpg'),
  ph(T + 'b/b3/Great_bath_view_Mohenjodaro.JPG/960px-Great_bath_view_Mohenjodaro.JPG', 640, 480, 'The brick-lined Great Bath at Mohenjo-daro',
     'The Great Bath at Mohenjo-daro, Pakistan, about 4,500 years old.', 'A big, waterproof pool in the middle of a city. Somebody planned and built this.', 'Saqib Qayyum', 'CC BY-SA 3.0', 'Great_bath_view_Mohenjodaro.JPG'),
 ],
 'history-detectives': [
  ph(T + '3/35/Rosetta_Stone%2C_British_Museum.jpg/960px-Rosetta_Stone%2C_British_Museum.jpg', 640, 745, 'The Rosetta Stone, a dark slab covered in three kinds of writing',
     'The Rosetta Stone in the British Museum, as it looks today.', 'Three bands of writing. The top one is hieroglyphs, the bottom is Greek.', 'APK', 'CC BY 4.0', 'Rosetta_Stone,_British_Museum.jpg', '50% 30%'),
  ph(T + 'b/b6/Qin_Terracotta_Army%2C_Pit_1_09.jpg/960px-Qin_Terracotta_Army%2C_Pit_1_09.jpg', 640, 427, 'Rows of clay soldiers standing in an excavation pit',
     'The Terracotta Army near Xi\'an, China. Farmers digging a well found it in 1974.', 'Archaeologists dig carefully. Every soldier has a different face.', 'Gary Lee Todd, Ph.D.', 'CC0', 'Qin_Terracotta_Army,_Pit_1_09.jpg'),
 ],
 'rivers-and-coasts': [
  ph(T + '1/10/Nile_River%2C_Felucca_boats%2C_Aswan%2C_Egypt.jpg/960px-Nile_River%2C_Felucca_boats%2C_Aswan%2C_Egypt.jpg', 640, 427, 'Sailboats on the Nile River at Aswan',
     'Sailboats called feluccas on the Nile at Aswan, Egypt.', 'Find the boat. People still use the Nile every day.', 'Vyacheslav Argenberg', 'CC BY 4.0', 'Nile_River,_Felucca_boats,_Aswan,_Egypt.jpg'),
  ph(T + '1/1a/Assuan_Elephantine_Nilometer_03.JPG/960px-Assuan_Elephantine_Nilometer_03.JPG', 640, 480, 'Stone steps and marked walls of a nilometer beside the Nile',
     'A nilometer on Elephantine Island, Aswan. Egyptians used nilometers for thousands of years; this one was rebuilt in later times.', 'Find the steps and the marks that show the water level.', 'Olaf Tausch', 'CC BY 3.0', 'Assuan_Elephantine_Nilometer_03.JPG'),
 ],
 'latitude-and-longitude': [
  ph(T + 'b/bc/Eratosthenes.jpg/960px-Eratosthenes.jpg', 640, 927, 'An old picture of Eratosthenes, a bearded man',
     'An old picture of Eratosthenes, made long after he died. Nobody knows what he really looked like.', 'Pictures of ancient people are often guesses. Who made this one?', 'Public domain', 'Public domain', 'Eratosthenes.jpg', '50% 20%'),
  ph(U + 'd/d1/Eratosthenes_experiment.png', 402, 478, 'A diagram of the sun\'s rays reaching the Earth at two places',
     'A diagram of Eratosthenes\' experiment: the same sunlight, two cities, and a curved Earth.', 'The two sticks lean at different angles because the Earth curves.', 'Πέτρος Μπροτζάκης (Petros Brotzakis)', 'CC BY-SA 4.0', 'Eratosthenes_experiment.png'),
 ],
 'environment-and-change': [
  ph(T + '6/6d/Pompeii_Ruins_%26_Mt._Vesuvius_%2848442337717%29.jpg/960px-Pompeii_Ruins_%26_Mt._Vesuvius_%2848442337717%29.jpg', 640, 427, 'Ruins of Pompeii with Mount Vesuvius rising behind',
     'The ruins of Pompeii today, with Vesuvius behind.', 'See how close the mountain is.', 'Gary Todd', 'Public domain', 'Pompeii_Ruins_%26_Mt._Vesuvius_(48442337717).jpg'),
  ph(T + 'a/a1/Pont_du_Gard_004.jpg/960px-Pont_du_Gard_004.jpg', 640, 478, 'The Pont du Gard, a three-level stone aqueduct bridge in France',
     'The Pont du Gard in France, a Roman aqueduct about 2,000 years old.', 'Count the three levels of arches. It carried water across a valley.', 'Marc Ryckaert', 'CC BY 2.5', 'Pont_du_Gard_004.jpg'),
 ],
 'farms-to-cities': [
  ph(T + 'a/ac/Cuneiform_tablet-_administrative_account_of_barley_distribution_with_cylinder_seal_impression_of_a_male_figure%2C_hunting_dogs%2C_and_boars_MET_DP297594.jpg/960px-Cuneiform_tablet-_administrative_account_of_barley_distribution_with_cylinder_seal_impression_of_a_male_figure%2C_hunting_dogs%2C_and_boars_MET_DP297594.jpg', 960, 720,
     'A small pillow-shaped clay tablet covered in tiny wedge marks',
     'A Sumerian clay tablet that records barley being handed out. It is more than 4,000 years old.', 'Each wedge was pressed into wet clay with a reed. This is bookkeeping!', 'The Metropolitan Museum of Art', 'CC0',
     'Cuneiform_tablet-_administrative_account_of_barley_distribution_with_cylinder_seal_impression_of_a_male_figure,_hunting_dogs,_and_boars_MET_DP297594.jpg'),
 ],
 'markets-money-and-taxes': [
  ph(U + 'f/f7/Electrum_trite%2C_Alyattes%2C_Lydia%2C_620-563_BC.jpg', 800, 347, 'Two tiny electrum coins showing a roaring lion',
     'One of the world\'s first coins: an electrum coin from Lydia, about 2,600 years old.', 'A roaring lion on the front. It is only about as wide as your little fingernail.', 'Classical Numismatic Group (CNG)', 'CC BY-SA 3.0', 'Electrum_trite,_Alyattes,_Lydia,_620-563_BC.jpg'),
  ph(T + '1/1a/Roman_Coin%2C_Vespasian%2C_denarius%2C_Rome_%28FindID_658802%29.jpg/960px-Roman_Coin%2C_Vespasian%2C_denarius%2C_Rome_%28FindID_658802%29.jpg', 640, 351, 'Both sides of a silver Roman coin with the head of Emperor Vespasian',
     'A silver denarius with the head of Emperor Vespasian, the tax-collecting emperor of the story.', 'Rulers put their faces on coins so everyone would know who was in charge.', 'Wenke Domscheit / Portable Antiquities Scheme', 'CC BY-SA 2.0', 'Roman_Coin,_Vespasian,_denarius,_Rome_(FindID_658802).jpg'),
 ],
 'trade-routes': [
  ph(U + '3/38/ZhangQianTravels.jpg', 725, 528, 'A painted cave wall showing Zhang Qian saying goodbye to Emperor Wu',
     'A wall painting from the Mogao Caves in Dunhuang, China, showing Zhang Qian leaving the emperor.', 'It was painted about 800 years after he lived, so it shows what artists imagined.', 'PHG', 'Public domain', 'ZhangQianTravels.jpg'),
  ph(U + '9/90/Zhang_Qian.jpg', 980, 610, 'Another Dunhuang wall painting of Zhang Qian travelling west',
     'Another Dunhuang painting of Zhang Qian\'s journey to the west.', 'Compare the two paintings. What is the same? What is different?', 'Unknown artist', 'Public domain', 'Zhang_Qian.jpg'),
 ],
 'rulers-and-power': [
  ph(T + 'd/d9/Thebes%2C_Luxor%2C_Egypt%2C_Temple_of_Hatshepsut%2C_Deir_el-Bahari.jpg/960px-Thebes%2C_Luxor%2C_Egypt%2C_Temple_of_Hatshepsut%2C_Deir_el-Bahari.jpg', 640, 427, 'Hatshepsut\'s terraced temple built into a cliff',
     'Hatshepsut\'s temple at Deir el-Bahari in Egypt, built into the cliff.', 'Terraces, long ramps and rows of columns. A ruler building to be remembered.', 'Vyacheslav Argenberg', 'CC BY 4.0', 'Thebes,_Luxor,_Egypt,_Temple_of_Hatshepsut,_Deir_el-Bahari.jpg'),
  ph(T + '9/95/Large_Kneeling_Statue_of_Hatshepsut_MET_DP117949.jpg/960px-Large_Kneeling_Statue_of_Hatshepsut_MET_DP117949.jpg', 640, 720, 'A large granite statue of Hatshepsut kneeling',
     'A big kneeling statue of Hatshepsut, now in the Metropolitan Museum of Art.', 'She is shown as a pharaoh, with the royal headcloth.', 'The Metropolitan Museum of Art', 'CC0', 'Large_Kneeling_Statue_of_Hatshepsut_MET_DP117949.jpg', '50% 30%'),
 ],
 'social-classes': [
  ph(T + '3/35/Deir_el-Medina_ruins_%282009a%29.jpg/960px-Deir_el-Medina_ruins_%282009a%29.jpg', 640, 427, 'Low stone walls of an ancient workers\' village',
     'What is left of Deir el-Medina, the village where the tomb workers lived.', 'Small houses, packed close together, right beside the desert.', 'Andrew (waldenpond)', 'CC BY 2.0', 'Deir_el-Medina_ruins_(2009a).jpg'),
  ph(T + 'a/a2/Great_Sphinx_of_Giza_and_Pyramid_of_Cheops.jpg/960px-Great_Sphinx_of_Giza_and_Pyramid_of_Cheops.jpg', 640, 427, 'The Great Sphinx in front of the Great Pyramid at Giza',
     'The Great Pyramid and the Sphinx at Giza. The people who built the pyramids were fed and paid workers.', 'Think about how many workers, and how much food, this took.', 'kallerna', 'CC BY-SA 4.0', 'Great_Sphinx_of_Giza_and_Pyramid_of_Cheops.jpg'),
 ],
 'rise-and-fall-of-empires': [
  ph(U + 'e/e3/Sudan_Meroe_Pyramids_30sep2005.jpg', 1280, 960, 'Steep sandstone pyramids in the Sudan desert at Meroe',
     'The pyramids of Meroë in Sudan, built by the rulers of Kush.', 'Kush\'s pyramids are smaller and steeper than Egypt\'s.', 'Fabrizio Demartis', 'CC BY-SA 2.0', 'Sudan_Meroe_Pyramids_30sep2005.jpg'),
  ph(T + '4/41/British_Museum_-_Room_3-_The_Mero%C3%AB_Head_of_Augustus_%2816344569880%29.jpg/960px-British_Museum_-_Room_3-_The_Mero%C3%AB_Head_of_Augustus_%2816344569880%29.jpg', 640, 427, 'The bronze head of Emperor Augustus on display in a museum',
     'The bronze head of Emperor Augustus found at Meroë, now in the British Museum.', 'Look at the eyes. They were inlaid, and they still stare back.', 'Paul Hudson', 'CC BY 2.0', 'British_Museum_-_Room_3-_The_Mero%C3%AB_Head_of_Augustus_(16344569880).jpg'),
 ],
 'ancient-ideas-we-still-use': [
  ph(T + 'c/c8/Antikythera_Fragment_A_%28Front%29.webp/960px-Antikythera_Fragment_A_%28Front%29.webp', 640, 640, 'A corroded lump of bronze with gear teeth showing',
     'Fragment A, the biggest piece of the Antikythera Mechanism.', 'Spot the gear teeth in the green, crusty bronze.', 'Logg Tandy', 'CC BY 4.0', 'Antikythera_Fragment_A_(Front).webp'),
  ph(T + '6/66/Parthenon_-_facade_ouest.jpg/960px-Parthenon_-_facade_ouest.jpg', 640, 505, 'The Parthenon temple on the Acropolis in Athens',
     'The Parthenon in Athens, built about 2,450 years ago while Pericles led the city.', 'Count the columns across the front.', 'Eusebius', 'CC BY 3.0', 'Parthenon_-_facade_ouest.jpg'),
 ],
}

# Wikimedia only serves standard thumbnail widths (960 px used here). Rescale the recorded sizes to match.
for _v in PHOTOS.values():
    for _p in _v:
        if '/960px-' in _p['src']:
            _p['h'] = round(_p['h'] * 960 / _p['w']); _p['w'] = 960
