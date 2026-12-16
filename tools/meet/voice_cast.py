"""Who sounds like whom. name -> (Kokoro voice, speed, pitch shift in semitones).
Kokoro has no style prompt and no child voices, so: pick by sex, age, accent and pitch (check with librosa.pyin);
girls use distinct natural unshifted voices (Daniel: no pitch shift, and not all the same voice); boys (Brian, Auggie, Julian) have NO recording because no free voice sounds like a boy, so they keep the browser voice; elders are lower and a little slower.
Nobody here is a voice clone. People before about 1900 have no recordings, so those are fitting guesses, not likenesses.
Voices: a=American b=British, f/m. af_alloy is firm and brisk; af_nicole is breathy and slow (avoid)."""
CAST = {
 'An Egyptian farmer': ('am_fenrir', .92, 0), 'An Egyptian scribe': ('bm_lewis', .95, 0), "A Roman soldier at Hadrian's Wall": ('bm_george', 1.0, 0),
 'A Sumerian schoolchild': ('af_bella', 1.0, 0), 'Roberta Bondar': ('af_nova', 1.0, 0), 'Grace Hopper': ('af_alloy', 1.05, 0),
 'Beatrice Worsley': ('bf_emma', 1.0, 0), 'Elsie MacGill': ('af_sarah', 1.0, 0), 'Blaise Pascal': ('bm_daniel', .95, 0),
 'Florence Nightingale': ('bf_isabella', 1.0, 0), 'Simon Stevin': ('bm_lewis', 1.0, 0), 'Reginald Fessenden': ('am_eric', 1.0, 0),
 'Benjamin Franklin': ('am_michael', .92, 0), 'Alexander Graham Bell': ('bm_george', .95, 0), 'Thomas "Carbide" Willson': ('am_adam', 1.0, 0),
 'Mary Jackson': ('af_heart', 1.0, 0), 'Ahmes the scribe': ('bm_lewis', .92, 0), 
 'Gary Paulsen': ('am_onyx', .95, 0), 'Frederick Douglass': ('am_onyx', 1.0, 0), 'Nellie Bly': ('af_sarah', 1.05, 0),
 'Mary Ann Shadd Cary': ('af_aoede', 1.0, 0), 'Ida B. Wells': ('af_kore', 1.0, 0), 'Emily Murphy': ('af_nova', 1.0, 0),
 'Lincoln Alexander': ('am_echo', .93, 0), 'Harry Daniels': ('am_adam', 1.0, 0), 'Terry Fox': ('am_liam', 1.0, 0),
 'Tommy Douglas': ('bm_george', 1.0, 0), 'Malala Yousafzai': ('af_kore', 1.0, 0), 'Autumn Peltier': ('af_sky', 1.0, 0),
 'Viola Desmond': ('af_river', 1.0, 0), 'Nellie McClung': ('af_heart', 1.0, 0), 'Marie Tharp': ('af_sarah', .97, 0),
 'Rosalind Franklin': ('bf_isabella', 1.0, 0), 'Ada Lovelace': ('bf_alice', 1.0, 0), 'Fibonacci (Leonardo of Pisa)': ('bm_fable', .95, 0),
 'Pauline Johnson (Tekahionwake)': ('bf_emma', .95, 0), 'Anne Shirley (from Anne of Green Gables)': ('bf_lily', 1.1, 0),
 'Dani': ('af_nova', 1.0, 0), 'Sam': ('am_adam', 1.0, 0), 'Jordan': ('am_eric', 1.0, 0), 'Kiona': ('af_kore', 1.0, 0),
 'Crowfoot (Isapo-muxika)': ('am_onyx', .88, 0), 'Marc': ('am_michael', 1.0, 0), 'Ines': ('af_river', 1.0, 0), 'Étienne': ('am_echo', 1.0, 0),
 'Jacques Cartier': ('bm_daniel', 1.0, 0), 'Donnacona': ('am_onyx', .85, 0), 'Mel': ('af_alloy', 1.0, 0), 'Jules': ('am_liam', 1.0, 0),
 'Elisapee': ('af_aoede', 1.0, 0), 'Mathew': ('am_adam', 1.0, 0), 'A railway worker in the BC mountains': ('am_fenrir', 1.0, 0),
 'Jerry Potts': ('am_echo', .95, 0), 'John Ware': ('am_adam', .95, 0), 'Stephan G. Stephansson': ('bm_lewis', .9, 0),
 'Charles Ora Card': ('am_michael', .92, 0), 'George Pocaterra': ('bm_daniel', 1.0, 0), 'Jimmie Condon': ('am_eric', 1.0, 0),
 'Josef and Endre Csavossy': ('bm_fable', 1.0, 0), 'Wong Yet': ('bm_george', .9, 0), 'Louise McKinney': ('af_jessica', 1.0, 0),
 'Irene Parlby': ('bf_emma', 1.0, 0), 'Henrietta Muir Edwards': ('bf_isabella', .92, 0), 'L. M. Montgomery': ('bf_alice', 1.0, 0),
 'Harry Colebourn': ('bm_lewis', 1.0, 0), 'Mae Jemison': ('af_heart', 1.0, 0), 'Winnie Foster (from Tuck Everlasting)': ('af_sky', .98, 0),
 'Jesse Tuck (from Tuck Everlasting)': ('am_liam', 1.0, 0), 'Mae Tuck (from Tuck Everlasting)': ('af_river', 1.0, 0),
 'The Man in the Yellow Suit (from Tuck Everlasting)': ('bm_fable', .95, 0), 'Rachel Carson': ('af_sarah', .97, 0),
 'Farley Mowat': ('am_michael', 1.0, 0), 'Ernest Thompson Seton': ('bm_george', 1.0, 0), 'Katherine Johnson': ('af_nova', 1.0, 0),
 'Summer Dawson (from Wonder)': ('af_jessica', 1.0, 0), 'Via Pullman (from Wonder)': ('af_jessica', 1.0, 0),
 'Noah Webster': ('bm_george', .9, 0),
}

# Every character gets a different voice. There are only ~25 natural English voices, so when a voice is already taken the next
# person gets a mix of that voice and a partner of the same sex and accent group (Kokoro supports mixing voices), at a different ratio.
PARTNERS = {'am': ['am_adam', 'am_michael', 'am_eric', 'am_echo', 'am_liam', 'am_fenrir', 'am_puck', 'am_onyx'],
            'bm': ['bm_george', 'bm_lewis', 'bm_daniel', 'bm_fable'],
            'af': ['af_nova', 'af_sarah', 'af_heart', 'af_kore', 'af_river', 'af_jessica', 'af_alloy', 'af_aoede'],
            'bf': ['bf_emma', 'bf_isabella', 'bf_alice', 'bf_lily']}
RATIOS = [.7, .6, .8, .65, .75, .55]
def resolved():
    """name -> (voice name or (base, partner, ratio), speed, semitones, label)"""
    used, out = {}, {}
    for name, (v, sp, st) in CAST.items():
        k = used.get(v, 0); used[v] = k + 1
        if k == 0: out[name] = (v, sp, st, v); continue
        pool = [p for p in PARTNERS[v[:2]] if p != v]; p = pool[(k - 1) % len(pool)]; r = RATIOS[(k - 1) % len(RATIOS)]
        out[name] = ((v, p, r), sp, st, f'{v} {int(r * 100)}% + {p}')
    return out
