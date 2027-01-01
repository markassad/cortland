"""
data.py - tokenizer, vocabulary, input features and training samples.

The tokenizer and the feature hashes here are the specification: src/cortland.s
does exactly the same on the Apple IIgs, and tools/infer.py checks it.
"""
import json
import os
import random
import re

from corpus import INTENTS
from games_data import released, unreleased
from iigs_facts import FACTS as IIGS_FACTS

FACT_FILES = ["kb_hardware", "kb_cpu", "kb_dev", "kb_applesoft"]       # more facts, one file per subject

# There are two models on the disk, and this says which one is being made:
#   tech   the Apple IIgs and its hardware, the 65C816, the sound chip, programming, Applesoft
#   games  the games: what they are, who made and published them, and lists of them
# Both can chat.  Each knows the questions of the other only well enough to send you there.
KB = os.environ.get("CORTLAND_KB", "tech")
assert KB in ("tech", "games"), KB
OTHER = {"tech": "Games", "games": "Tech"}[KB]
REDIRECT = {"tech": [f"That is a question for Cortland {OTHER}. Press Tab to switch to it.",
                     f"I know the machine, not its games. Press Tab to ask Cortland {OTHER}.",
                     f"Games are in my other half. Press Tab for Cortland {OTHER}."],
            "games": [f"That is a question for Cortland {OTHER}. Press Tab to switch to it.",
                      f"I know the games, not the machine. Press Tab to ask Cortland {OTHER}.",
                      f"The hardware and the code are in my other half. Press Tab for Cortland {OTHER}."]}[KB]
ASK = {"tech": ["Ask me about the Apple IIgs and its hardware, the 65816 and its instructions, the sound chip, Applesoft BASIC or writing IIgs software.",
                "I know the Apple IIgs and its chips, the 65816 instruction set, Applesoft BASIC and how to write IIgs software. Press Tab for the games.",
                "Try me on IIgs hardware, 65816 assembly, Applesoft commands or the Ensoniq sound chip. Or we can just chat."],
       "games": ["Ask me about any Apple IIgs game: what it is, who made it, who published it and when it came out.",
                 "I know the games of the Apple IIgs, the people who made them and the years. Press Tab for the hardware and the code.",
                 "Try me on a game, a publisher, a year or a kind of game, like puzzle games. Or we can just chat."]}[KB]
MINE = {"tech": ("chat", "fact"), "games": ("chat", "game", "list")}[KB]


def all_facts():
    """Every fact, with no question asked twice: the first fact to claim a question keeps it."""
    import importlib
    taken = {s for it in INTENTS for p in it["pats"] if "{name}" not in p for s in expand(p)}
    out = []
    for facts in [IIGS_FACTS] + [importlib.import_module(m).FACTS for m in FACT_FILES]:
        for pats, answer in facts:
            keep = []
            for p in pats:
                ex = expand(p)
                if not any(e in taken for e in ex):
                    keep.append(p)
                    taken.update(ex)
            if keep:
                out.append((keep, answer))
    return out

def more_questions(taken):
    """Other ways to ask about each fact, written by Claude (tools/paraphrase.py): answer -> questions.
    One question for each fact is held back to test with (see held_out), and none is used twice."""
    data = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb_questions.json")))
    held = {" ".join(norm_words(x["held"])) for x in data}
    count = {}
    for x in data:
        for q in {" ".join(norm_words(q)) for q in x["questions"]}:
            count[q] = count.get(q, 0) + 1
    return {x["answer"]: [q for q in dict.fromkeys(" ".join(norm_words(q)) for q in x["questions"])
                          if count[q] == 1 and q not in held and q not in taken] for x in data}


def held_out():
    """(question, answer) for each fact: questions that training never sees."""
    data = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb_questions.json")))
    return [(x["held"], x["answer"]) for x in data]


# ---- model input layout ---------------------------------------------------
MORE_MIN = int(os.environ.get("CORTLAND_MORE_MIN", "12"))      # (see Data._build_vocab)
NW = {"tech": 2688, "games": 3008}[KB]         # word rows (one for every word that can be asked)
NB = 1024         # word-pair buckets   (hash of two consecutive ids)
NT = 1024         # character trigram buckets
NH = 64           # previous-reply buckets (token id & 63)
F_WORD, F_PAIR, F_TRI, F_HIST = 0, NW, NW + NB, NW + NB + NT
F_OOV = F_HIST + NH       # the message has a word that is not in the vocabulary
F_MEM = F_OOV + 1         # a name is remembered
F_PREV = F_OOV + 2        # there was a previous reply
NFEAT = F_OOV + 4         # (one spare; keeps the count a multiple of 4)

T_END, T_COPY, T_NAME, T_NEW = 0, 1, 2, 3   # <name>: the remembered name; <new>: take the name from this message
NSPECIAL = 4
PUNCT = [".", ",", "!", "?"]
SPECIAL = {"<copy>": T_COPY, "<name>": T_NAME, "<new>": T_NEW}
MAXLINE = 76      # characters the user can type
MAXREPLY = 48     # tokens

# ---- tokenizer ------------------------------------------------------------


def key(word):
    """How a vocabulary word is matched against typed text."""
    return word.lower().replace("'", "")


