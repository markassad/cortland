"""
games_data.py - Apple IIgs games, from Wikipedia's "List of Apple IIGS games"
(https://en.wikipedia.org/wiki/List_of_Apple_IIGS_games, read January 2027).

One game per line:   Title | Developer | Publisher | Year | Genre

Titles are tidied so they can be typed and printed on the IIgs text screen:
no accents, no "!" or ":" and "The" in front.  Where the list names a
studio and its people, the shorter of the two is kept.  An empty field means
the list does not say (or the credit is too long to recite).

RELEASED were published or finished; UNRELEASED were announced or started
but never came out (the list has no publisher or genre for those: the second
field is the developer or the publisher that planned it).
"""

RELEASED = """
4th and Inches|Tony Manso|Accolade|1988|sports
Aaargh|Synergistic Software|Arcadia Software|1988|arcade
L'Affaire Santa Fe|Brutal Deluxe||2025|adventure
L'Affaire Sydney|Brutal Deluxe||2025|adventure
L'Affaire Vera Cruz|Brutal Deluxe||2025|adventure
Airball|Jason Harper|MicroDeal|1989|action
Aircorgi|Asaf Saar||2026|action
Alien Mind|Rob Karr and Matt Crysdale|PBI Software|1988|action adventure
Ancient Glory|Logical Design Works|Big Red Computer Club|1993|action
Ancient Land of Ys|Designer Software|Kyodai|1989|action rpg
Antetris|Peter Jensen||1990|shooter
Apple IIgs Karate|Brutal Deluxe||2022|fighting
Arkanoid|Ryan Ridges and John Lund|Taito America|1988|arcade
Arkanoid II Revenge of Doh|Ryan Ridges and John Lund|Taito America|1989|arcade
As the Link Turns|Rogue Systems||1988|shooter
Athanor 1|Brutal Deluxe||2026|adventure
Balance of Power|Chris Crawford|Mindscape|1989|simulation
The Bard's Tale|Rebecca Heineman|Electronic Arts|1987|rpg
The Bard's Tale II The Destiny Knight|Rebecca Heineman|Electronic Arts|1988|rpg
Battle Chess|Rebecca Heineman|Interplay Productions|1989|board
La Belle Zohra|Brutal Deluxe||2024|text adventure
Beyond Zork|Brian Moriarty|Infocom|1988|text adventure
Bill Palmer|Brutal Deluxe||2021|adventure
Bille Art|Brutal Deluxe||1992|puzzle
Black Cauldron|Al Lowe|Sierra|1987|adventure
Blackjack Academy|Westwood|Micro Illusions|1988|card
Block Out|Logical Design Works|California Dreams|1989|arcade
Blockade|Brutal Deluxe||1994|puzzle
Boggled|Kenrick Mock||1992|board
Bouncing Bluster|Fantasia Entertainment||1989|action
Bouncing Bluster II|Jean-Francois Doue and Jean-Michel Vallat|Toolbox|1990|action
Bridge 6.0|Arthur Walsh and Roger Harnish|Artworx|1989|card
Bubble Ghost|ERE Informatique|Accolade|1988|action
BuGS|Jeremy Rand||2021|arcade
California Games|Designer Software|Epyx|1988|sports
Canal Meurtre|Brutal Deluxe||2022|adventure
Captain Blood|ERE Informatique|Mindscape|1989|adventure
Carte Primus|David Manthey||1989|card
Castle Arms|Tom Gooding||1992|
Catacombs|John Carmack and Tom Hall|Softdisk|1991|action adventure
Cavern Cobra|Greg Hale|PBI Software|1987|shooter
The Fidelity Chessmaster 2100|Troy Heere and Mark Manyen|Software Toolworks|1988|board
Le Cimetiere des Ocelots|Brutal Deluxe||2026|adventure
Club Backgammon|Logical Design Works|California Dreams|1988|board
Cogito|Brutal Deluxe||1993|puzzle
Columns|Kenrick Mock||1991|puzzle
Copy Killers|Brian Greenstone and Dave Triplett|Pangea Software|1989|
Cosmocade|Brian Greenstone|Pangea Software|1990|action
Cribbage King|Mark Manyen|Software Toolworks|1990|card
Cryllan Mission 2088|Vinay Pai, Vivek Pai and Vijay Pai|Victory Software|1989|rpg
Cryllan Mission 2088 The Second Scenario|Vinay Pai, Vivek Pai and Vijay Pai|Victory Software|1990|rpg
Crystal Quest|Rebecca Heineman|Cassidy and Greene|1989|action
Dark Castle|Lane Roath|Three Sixty|1989|action
Dark Designs I|John Carmack|Softdisk|1990|rpg
Dark Designs II Closing the Gate|John Carmack|Softdisk|1990|rpg
Dark Designs III Retribution|John Carmack|Softdisk|1990|rpg
Defender of the Crown|Manley and Associates|Cinemaware|1989|action strategy
Deja Vu|ICOM Simulations|Mindscape|1988|adventure
Deja Vu II Lost in Las Vegas|ICOM Simulations|Mindscape|1989|adventure
Destroyer|Michael Kosaka and Chuck Sommerville|Epyx|1987|simulation
Doom|Webifi||2026|first person shooter
Downhill Challenge|Microids|Broderbund|1989|sports
Dr Mario|Blue Adept||1992|puzzle
Dragon Wars|Rebecca Heineman|Interplay Productions|1990|rpg
Dragon's Lair|Brutal Deluxe||2022|arcade
Dragon's Lair Escape from Singe's Castle|Brutal Deluxe||2022|arcade
Dragon's Lair II Time Warp|Brutal Deluxe||2022|arcade
Dragon's Lair III The Curse of Mordread|Brutal Deluxe||2022|arcade
Dream Zone|Naughty Dog|Baudville|1988|adventure
DuelTris|Steven Chiang, Dave Seah and James Brookes|DreamWorld|1992|puzzle
Dungeon Master|Don Jordan|FTL|1989|rpg
DuoTris|Richard Wifall and James Brookes||1992|puzzle
L'Egerie|Brutal Deluxe||2022|adventure
ExplorerGS|Jason Smart||1991|rpg
F1 Race|Joel Quejada||1988|racing
Fast Break|Greg Hospelhorn and George Wong|Accolade|1989|sports
Final Assault|Infogrames|Epyx|1988|simulation
Firepower|Stephen Lepisto|MicroIllusions|1989|action
Full Metal Planete|Brainstorm Software|Infogrames|1993|turn strategy
Fun Columns|FTA|Toolbox|1991|puzzle
Futureshock 3D|Jeff Johnson|Neeka Electronics|1989|action
Futuria|Brutal Deluxe||2026|adventure
GATE|Bright Software|Toolbox and Seven Hills|1991|action adventure
Gauntlet|Atari Games|Mindscape|1988|action
GBA Championship Basketball Two on Two|Gamestar|Activision|1987|sports
Gnarly Golf|Visual Concepts|Britannica|1989|sports
Gold of the Americas|Stephen Hart, Ian Trout and Allan Bell|Strategic Studies Group|1991|turn strategy
Gold Rush|Doug and Ken MacNeill|Sierra|1989|adventure
GS Adventure|Peter Hirschberg||2021|action adventure
GS Asteroids|Peter Hirschberg||2021|arcade
GS Invaders|David Ong-Tat-Wee||1994|action
GShisen|Kelvin Sherlock||1998|board
Grackle|Brian Greenstone|Pangea Software|1989|shooter
Grand Prix Circuit|Distinctive Software|Accolade|1989|racing
Great Western Shootout|Visual Concepts|Britannica|1989|action
Hacker II The Doomsday Papers|Steve Cartwright|Activision|1987|real strategy
Halls of Montezuma|Roger Keating and Ian Trout|Strategic Studies Group|1990|turn strategy
HardBall|Distinctive Software|Accolade|1987|sports
Hostage|Infogrames|Mindscape|1990|action strategy
Hover Blade|Shiraz Akmal and Eric Boden|MCX|1991|action
Hunt for Red October|John Brooks, Todd Daugherty and Alex Villagran|Software Toolworks|1989|simulation
The Immortal|Sandcastle|Electronic Arts|1990|action rpg
Impossible Mission 2|Novotrade|Epyx|1989|action
Jack Nicklaus' Greatest 18 Holes of Major Championship Golf|Tony Manso|Accolade|1989|sports
Jigsaw|Huibert Aalbers and Javier Rullan Ruano|Britannica Software|1988|puzzle
John Elway's Quarterback|Shadowmasters Design|Melbourne House|1989|sports
KABOOM|Ninjaforce||2015|action
Kaleidokubes|Bob and Betsy Couch|Artworx|1989|puzzle
Keef the Thief|Naughty Dog|Electronic Arts|1989|rpg
King of Chicago|Doug Sharp|Cinemaware|1989|action strategy
King's Quest|Roberta Williams|Sierra|1987|adventure
King's Quest II Romancing the Throne|Roberta Williams|Sierra|1988|adventure
King's Quest III To Heir Is Human|Roberta Williams|Sierra|1988|adventure
King's Quest IV The Perils of Rosella|Roberta Williams|Sierra|1989|adventure
LaserForce|European Software Partner|Britannica|1989|action
The Last Ninja|System 3|Activision|1988|action adventure
Legend of the Star Axe|Heads on the Hills Software|Softdisk|1990|shooter
Leisure Suit Larry in the Land of the Lounge Lizards|Al Lowe|Sierra|1987|adventure
Lemmings|Brutal Deluxe||1996|puzzle
LetterSlide|Kenrick Mock||1992|board
Life and Death|Mark Manyen and Jacob P. Smith|Software Toolworks|1989|simulation
Lode Runner|Brutal Deluxe||2025|puzzle platform
The Lost Treasures of Infocom|Mike Howard and John Wrenholt|Big Red Computer Club|1993|text adventure
The Lost Tribe|Steve Vance, Frank Andrews and Todd Harris|Lawrence Productions|1992|adventure
Mad Match|Paul Gauthier|Baudville|1989|board
Mancala|Logical Design Works|California Dreams|1988|board
Manhunter New York|Dave, Barry and Dee Dee Murray|Sierra|1988|adventure
Marble Madness|Will Harvey|Electronic Arts|1988|arcade
Mazer II|Farfetch Software|Big Red Computer Club|1992|action rpg
Mean 18|Mark Lesser and Micro Smiths|Accolade|1987|sports
Mighty Marvel Vs the Forces of EVIL|Winchell Chung|ISM|1988|rpg
Milestones 2000|Ken Franklin||1990|card
Mini Putt|Ross Salas|Accolade|1988|sports
Missile Command GS|Jawaid Bazyar||2026|arcade
Mixed Up Mother Goose|Roberta Williams|Sierra|1988|adventure
Monte Carlo|Richard Seaborne and Jeff Lefferts|PBI Software|1987|gambling
MontezumaGS|Riad Megueddem||2026|action adventure
Ms Pac Man GS|Jawaid Bazyar||2026|arcade
Balloon Fight|Lucas Scharenbroich||2025|nintendo
Contra|Lucas Scharenbroich||2026|nintendo
Donkey Kong|Lucas Scharenbroich||2025|nintendo
Duck Hunt|Lucas Scharenbroich||2026|nintendo
Excite Bike|Lucas Scharenbroich||2025|nintendo
Ghosts 'n Goblins|Michele Di Paola||2026|nintendo
Ice Climber|Lucas Scharenbroich||2025|nintendo
Legend of Zelda|Lucas Scharenbroich||2026|nintendo
Lights Out|Lucas Scharenbroich||2025|nintendo
Mario Bros|Lucas Scharenbroich||2026|nintendo
Super Mario Bros|Lucas Scharenbroich||2023|nintendo
Wumpus|Lucas Scharenbroich||2025|nintendo
Neuromancer|Rebecca Heineman|Interplay Productions|1989|adventure
Night Driver|Ian Schmidt||2021|arcade
Omega|Micro Magic|Origin|1990|simulation
One Arm Battle|Ken Franklin||1990|gambling
Operation Lambda|Bret Victor||1996|puzzle
Orbizone|Brian Greenstone and Dave Triplett|Pangea Software|1989|action
Orphee|Brutal Deluxe||2026|adventure
Out of This World|Rebecca Heineman|Interplay Productions|1992|action adventure
Pac Man GS|Jawaid Bazyar||2026|arcade
Panzer Battles|Roger Keating, Danny Stevens and Ian Trout|Strategic Studies Group|1991|turn strategy
Paperboy|Atari Games|Mindscape|1988|action
Les Passagers du Vent|Brutal Deluxe||2021|adventure
Les Passagers du Vent II|Brutal Deluxe||2022|adventure
Pente|Kenrick Mock||1993|puzzle
Pick 'n Pile|Atreid Concept|Procyon|1992|puzzle
Pipe Dream|Visual Concepts|Lucasfilm Games|1990|puzzle
Pirates|Ed Magnin|Microprose|1988|action strategy
Pitfall GS|Dagen Brock||2026|action adventure
Plunder|Ken Franklin||1990|board
Plotting|Once Product||1991|arcade
Police Quest|Jim Walls|Sierra|1987|adventure
Puyo Puyo|Bret Victor||1995|puzzle
Qix|Ryan Ridges and John Lund|Taito America|1990|arcade
Quadronome|Brian Greenstone and Dave Triplett|Pangea Software|1989|action
Quest for the Hoard|Ken Burtch||1991|puzzle
Quest for the Hoard II Treasures from Heaven|Ken Burtch||1993|puzzle
Questmaster I|Sean Barger|Miles Computing|1990|adventure
Questron II|Westwood|Strategic Simulations|1988|rpg
Rastan|John Brooks|Taito America|1990|arcade
Reach for the Stars|Roger Keating and Ian Trout|Strategic Studies Group|1988|turn strategy
Rescue Rover|Rebecca Heineman and Adrian Carmack|Softdisk|1993|puzzle
Le Retour du Dr Genius|Brutal Deluxe||2024|adventure
Revolution 76|Edward and Patricia Bever|Britannica Software|1989|turn strategy
Roadwar 2000|Westwood|Strategic Simulations|1987|turn strategy
Rocket Ranger|Ed Magnin|Cinemaware|1989|action adventure
Sea Strike|Richard Seaborne and Jeff Lefferts|PBI Software|1987|shooter
Le Secret d'Anubis|Brutal Deluxe||2025|adventure
The Secrets of Bharas|Vinay Pai, Vivek Pai and Vijay Pai|Victory Software|1991|rpg
Sensei|Miami Software||1991|fighting
Senseless Violence 1 Survival of the Fetus|Brian Greenstone and Dave Triplett|Pangea Software|1989|action
Senseless Violence 2 You Use, You Die|Brian Greenstone and Gene Koh|Pangea Software|1990|action
Serve and Volley|Jeffrey Sigler|Accolade|1988|sports
Shadowgate|ICOM Simulations|Mindscape|1988|adventure
Shanghai|Manley and Associates|Activision|1987|board
Shanghai II Dragon's Eye|John Wrenholt and Steve Luellman|Big Red Computer Club|1993|board
Silent Service|Ed Magnin|Microprose|1987|simulation
Silpheed|Game Arts|Sierra|1989|action
Sinbad and the Throne of the Falcon|Jim Simmons and Andrew Caldwell|Cinemaware|1990|action adventure
Sinistar|Uraniumgun||2026|arcade
Skate or Die|David Bunch, Michael Kosaka and Michelle Shelfer|Electronic Arts|1988|
Solarian|David Tolson||1992|shooter
Solitaire and Cribbage||Computrek Software|1990|card
Solitaire Royale|Jake Hoelter, Jody Sather and Brad Fregger|Spectrum Holobyte|1990|card
Son of Star Axe|Jay Jennings and Jerry Jones|Softdisk|1992|shooter
Space Ace|David Foster and Simon Douglas|Ready Soft|1990|arcade
Space Ace II Borf's Revenge|Brutal Deluxe||2022|arcade
Space Cluster|Miami Software||1990|shooter
Space Quest I The Sarien Encounter|Scott Murphy and Mark Crowe|Sierra|1987|adventure
Space Quest II Vohaul's Revenge|Scott Murphy and Mark Crowe|Sierra|1988|adventure
Space Shark|Miami Software|Toolbox|1990|shooter
Spacefox|Bright Software|Toolbox and Seven Hills|1992|action
Spirit of Excalibur|Synergistic Software|Virgin Mastertronic|1991|rpg
Spy Hunter|Shane Richards||1993|action
Stalactites|Rebecca Heineman|Software Gremlins|1994|action
Star Saga One Beyond the Boundary||Master Play|1988|rpg
Star Saga Two The Clathran Menace||Master Play|1988|rpg
Star Trek Classic|Joe Jaworski||1991|real strategy
Street Sports Soccer|Designer Software|Epyx|1988|sports
Strip Poker II|Roger Harnish|Artworx|1987|gambling
Sub Battle Simulator|Rob Brannon and Kelly Fergason|Epyx|1987|simulation
SubVersion|Al Griest and Jason Harper|Point of View Computing|1992|turn strategy
Superstar Ice Hockey|DesignStar Consultants|Mindscape|1988|sports
Tarot|Francois Uhrich and Jean-Francois Sauvage|Toolbox|1990|card
Task Force|Visual Concepts|Britannica|1990|action
Tass Times in Tonetown|Rebecca Heineman|Activision|1986|adventure
Test Drive II The Duel|Distinctive Software|Accolade|1989|racing
Tetris|Roland Gustafsson, Sean Barger and Dan Geisler|Spectrum Holobyte|1988|puzzle
Tetrotrix|Pierre Abel||1990|puzzle
Time Pilot|Stefan Wessels||2024|action
Thexder|Game Arts|Sierra|1987|action
The Third Courier|Manley and Associates|Accolade|1989|adventure
The Three Stooges|Ed Magnin|Cinemaware|1990|action adventure
The Tinies|Brutal Deluxe||1994|puzzle
Tomahawk|John Brooks|Datasoft|1988|flight
Tout a Disparu|Brutal Deluxe||2023|text adventure
Tower of Myraglen|Richard Seaborne and Jeff Lefferts|PBI Software|1987|action rpg
Transylvania III|Antonio Antiochia and Veronika Slintak|Polarware|1990|adventure
Triango|Logical Design Works|California Dreams|1988|board
Tunnels of Armageddon|Logical Design Works|California Dreams|1990|action
Ultima I The First Age of Darkness|Rebecca Heineman|Vitesse|1992|rpg
Ultima VI The False Prophet|Chris Sheperd||2026|rpg
Uninvited|ICOM Simulations|Mindscape|1988|adventure
Utopia|Brutal Deluxe||2026|adventure
Vegas Craps|Logical Design Works|California Dreams|1988|gambling
Vegas Gambler|Logical Design Works|California Dreams|1988|gambling
VIAD|Kenrick Mock and James Brookes||1992|puzzle
War in Middle Earth|Synergistic Software|Melbourne House|1989|real strategy
Warlock|ERE Informatique|Three Sixty|1988|action
Wheel of Fortune|Edward Rambeau||1988|puzzle
Where in the World is Carmen Sandiego|Loring Vogel|Broderbund|1989|educational
Where in the USA is Carmen Sandiego|Sculptured Software|Broderbund|1990|educational
Windwalker|Greg Malone|Origin|1990|rpg
Winter Games|Westwood|Epyx|1987|sports
Wolfenstein 3D|Rebecca Heineman, Eric Shepherd and NinjaForce|Logicware|1998|first person shooter
World Games|Westwood|Epyx|1987|sports
World Tour Golf|John Selhorst|Electronic Arts|1987|sports
Xenocide|Pangea Software|Micro Revelations|1989|action
Zany Golf|Sandcastle|Electronic Arts|1988|sports
Zappa Roidz|Ideas From the Deep|Softdisk|1989|shooter
"""

