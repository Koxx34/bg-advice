"""Import local de fiches BGG par identifiants."""
import json, os, sys, time
from pathlib import Path
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

translations = dict(zip(
    'Tile Placement|Open Drafting|Closed Drafting|Deck, Bag, and Pool Building|Worker Placement|Dice Rolling|Cooperative Game|Set Collection|Pattern Building|Animals|Bluffing|Deduction|Party Game|Card Game|Abstract Strategy|Area Majority / Influence|Push Your Luck|Racing|Economic|Fighting|Adventure|Space Exploration|Simultaneous Action Selection|Trading'.split('|'),
    'tuiles draft draft deckbuilding ouvriers dés coopération collection placement nature bluff déduction ambiance cartes abstrait territoire risque course gestion conflit aventure espace simultané échanges'.split()))

def parse(xml):
    root = ET.fromstring(xml)
    for item in root.findall('item'):
        if item.get('type') != 'boardgame':
            continue
        name = item.find("name[@type='primary']").get('value')
        numbers = [int(item.find(k).get('value')) for k in
                   ('minplayers','maxplayers','playingtime','minage')]
        if min(numbers[:3]) < 1:
            print('Données incomplètes', name)
            continue
        tags = [x.get('value') for x in item.findall('link')
                if x.get('type') in ('boardgamemechanic','boardgamecategory')]
        yield [name,*numbers,','.join(dict.fromkeys(translations.get(t,t.replace(',',' /')) for t in tags)) or 'divers',int(item.get('id'))]

if __name__ == '__main__':
    token = os.getenv('BGG_TOKEN')
    if not token or len(sys.argv)<2:
        sys.exit('Définir BGG_TOKEN puis lancer python bgg.py 230802 822')
    ids = list(dict.fromkeys(str(int(i)) for i in sys.argv[1:]))
    games = []
    for i in range(0,len(ids),20):
        if i:
            time.sleep(6)
        url = 'https://boardgamegeek.com/xmlapi2/thing?id='+','.join(ids[i:i+20])
        with urlopen(Request(url,headers={'Authorization':'Bearer '+token}),timeout=35) as res:
            if res.status != 200:
                sys.exit('Réessayer plus tard')
            games.extend(parse(res.read()))
    if not games:
        sys.exit('Aucune fiche importable')
    Path('catalogue.json').write_text(json.dumps({'games':games},ensure_ascii=False),encoding='utf8')
    print(len(games),'fiches dans catalogue.json')