def norm_words(text):
    """Typed text -> list of words (lower case, apostrophes dropped, ? and + kept as words)."""
    out, cur = [], ""
    for ch in text.lower():
        if ch == "'":
            continue
        if ch.isascii() and (ch.isalpha() or ch.isdigit()):
            cur += ch
            continue
        if cur:
            out.append(cur)
            cur = ""
        if ch in "?+":
            out.append(ch)
    if cur:
        out.append(cur)
    return out


def rotl5(h):
    return ((h << 5) | (h >> 11)) & 0xFFFF


def fin(h):
    h = (h + (h << 3)) & 0xFFFF
    return (h ^ (h >> 8)) & 0x3FF


def pair_hash(a, b):
    return fin(rotl5(a) ^ b)


def tri_hash(c1, c2, c3):
    return fin(rotl5(rotl5(c1) ^ c2) ^ c3)


def split_reply(text):
    """Reply text -> tokens as written (punctuation split off the end of words)."""
    toks = []
    for w in text.split():
        tail = []
        while len(w) > 1 and w[-1] in ".,!?":
            tail.append(w[-1])
            w = w[:-1]
        toks.append(w)
        toks.extend(reversed(tail))
    return toks


def expand(pat):
    """All strings a {a|b} pattern stands for."""
    m = re.search(r"\{([^{}]*\|[^{}]*)\}", pat)
    if not m:
        return [" ".join(pat.split())]
    out = []
    for alt in m.group(1).split("|"):
        out.extend(expand(pat[:m.start()] + alt + pat[m.end():]))
    return out


def rand_expand(pat, rng):
    while True:
        m = re.search(r"\{([^{}]*\|[^{}]*)\}", pat)
        if not m:
            return " ".join(pat.split())
        pat = pat[:m.start()] + rng.choice(m.group(1).split("|")) + pat[m.end():]


# ---- sums: generated rather than written out -------------------------------
NUMWORD = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
SUM_PATS = ["what is {a} plus {b}", "what is {a} + {b}", "{a} + {b}", "{a} plus {b}", "whats {a} + {b}", "whats {a} plus {b}",
            "add {a} and {b}", "how much is {a} plus {b}", "what is {a} and {b}", "{a} + {b} =", "what does {a} plus {b} make",
            "can you add {a} and {b}", "what is {a} + {b} ?", "{a} and {b}", "how much is {a} + {b}", "{a} plus {b} is",
            "what is the sum of {a} and {b}", "tell me {a} plus {b}"]
SUM_REPS = ["{a} plus {b} is {c}.", "That is {c}.", "{c}. I added it with my own CPU."]

# words a person may type as a name or a thing that is not in the vocabulary
NAMES = """james john robert michael david richard joseph thomas charles daniel matthew anthony mark donald paul andrew joshua
kenneth kevin brian george timothy ronald edward jason jeffrey ryan jacob gary nicholas eric jonathan stephen larry justin scott
brandon benjamin samuel gregory alexander frank patrick raymond jack dennis jerry tyler aaron jose adam nathan henry douglas zachary
peter kyle noah ethan jeremy walter christian keith roger terry austin sean gerald carl harold dylan arthur lawrence jordan jesse
bryan billy bruce gabriel joe logan alan juan albert willie elijah wayne randy vincent mason roy ralph bobby russell bradley philip
mary patricia jennifer linda elizabeth barbara susan jessica sarah karen lisa nancy betty margaret sandra ashley kimberly emily donna
michelle carol amanda dorothy melissa deborah stephanie rebecca sharon laura cynthia kathleen amy angela shirley anna brenda pamela
emma nicole helen samantha katherine christine debra rachel carolyn janet catherine maria heather diane ruth julie olivia joyce
virginia victoria kelly lauren christina joan evelyn judith megan andrea cheryl hannah jacqueline martha gloria teresa ann sara
madison frances kathryn janice jean abigail alice judy sophia grace denise amber doris marilyn danielle beverly isabella theresa
ada mike dave bob tom tim jim sam ben max leo zoe mia ava ian amy liam omar ali chen yuki raj priya ahmed fatima carlos sofia
ivan olga hans greta pierre marie luca giulia kenji sakura wei ming arjun anika kofi amara mateo lucia finn nora oskar ingrid
pizza football soccer tennis guitar piano python banana chocolate dinosaur dragon wizard unicorn pirate ninja zombie robot
elephant giraffe penguin dolphin octopus kangaroo koala wombat platypus volcano tornado rainbow thunder lightning galaxy
bitcoin facebook twitter youtube netflix minecraft pokemon nintendo playstation xbox tesla spacex nasa quantum blockchain
philosophy psychology chemistry biology physics economics politics democracy capitalism socialism religion buddhism
spaghetti hamburger sushi taco burrito pancake waffle cookie donut sandwich broccoli carrot potato tomato
melbourne sydney brisbane perth adelaide tokyo berlin madrid moscow beijing delhi cairo lagos toronto chicago boston seattle
skateboard bicycle motorcycle airplane helicopter submarine rocket satellite telescope microscope
basketball baseball hockey cricket rugby golf swimming surfing skiing karate yoga chess poker
""".split()
SYL = ["ba", "be", "bi", "bo", "bu", "da", "de", "di", "do", "ka", "ke", "ki", "ko", "la", "le", "li", "lo", "lu", "ma", "me", "mi",
       "mo", "na", "ne", "ni", "no", "ra", "re", "ri", "ro", "sa", "se", "si", "so", "ta", "te", "ti", "to", "va", "vi", "zo", "za",
       "sh", "ch", "th", "an", "en", "in", "on", "ar", "er", "or", "el", "al", "x", "z", "q", "y", "ck", "ng", "st", "tr", "pl", "gr"]