UNRELEASED = """
1942|Brutal Deluxe|1998
3D Helicopter Simulator|Sierra|1988
Attack of the PETSCII Robots|The 8 Bit Guy|2021
Barbarian|Melbourne House|1988
The Bard's Tale III Thief of Fate|Interplay Productions|1990
Blue Angels|Accolade|1989
Blue Helmet|FTA|1992
Bouncin' Ferno|FTA|1991
Bubble Bobble|Taito America|1988
Catacomb Abyss 3D|Softdisk|1993
Clue Master Detective|Mastertronic|1989
Colonel's Bequest|Sierra|1989
Conspiracy The Deadlock Files|Accolade|1989
Defender of the World|David Ong Tat-Wee|1993
Deluxe Tetris|Jah Software|1991
Diamonds|Richard Bennett, Sean Craig and Alex Lee|1996
Don't Go Alone|Accolade|1989
Double Dragon II|Mastertronic|1989
Faery Tale Adventure|MicroIllusions|1988
Final Destination|Pangea Software|1990
Flintstones|MicroIllusions|1989
Flashback|Eric Donadieu|2026
Greg Norman's Ultimate Golf|Mastertronic|1989
Hardball II|Accolade|1989
Heat Wave|Accolade|1989
Ishido|Epyx|1989
It Came from the Desert|Cinemaware|1989
Jigsaw Deluxe|Britannica Software|1989
Leisure Suit Larry Goes Looking for Love|Sierra|1988
Lords of the Rising Sun|Cinemaware|1989
Magic Johnson's Basketball|Melbourne House|1989
Manhunter San Francisco|Sierra|1989
Le Manor de Mortville|Second Sight Software|1989
Miami Vice|Intracorp|1989
Mindshadow|Interplay Productions|1993
Mini Prix|FTA|1990
Monopoly|Mastertronic|1989
Oil Landers|FTA|1992
Opale|Brutal Deluxe|1993
Operation Wolf|Taito America|1989
Passengers on the Wind|Infogrames|1988
Pinball Wizard|Accolade|1988
Police Quest II The Vengeance|Sierra|1988
Pool of Radiance|Strategic Simulations|1989
Project Neptune|Epyx|1989
Purple Saturn Day|Epyx|1989
Puzznic|Taito America|1990
Ragnarok|DreamWorld|
Renegade|Taito America|1988
Return to Castle Wolfenstein|Martin Hill|1992
Rick Dangerous|Jason Anderson|2019
Runaway Robots|PBI Software|1988
SDI|Cinemaware|1988
Scooby Doo|MicroIllusions|1990
Sherlock The Riddle of the Crown Jewels|Infocom|1988
Shufflepuck Cafe|Broderbund|1990
SimCity|Rebecca Heineman|1994
Space Harrier|FTA|1989
Space Quest III The Pirates of Pestulon|Sierra|1988
Star Command|Joseph Lee|1993
Star Wizard|Antic's|1989
Sword of Sodan|Discovery Software|1989
Teenage Queen|Infogrames|1990
TimeLord|DreamWorld|1992
Ultima V|Origin|1988
UMS 2 Nations at War|Microplay|1990
Vindicators|Atari Games|1989
Wings of Fury|Broderbund|
Wonder Bulla in Terrific Land|FTA|
"""