PREFIX = ["hey", "so", "well", "ok", "okay", "um", "oh", "and", "but", "now", "please", "cortland", "hey cortland", "ok cortland",
          "hi", "hello", "say", "tell me", "so tell me", "i wonder", "can you tell me", "do you know", "i would like to know",
          "quick question", "one more thing", "i was wondering", "could you tell me", "just curious", "also", "right", "next question",
          "please tell me", "i want to know", "do you happen to know", "question", "alright", "hmm"]
SUFFIX = ["please", "cortland", "then", "now", "?", "? ?", "today", "ok", "i wonder", "my friend", "computer", "anyway", "exactly",
          "again", "for me", "i want to know", "do you know", "tell me", "thanks", "if you can", "by the way"]
FILLER = ["actually", "exactly", "really", "just", "then", "so", "please", "anyway", "again", "basically", "now", "you know",
          "in total", "for me", "to me", "back then", "kind of", "even", "ever", "still", "also", "maybe", "well"]
STOP = {"the", "a", "an", "is", "are", "was", "do", "does", "did", "of", "for", "to", "in", "on", "me", "you", "please", "that", "it"}

# words that carry no subject: a question is scrambled by keeping the others (see Data.keywords)
EMPTY = STOP | {"what", "whats", "which", "i", "can", "could", "would", "should", "tell", "about", "my", "have", "has", "be", "there",
                "give", "explain", "describe", "know", "and", "with", "from", "by", "at"}
LOOSE = ["what", "which", "whats", "is", "the", "the", "a", "does", "do", "it", "i", "want", "to", "can", "you", "tell", "me", "about", "of",
         "in", "on", "for", "that", "one", "thing", "explain", "would", "like", "know", "was", "with", "so", "this", "are", "called"]

# other ways of saying the same thing: swapped in at random while training
SYN = [
    ("what is the", ["whats the", "tell me the", "give me the", "what was the", "i want to know the", "do you know the"]),
    ("what is", ["whats", "what was", "what exactly is", "explain", "describe", "tell me about", "i want to know about",
                 "give me info on", "can you explain", "do you know what is", "what would be"]),
    ("what are", ["what were", "tell me about", "describe", "list", "which are"]),
    ("what does", ["whats", "what would", "what exactly does", "tell me what does"]),
    ("tell me about", ["describe", "explain", "what about", "talk about", "give me info on", "i want to know about",
                       "what can you tell me about", "info on", "say something about", "tell me more about"]),
    ("who made", ["who created", "who built", "who is behind", "who did", "who was behind", "who developed", "who came up with"]),
    ("who wrote", ["who programmed", "who was the author of", "who coded", "who made"]),
    ("who is", ["whos", "who was", "who exactly is", "do you know who is"]),
    ("when was", ["what year was", "in what year was", "what date was", "on what day was"]),
    ("when did", ["what year did", "in what year did", "what date did", "what day did"]),
    ("how many", ["what number of", "how much", "the number of", "about how many"]),
    ("how much", ["how many", "what amount of", "about how much"]),
    ("how do i", ["how can i", "how would i", "how do you", "how to", "how should i", "what is the way to", "show me how to", "tell me how to"]),
    ("do you know", ["have you heard of", "are you aware of", "you know", "do you happen to know"]),
    ("can you", ["could you", "will you", "would you", "are you able to", "can u"]),
    ("i want", ["i would like", "i need", "id like", "give me"]),
    ("released", ["launched", "introduced", "put out", "first sold"]),
    ("come out", ["appear", "launch", "ship", "get released", "go on sale"]),
    ("came out", ["appeared", "launched", "shipped", "went on sale"]),
    ("discontinued", ["stopped", "ended", "dropped", "taken off the market"]),
    ("the iigs", ["the apple iigs", "the gs", "the 2gs", "the apple 2gs", "a iigs", "an apple iigs", "iigs", "this computer", "this machine"]),
    ("the apple iigs", ["the iigs", "the gs", "the 2gs", "the apple 2gs", "a iigs", "this computer"]),
    ("memory", ["ram"]), ("ram", ["memory"]), ("colors", ["colours"]), ("cpu", ["processor"]), ("processor", ["cpu"]),
    ("cost", ["sell for"]), ("price", ["cost"]), ("how fast", ["how quick", "what speed"]),
    ("what kind of", ["what sort of", "what type of", "which kind of"]),
    ("name some", ["list some", "give me some", "tell me some", "what are some", "show me some", "list a few", "name a few"]),
    ("recommend", ["suggest"]), ("a good", ["a great", "a nice", "a fun"]),
    ("why is", ["why was", "how come"]), ("why did", ["how come"]),
    ("command", ["statement", "keyword"]), ("instruction", ["opcode", "mnemonic"]), ("opcode", ["instruction"]),
    ("have", ["got", "come with"]), ("use", ["work with"]), ("which", ["what"]), ("does", ["did"]),
    ("operating system", ["os", "system software"]), ("sound chip", ["audio chip", "sound hardware"]),
    ("games", ["titles"]), ("made", ["created", "built"]), ("inside", ["in"]), ("computer", ["machine"]),
]
QWORDS = {"what", "whats", "who", "where", "when", "why", "how", "do", "does", "did", "are", "is", "can", "will", "which",
          "am", "have", "should", "could", "would", "may"}

FALLBACK = ["I am not sure I understand. Can you say that another way?",
            "Sorry, I did not get that. I am only a small model.",
            "I do not know what to say to that. Ask me about " + ("this computer!" if KB == "tech" else "a game!"),
            "Hmm. That is too hard for my 4 bit brain. Try something else."]


def an(kind):
    return ("an " if kind[0] in "aeiou" else "a ") + kind


def listing(titles):
    return ", ".join(titles[:-1]) + " and " + titles[-1]


def short_titles(titles, n):
    """n titles that are quick to say: fewest words first."""
    return sorted(titles, key=lambda t: (len(t.split()), t))[:n]


def knowledge():
    """Intents made from the games list and the IIgs facts."""
    out = []

    def add(group, pats, reps, weight=1):
        out.append(dict(pats=pats, reps=reps if isinstance(reps, list) else [reps], group=group, weight=weight))

    facts = all_facts()
    taken = {" ".join(norm_words(s)) for pats, _ in facts for p in pats for s in expand(p)}
    taken |= {" ".join(norm_words(s)) for it in INTENTS for p in it["pats"] if "{name}" not in p for s in expand(p)}
    more = more_questions(taken) if KB == "tech" else {}
    for pats, answer in facts:
        add("fact", pats, answer)
        out[-1]["more"] = more.get(answer, [])

    rel, unrel = released(), unreleased()
    every = [g["title"] for g in rel + unrel]
    for g in rel + unrel:
        t = g["title"]
        names = [t.lower()]
        words = t.lower().split()
        for n in range(1, len(words)):           # the shortest unique start of a long title also names it
            pre = " ".join(words[:n])
            if (n >= 2 or len(pre) >= 6) and sum(1 for o in every if (o.lower() + " ").startswith(pre + " ")) == 1:
                if pre not in names:
                    names.append(pre)
                break
        T = "{" + "|".join(names + [names[0]] * 2) + "}" if len(names) > 1 else names[0]
        general = [f"what is {T}", f"tell me about {T}", f"do you know {T}", T, f"have you heard of {T}", f"what do you know about {T}",
                   f"have you played {T}", f"is {T} good", f"what kind of game is {T}", f"{T} game", f"do you know the game {T}",
                   f"what about {T}", f"do you like {T}", f"is {T} a game", f"describe {T}", f"is there a game called {T}",
                   f"describe the game {T}", f"give me info on {T}", f"i want to know about {T}", f"anything about {T}", f"{T} what is it",
                   f"what sort of game is {T}", f"{T} what kind of game is that", f"can you tell me about {T}", f"info on {T}",
                   f"did {T} come out on the iigs", f"was {T} released", f"did {T} ever come out", f"is {T} on the iigs"]
        who = [f"who made {T}", f"who wrote {T}", f"who created {T}", f"who developed {T}", f"who programmed {T}", f"who is the author of {T}",
               f"who made the game {T}", f"who did {T}", f"who designed {T}",
               f"who is behind {T}", f"{T} was written by whom", f"who was the author of {T}", f"{T} who made it", f"{T} author",
               f"who is responsible for {T}", f"{T} was made by whom", f"who built {T}", f"by whom was {T} made"]
        pub = [f"who published {T}", f"who sold {T}", f"what company made {T}", f"who was the publisher of {T}", f"which company published {T}",
               f"what company published {T}", f"which company put out {T}", f"{T} publisher", f"who put out {T}", f"who released {T}",
               f"{T} was published by whom", f"what company sold {T}"]
        when = [f"when was {T} released", f"when did {T} come out", f"what year is {T} from", f"what year was {T} made", f"how old is {T}",
                f"when was {T} made", f"what year did {T} come out", f"when is {T} from", f"what year was {T} released", f"in what year did {T} appear", f"what was the release year of {T}",
                f"{T} came out when", f"release date of {T}", f"{T} release year", f"what is the release date of {T}", f"{T} is from what year",
                f"when did {T} appear", f"the year of {T}"]
        if "kind" not in g:                      # never released
            how = f"{g['dev']} planned it for {g['year']}." if g["year"] else f"{g['dev']} planned it."
            add("game", general + who + pub + when, f"{t} was never released for the IIgs. {how}", weight=2)
            continue
        d, p_, y, k = g["dev"], g["pub"], g["year"], an(g["kind"])
        if d and p_:
            add("game", general, f"{t} is {k} from {y}. It was made by {d} and published by {p_}.", weight=2)
        elif p_:
            add("game", general, f"{t} is {k} from {y}, published by {p_}.", weight=2)
        else:
            add("game", general, f"{t} is {k} from {y}, made by {d}.", weight=2)
        add("game", who, f"{t} was made by {d}." if d else f"I do not know who wrote {t}. It was published by {p_}.")
        add("game", pub, f"{t} was published by {p_}." if p_ else f"{t} had no publisher that I know of. It was made by {d}.", weight=0.6)
        add("game", when, f"{t} came out in {y}.")

    def group(keyf):
        m = {}
        for g in rel:
            for k in keyf(g):
                if k:
                    m.setdefault(k, []).append(g["title"])
        return m
    for p_, ts in group(lambda g: [g["pub"]]).items():
        if len(ts) >= 3:
            q = p_.lower()
            add("list", [f"what games did {q} {{make|publish|release|sell}}", f"{q} games", f"what did {q} {{make|publish}}", f"tell me about {q}",
                         f"who is {q}", f"what is {q}", f"do you know {q}", q, f"games {{by|from}} {q}", f"name some {q} games"],
                f"{p_} published {listing(short_titles(ts, 4))}, and more." if len(ts) > 4 else f"{p_} published {listing(ts)}.")
    people = group(lambda g: [x.strip() for x in g["dev"].replace(" and ", ",").split(",")])
    pubs = {g["pub"] for g in rel}
    for d, ts in people.items():
        if len(ts) >= 3 and d not in pubs:
            q = d.lower()
            add("list", [f"who is {q}", f"what did {q} {{make|write}}", f"what games did {q} {{make|write}}", f"tell me about {q}", q,
                         f"do you know {q}", f"games by {q}", f"what is {q}", f"who was {q}"],
                f"{d} made {listing(short_titles(ts, 4))}, and more." if len(ts) > 4 else f"{d} made {listing(ts)}.")
    GEN = {"adventure": ["adventure"], "rpg": ["role playing", "rpg"], "sports": ["sports", "sport"], "puzzle": ["puzzle"], "arcade": ["arcade"],
           "action": ["action"], "board": ["board"], "card": ["card"], "shooter": ["shooting", "shooter", "shoot em up"],
           "turn strategy": ["strategy"], "simulation": ["simulation"], "racing": ["racing", "driving", "car"], "text adventure": ["text adventure", "text"],
           "gambling": ["gambling"], "nintendo": ["nintendo"], "action adventure": ["action adventure"]}
    bygenre = group(lambda g: [g["genre"]])
    for key_, qs in GEN.items():
        ts = sorted(bygenre[key_])
        q = "{" + "|".join(qs) + "}" if len(qs) > 1 else qs[0]
        kind = rel[[g["genre"] for g in rel].index(key_)]["kind"]
        kinds = "ports of Nintendo games" if key_ == "nintendo" else kind + "s"
        picks = [short_titles(ts[i::2], 3) for i in (0, 1)] if len(ts) >= 6 else [short_titles(ts, 3)]
        add("list", [f"name some {q} games", f"what {q} games are there", f"do you know any {q} games", f"recommend {{a|an}} {q} game",
                     f"what is a good {q} game", f"{q} games", f"what {q} games do you know", f"i like {q} games", f"are there any {q} games",
                     f"tell me about {q} games", f"what are the best {q} games", f"list a few {q} games", f"i am looking for a good {q} game",
                     f"got any {q} games to suggest", f"can you list some {q} games", f"i want {{a|an}} {q} game", f"suggest {{a|an}} {q} game",
                     f"which {q} games are good", f"give me some {q} games", f"any good {q} games"],
            [f"Some {kinds} for the IIgs are {listing(p)}." for p in picks], weight=2)
    for y, ts in sorted(group(lambda g: [g["year"]]).items()):
        if len(ts) >= 3:
            add("list", [f"what games came out in {y}", f"games from {y}", f"what was released in {y}", f"what games are from {y}", f"name some games from {y}",
                         f"what happened in {y}", f"{y} games", f"what came out in {y}"],
                f"In {y} there were {listing(short_titles(ts, 3))}, and more.")
    add("list", ["how many {iigs|apple iigs|} games are there", "how many games do you know", "how many games were made for the {iigs|apple iigs}",
                 "how many games does the iigs have", "how many games", "do you know all the iigs games", "how many iigs games do you know"],
        f"I know of {len(rel)} games that came out for the IIgs, and {len(unrel)} that were never released.", weight=3)
    add("list", ["what games do you know", "name some {iigs|apple iigs|} games", "what games are there for the {iigs|apple iigs}", "recommend a game",
                 "what is a good game", "what game should i play", "what are the best {iigs|} games", "what is the best {iigs|} game", "tell me about {iigs|} games",
                 "what are good iigs games", "what games are there", "do you know any games", "which game should i play", "what is your favorite game",
                 "suggest a game", "what should i play", "what games can i play"],
        ["I know a few hundred. Try Zany Golf, The Immortal, Out of This World or Alien Mind.",
         "There are many. Thexder, Arkanoid, Dungeon Master and The Bard's Tale are famous ones.",
         "Ask me about one! I like Zany Golf, Shadowgate, Tetris and King's Quest."], weight=6)
    add("list", ["what games were never released", "which games were never released", "what unreleased games are there", "name some unreleased games",
                 "what games were {canceled|cancelled}", "which iigs games never came out", "what games never came out", "tell me about unreleased games"],
        ["Some games that never came out for the IIgs are Bubble Bobble, SimCity and Ultima V.",
         "Space Quest III, Pool of Radiance and Monopoly were planned for the IIgs but never released."], weight=3)
    add("list", ["what are the newest {iigs|} games", "are there new {iigs|} games", "are people still making iigs games", "what are the latest {iigs|} games",
                 "are there any new games for the iigs", "is anyone still writing iigs games", "what new games are there"],
        ["Yes! In 2026 there were Doom, Sinistar, Pac Man GS and Pitfall GS.",
         "People still write IIgs games. Brutal Deluxe and Lucas Scharenbroich have made many in the last few years."], weight=3)
    for it in out:                               # the other model's questions: all we say is where to ask them
        if it["group"] not in MINE:
            it.update(group="other", reps=REDIRECT)
    if KB == "tech":
        # Words found in only a few game titles would each cost a row, for a question this model does
        # not answer.  They stay unknown; the titles are then only asked about with a word like
        # "game" or "published" that gives the subject away.
        own, count = set(), {}
        for it in INTENTS + out:
            ws = {w for p in it["pats"] for s in expand(p.replace("{name}", " ")) for w in norm_words(s)}
            if it.get("group") == "other":
                for w in ws:
                    count[w] = count.get(w, 0) + 1
            else:
                own |= ws
        known = own | {w for w, n in count.items() if n > 8}
        cue = {"game", "games", "published", "publisher", "released", "author", "wrote", "programmed", "developed"}
        kept = []
        for it in out:
            if it["group"] == "other":
                pats = []
                for p in it["pats"]:
                    for s in expand(p):
                        ws = norm_words(s)
                        if all(w in known for w in ws):
                            pats.append(s)
                        elif cue & set(ws):
                            pats.append(" ".join(w if w in known else "{name}" for w in ws))
                if not pats:
                    continue
                it["pats"] = pats
            kept.append(it)
        out = kept
    return out