# how a genre is said:  "X is a ... from 1988"
GENRE = {
    "": "game", "sports": "sports game", "arcade": "arcade game", "adventure": "adventure game", "action": "action game",
    "action adventure": "action adventure game", "action rpg": "action role playing game", "rpg": "role playing game",
    "shooter": "shooting game", "fighting": "fighting game", "simulation": "simulation game", "board": "board game",
    "text adventure": "text adventure", "puzzle": "puzzle game", "card": "card game", "racing": "racing game",
    "turn strategy": "turn based strategy game", "real strategy": "real time strategy game",
    "action strategy": "action and strategy game", "first person shooter": "first person shooter",
    "gambling": "gambling game", "nintendo": "port of a Nintendo game", "puzzle platform": "puzzle and platform game",
    "flight": "flight simulator", "educational": "educational game",
}


def released():
    out = []
    for line in RELEASED.strip().splitlines():
        t, dev, pub, year, genre = line.split("|")
        out.append(dict(title=t, dev=dev, pub=pub, year=year, genre=genre, kind=GENRE[genre]))
    return out


def unreleased():
    out = []
    for line in UNRELEASED.strip().splitlines():
        t, dev, year = line.split("|")
        out.append(dict(title=t, dev=dev, year=year))
    return out


if __name__ == "__main__":
    r, u = released(), unreleased()
    print(len(r), "released,", len(u), "unreleased")
    titles = [g["title"] for g in r + u]
    assert len(set(titles)) == len(titles), [t for t in titles if titles.count(t) > 1]