KNOWN_NAMES = """john rebecca steve tom ken will brian dave mark peter jason richard david bob jim al ed scott roger mike andy doug
jeff paul larry mario greg ryan tony chris sean eric kevin jay jerry ian joe don dan jack matt rob lane james""".split()


class Data:
    def __init__(self):
        self.intents = [dict(i) for i in INTENTS] + knowledge()
        for it in self.intents:                  # "what can I ask you": each model names its own subjects
            if "what can i ask you" in it["pats"]:
                it["reps"] = ASK
        self.fallback = FALLBACK
        self._build_vocab()
        for it in self.intents:
            it["rep_ids"] = [self.encode_reply(r) for r in it["reps"]]
        self.fallback_ids = [self.encode_reply(r) for r in self.fallback]
        self.by_tag = {}
        self.untagged = []
        for it in self.intents:
            if "tag" in it:
                self.by_tag.setdefault(it["tag"], []).extend(it["rep_ids"])
            else:
                self.untagged.extend(it["rep_ids"])
        self.untagged.extend(self.fallback_ids)
        self.all_reps = self.untagged + [r for v in self.by_tag.values() for r in v]
        known = set(self.w2i)
        self.names = [n for n in NAMES if n not in known]
        self.known_names = [n for n in KNOWN_NAMES if n in known]
        self.groups = {}
        for k, it in enumerate(self.intents):
            self.groups.setdefault(it.get("group", "chat"), []).append(k)
        self.gweights = {g: [self.intents[k].get("weight", 1) for k in ks] for g, ks in self.groups.items()}
        self.in_words = [w for w in self.w2i if w.isalnum()]

    # -- vocabulary ---------------------------------------------------------
    def _all_replies(self):
        for it in self.intents:
            yield from it["reps"]
        yield from self.fallback
        for a in range(11):
            for b in range(11):
                for r in SUM_REPS:
                    yield r.format(a=a, b=b, c=a + b)

    def _build_vocab(self):
        """Words keep the capitals they are written with ("World Games" and "the world" are two
        tokens); only the first word of a sentence is put in lower case, unless it is only ever
        seen with a capital."""
        inside = set()                       # forms seen inside a sentence
        for rep in self._all_replies():
            start = True
            for t in split_reply(rep):
                if t in PUNCT:
                    start = t != ","
                elif t in SPECIAL:
                    start = False
                else:
                    if not start:
                        inside.add(t)
                    start = False
        self.itos = ["<end>", "<copy>", "<name>", "<new>"] + PUNCT
        self.form = {}                       # (word as written, at sentence start) -> token text
        seen = set(self.itos)
        for rep in self._all_replies():
            start = True
            for t in split_reply(rep):
                if t in PUNCT:
                    start = t != ","
                    continue
                if t in SPECIAL:
                    start = False
                    continue
                f = t
                if start and t not in inside and t[0].isupper():
                    f = t[0].lower() + t[1:]
                elif start and t[0].isupper() and (t[0].lower() + t[1:]) in inside:
                    f = t[0].lower() + t[1:]
                self.form[(t, start)] = f
                if f not in seen:
                    seen.add(f)
                    self.itos.append(f)
                start = False
        # every word a question can hold
        pats = [p for it in self.intents for p in it["pats"]] + [p.format(a="1", b="2") for p in SUM_PATS]
        pats += [" ".join(NUMWORD), " ".join(PREFIX), " ".join(SUFFIX), " ".join(FILLER), "+ ? 0 1 2 3 4 5 6 7 8 9 10"]
        pats += [a for _, alts in SYN for a in alts]
        asked = []
        for p in pats:
            for s in expand(p.replace("{name}", " ")):
                asked.extend(norm_words(s))
        # the questions Claude wrote use many words once or twice: only those seen in at least MORE_MIN
        # of them get a row, and the others are unknown words, as they would be in a real question
        count = {}
        for it in self.intents:
            for q in it.get("more", ()):
                for w in dict.fromkeys(norm_words(q)):     # (not a set: every process must get the same order)
                    count[w] = count.get(w, 0) + 1
        asked += [w for w, n in count.items() if n >= MORE_MIN]
        asked = list(dict.fromkeys(asked))
        askset = set(asked)
        # order: special and punctuation; words that are said and asked; words that are only
        # said (these are never looked up, and have no input row); words that are only asked
        head, words = self.itos[:NSPECIAL + len(PUNCT)], self.itos[NSPECIAL + len(PUNCT):]
        both = [w for w in words if key(w) in askset]
        said = [w for w in words if key(w) not in askset]
        self.itos = head + both + said
        self.n_both = len(head) + len(both)          # ids below this: said and asked
        self.n_out = len(self.itos)
        self.tok = {w: i for i, w in enumerate(self.itos)}
        self.w2i = {}
        for i, w in enumerate(self.itos[:self.n_both]):
            if i >= NSPECIAL and w not in (".", ",", "!"):
                self.w2i.setdefault(key(w), i)
        for w in asked:
            if w not in self.w2i:
                self.w2i[w] = len(self.itos)
                self.itos.append(w)
        self.n_vocab = len(self.itos)
        self.n_gap = self.n_out - self.n_both        # ids of words that are only said
        assert self.n_vocab - self.n_gap <= NW, self.n_vocab - self.n_gap

    def word_row(self, i):
        """The input row of a word that can be asked."""
        assert i < self.n_both or i >= self.n_out
        return i if i < self.n_both else i - self.n_gap

    def encode_reply(self, text):
        ids, start = [], True
        for t in split_reply(text):
            if t in SPECIAL:
                ids.append(SPECIAL[t])
                start = False
            elif t in PUNCT:
                ids.append(NSPECIAL + PUNCT.index(t))
                start = t != ","
            else:
                ids.append(self.tok[self.form[(t, start)]])
                start = False
        assert len(ids) < MAXREPLY, text
        assert all(i < self.n_out for i in ids)
        return ids

    def decode(self, ids, copy="xyzzy", name="xyzzy"):
        """Token ids -> text, the way the IIgs prints it."""
        out, start = "", True
        for i in ids:
            if i == T_END:
                break
            w = self.itos[i]
            if i in (T_COPY, T_NAME, T_NEW):
                w = (copy if i == T_COPY else name).capitalize()
            if w in PUNCT:
                out += w
                if w != ",":
                    start = True
                continue
            if start and "a" <= w[0] <= "z":
                w = w[0].upper() + w[1:]
            out += (" " if out else "") + w
            start = False
        return out

    # -- features -----------------------------------------------------------
    def features(self, text, prev=None, mem=False):
        """Typed text (+ previous reply ids, + whether a name is remembered) -> list of feature numbers."""
        words = norm_words(text[:MAXLINE])
        ids = [self.w2i.get(w, T_COPY) for w in words]
        assert all(i >= NSPECIAL for i in ids if i != T_COPY)
        f = []
        for i in ids:
            if i != T_COPY:
                f.append(F_WORD + self.word_row(i))
        seq = [0] + ids + [0]
        for a, b in zip(seq, seq[1:]):
            f.append(F_PAIR + pair_hash(a, b))
        s = " " + " ".join(words) + " "
        for j in range(len(s) - 2):
            f.append(F_TRI + tri_hash(ord(s[j]), ord(s[j + 1]), ord(s[j + 2])))
        if T_COPY in ids:
            f.append(F_OOV)
        if mem:
            f.append(F_MEM)
        if prev:
            f.append(F_PREV)
            for t in prev:
                f.append(F_HIST + (t & (NH - 1)))
        return f

    # -- samples ------------------------------------------------------------
    def rand_name(self, rng):
        if rng.random() < 0.6:
            return rng.choice(self.names)
        return "".join(rng.choice(SYL) for _ in range(rng.randint(2, 4)))

    def typo(self, text, rng):
        words = text.split()
        cand = [i for i, w in enumerate(words) if len(w) >= 4 and w.isalpha()]
        if not cand:
            return text
        i = rng.choice(cand)
        w = words[i]
        p = rng.randrange(1, len(w) - 1)
        k = rng.randrange(4)
        if k == 0:
            w = w[:p] + w[p + 1:]
        elif k == 1:
            w = w[:p] + w[p + 1] + w[p] + w[p + 2:]
        elif k == 2:
            w = w[:p] + w[p] + w[p:]
        else:
            w = w[:p] + rng.choice("abcdefghijklmnopqrstuvwxyz") + w[p + 1:]
        words[i] = w
        return " ".join(words)

    def keywords(self, text, rng):
        """The words that matter, with loose small words around them and often in another order:
        the answer has to hang on the subject, not on the shape of the sentence."""
        words = text.split()
        keep = [w for w in words if w not in EMPTY]
        if not keep:
            return text
        if len(keep) >= 4 and rng.random() < 0.15:
            del keep[rng.randrange(len(keep))]
        if len(keep) > 1 and rng.random() < 0.5:           # the end first: "the sound chip has how many voices"
            k = rng.randrange(1, len(keep))
            keep = keep[k:] + keep[:k]
        out = []
        for w in keep:
            while rng.random() < 0.42:
                out.append(rng.choice(LOOSE))
            out.append(w)
        return " ".join(out)

    def augment(self, text, rng, light=False, rephrase=True):
        """Ask it the way a real person might: other words for the same thing, words too many, words missing."""
        if rephrase:
            padded = " " + text + " "
            for phrase, alts in SYN:
                if (" " + phrase + " ") in padded and rng.random() < 0.22:
                    padded = padded.replace(" " + phrase + " ", " " + rng.choice(alts) + " ", 1)
            words = padded.split()
            if len(words) >= 5 and rng.random() < 0.10:                  # a small word missing
                cand = [i for i, w in enumerate(words) if w in STOP]
                if cand:
                    del words[rng.choice(cand)]
            if rng.random() < 0.12:                                      # a word too many
                words.insert(rng.randint(0, len(words)), rng.choice(FILLER))
            text = " ".join(words)
        first = text.split()[0] if text.split() else ""
        if first in QWORDS and rng.random() < 0.5:
            text += "?"
        if rng.random() < (0.10 if light else 0.14):
            text = rng.choice(PREFIX) + " " + text
        if rng.random() < (0.06 if light else 0.08):
            text = text + " " + rng.choice(SUFFIX)
        if not light and rng.random() < 0.18:
            text = self.typo(text, rng)
        return text[:MAXLINE]

    MIX = {"tech": (("chat", 0.30), ("fact", 0.60), ("other", 0.10)),
           "games": (("chat", 0.28), ("game", 0.46), ("list", 0.16), ("other", 0.10))}[KB]

    def sample(self, rng, clean=False, group=None):
        """One training example: (text, prev reply ids or None, mem, reply ids, intent number)."""
        r = rng.random()
        if r < 0.08 and not clean:        # sums
            a, b = rng.randrange(11), rng.randrange(11)
            fa, fb = (str(a), str(b)) if rng.random() < 0.75 else (NUMWORD[a], NUMWORD[b])
            text = rng.choice(SUM_PATS).format(a=fa, b=fb)
            rep = self.encode_reply(rng.choice(SUM_REPS).format(a=a, b=b, c=a + b))
            text = self.augment(text, rng, light=True, rephrase=False)
            return text, self._prev(rng, None), rng.random() < 0.3, rep, -1
        if r < 0.11 and not clean:        # word salad -> "I do not understand"
            n = rng.randint(3, 8)
            text = " ".join(rng.choice(self.in_words) for _ in range(n))
            return text, self._prev(rng, None), rng.random() < 0.3, rng.choice(self.fallback_ids), -2
        if group is None:
            group = rng.choices([g for g, _ in self.MIX], [w for _, w in self.MIX])[0]
        k = rng.choices(self.groups[group], self.gweights[group])[0]
        it = self.intents[k]
        pat = rng.choice(it["more"] if it.get("more") and rng.random() < 0.6 else it["pats"])
        text = rand_expand(pat, rng)
        if pat.endswith("{name}") and T_NEW in it["rep_ids"][0] and rng.random() < 0.3:
            text = text.replace("{name}", rng.choice(self.known_names))      # a name that happens to be a known word
        while "{name}" in text:
            text = text.replace("{name}", self.rand_name(rng), 1)
        if not clean:
            if group != "chat" and rng.random() < 0.20:
                text = self.keywords(text, rng)
            text = self.augment(text, rng, light=group != "chat")
            if group != "chat" and rng.random() < 0.06:
                text = self.typo(text, rng)
        mem = it["mem"] if "mem" in it else rng.random() < 0.3
        prev = self._prev(rng, it.get("after"))
        return text, prev, mem, rng.choice(it["rep_ids"]), k

    def _prev(self, rng, after):
        if after:
            return rng.choice(self.by_tag[after])
        r = rng.random()
        if r < 0.35:
            return None
        if r < 0.85:
            return rng.choice(self.untagged)
        return rng.choice(self.all_reps)


if __name__ == "__main__":
    d = Data()
    print("vocabulary", d.n_vocab, "words;", d.n_out, "can be said;", len(d.intents), "intents;", NFEAT, "features")
    print("longest reply", max(len(r) for it in d.intents for r in it["rep_ids"]), "tokens")
    print(" ".join(d.itos[:d.n_out]))
    rng = random.Random(1)
    for _ in range(12):
        t, p, m, r, k = d.sample(rng)
        print(repr(t), "| prev:", d.decode(p) if p else None, "| mem", m, "->", d.decode(r))
