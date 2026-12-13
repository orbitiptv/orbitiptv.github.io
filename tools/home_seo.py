"""Run python3 tools/home_seo.py after editing index.html or locales."""
import json, re
from pathlib import Path
from html import escape, unescape
from html.parser import HTMLParser

root = Path(__file__).resolve().parents[1]
base = 'https://orbitiptv.github.io/'
copy = {
'en': ('English','Live TV, sports, movies and series','Watch international TV, live sports, movies and series with 3 simultaneous connections. Explore the channel list and request a free 24-hour trial.'),
'sr': ('Српски','ТВ уживо, спорт, филмови и серије','Гледајте ТВ канале из целог света, спорт, филмове и серије уз 3 истовремене везе. Погледајте листу канала и затражите бесплатну пробу од 24 сата.'),
'de': ('Deutsch','Live-TV, Sport, Filme und Serien','Entdecken Sie internationale Sender, Live-Sport, Filme und Serien mit 3 gleichzeitigen Verbindungen. Jetzt Senderliste ansehen und 24 Stunden kostenlos testen.'),
'it': ('Italiano','TV in diretta, sport, film e serie','Guarda canali internazionali, sport in diretta, film e serie con 3 connessioni simultanee. Consulta la lista dei canali e richiedi una prova gratuita di 24 ore.'),
'sl': ('Slovenščina','TV v živo, šport, filmi in serije','Spremljajte mednarodne TV-programe, šport v živo, filme in serije s tremi sočasnimi povezavami. Preverite seznam programov in naročite brezplačni 24-urni preizkus.'),
'hr': ('Hrvatski','TV uživo, sport, filmovi i serije','Gledajte međunarodne TV kanale, sport uživo, filmove i serije uz tri istodobne veze. Pregledajte popis kanala i zatražite 24 sata besplatnog probnog gledanja.'),
'bs': ('Bosanski','TV uživo, sport, filmovi i serije','Uz tri istovremene konekcije pratite TV kanale iz cijelog svijeta, sport, filmove i serije. Pogledajte listu kanala i zatražite besplatnu probu od 24 sata.'),
'fr': ('Français','TV en direct, sport, films et séries','Profitez de chaînes internationales, de sport en direct, de films et de séries avec 3 connexions simultanées. Demandez votre essai gratuit de 24 heures.'),
'sq': ('Shqip','TV drejtpërdrejt, sport, filma dhe seriale','Shikoni kanale ndërkombëtare, sport, filma dhe seriale me 3 lidhje të njëkohshme. Shfletoni listën e kanaleve dhe kërkoni një provë falas për 24 orë.'),
'mk': ('Македонски','ТВ во живо, спорт, филмови и серии','Гледајте меѓународни ТВ канали, спорт, филмови и серии со 3 истовремени конекции. Прегледајте ја листата на канали и побарајте бесплатен пробен период од 24 часа.')}
urls = {k:base+('' if k=='en' else f'orbit-{k}.html') for k in copy}
alternates = '\n'.join(f'<link rel="alternate" hreflang="{k}" href="{v}">' for k,v in {**urls,'x-default':base}.items())
links = ' · '.join(f'<a href="{v}" lang="{k}" hreflang="{k}">{copy[k][0]}</a>' for k,v in urls.items())
nav = f'<div id="orbit-locales" translate="no" style="text-align:center;padding:1rem;line-height:2">{links}</div>'
source = (root/'index.html').read_text()
source = re.sub(r'<link rel="alternate" hreflang=.*?>\n?', '', source)
source = re.sub(r'<div id="orbit-locales".*?</div>', '', source)
source = source.replace('</head>',alternates+'\n</head>').replace('<footer>',nav+'<footer>')
english = json.loads((root/'site-english.json').read_text())

from urllib.parse import quote

# Month forms for 1, 3, 6, 12 and 24, followed by localized contact intents.
contacts = {
'en': ('month months months months months','Hello, I am interested in','a free 24-hour Orbit IPTV trial','a free 12-hour Lion OTT trial','Orbit IPTV reseller plans','Orbit IPTV support'),
'sr': ('месец месеца месеци месеци месеца','Здраво, занима ме','бесплатан тест Orbit IPTV на 24 сата','бесплатан тест Lion OTT на 12 сати','понуда за препродавце Orbit IPTV','подршка за Orbit IPTV'),
'hr': ('mjesec mjeseca mjeseci mjeseci mjeseca','Pozdrav, zanima me','besplatno probno gledanje Orbit IPTV-a na 24 sata','besplatno probno gledanje Lion OTT-a na 12 sati','ponuda za preprodavače Orbit IPTV-a','podrška za Orbit IPTV'),
'bs': ('mjesec mjeseca mjeseci mjeseci mjeseca','Pozdrav, zanima me','besplatni test Orbit IPTV-a na 24 sata','besplatni test Lion OTT-a na 12 sati','ponuda za preprodavače Orbit IPTV-a','podrška za Orbit IPTV'),
'sl': ('mesec mesece mesecev mesecev mesecev','Pozdravljeni, zanima me','brezplačni 24-urni preizkus Orbit IPTV','brezplačni 12-urni preizkus Lion OTT','ponudba za prodajne partnerje Orbit IPTV','podpora za Orbit IPTV'),
'de': ('Monat Monate Monate Monate Monate','Hallo, ich interessiere mich für','einen kostenlosen 24-Stunden-Test von Orbit IPTV','einen kostenlosen 12-Stunden-Test von Lion OTT','die Vertriebspartnerangebote von Orbit IPTV','den Support für Orbit IPTV'),
'it': ('mese mesi mesi mesi mesi','Buongiorno, vorrei informazioni su','una prova gratuita di Orbit IPTV di 24 ore','una prova gratuita di Lion OTT di 12 ore','come diventare rivenditore Orbit IPTV','come ricevere assistenza per Orbit IPTV'),
'fr': ('mois mois mois mois mois','Bonjour, je souhaite en savoir plus sur','l’essai gratuit de 24 heures d’Orbit IPTV','l’essai gratuit de 12 heures de Lion OTT','les offres revendeurs Orbit IPTV','l’assistance Orbit IPTV'),
'sq': ('muaj muaj muaj muaj muaj','Përshëndetje, më intereson','prova falas 24-orëshe e Orbit IPTV','prova falas 12-orëshe e Lion OTT','oferta për rishitësit e Orbit IPTV','mbështetja për Orbit IPTV'),
'mk': ('месец месеци месеци месеци месеци','Здраво, ме интересира','бесплатен пробен период од 24 часа за Orbit IPTV','бесплатен пробен период од 12 часа за Lion OTT','понудата за препродавачи на Orbit IPTV','поддршката за Orbit IPTV')}
def local_contacts(body,lang):
    forms,greeting,trial,lion,resell,support=contacts[lang]
    months=dict(zip('1 3 6 12 24'.split(), forms.split()))
    def duration(m):
        tag,n=m.groups()
        label=n+' '+months[n]
        return f'<{tag} translate="no">'+(label.upper() if tag=='small' else label)
    body=re.sub(r'<(small|td)(?: translate="no")?>(\d+) (?:MONTHS?|Months?|months?)(?=</)',duration,body)
    body=re.sub(r'<a href="https://t.me/dzekcano72"(?! translate="no")',r'\g<0> translate="no"',body)
    def link(message):
        return 'https://wa.me/38669843976?text='+quote(greeting+' '+message+'.',safe='')
    def contact(m):
        before=body[:m.start()]
        section=re.findall(r'<(?:section|dialog)[^>]* id="([^"]+)"',before)[-1]
        if section in ('pricing','lion-ott') and before.rfind('<article')>before.rfind('</article>'):
            card=before[before.rfind('<article'):]
            term=re.search(r'<small translate="no">([^<]+)',card)[1].lower()
            if lang=='de': term=term.replace('monat','Monat')
            price=re.search(r'<strong>€(\d+)\.00 EUR',card)[1]
            product='Orbit IPTV' if section=='pricing' else 'Lion OTT'
            return link(f'{product} ({term}, {price} €)')
        return link({'home':trial,'lion-ott':lion,'resellers':resell}.get(section,support))
    body=re.sub(r'https://wa.me/38669843976(?:\?[^"]*)?(?=")',contact,body)
    return body

class Translate(HTMLParser):
    def __init__(self, body, lang):
        super().__init__()
        self.lines = body.splitlines(True)
        self.edits = []
        self.skip = None
        self.words = json.loads((root/f'locales/{lang}.json').read_text())
        if lang=='sr':
            self.words.update({'of operation':'пословања','satisfied clients':'задовољних клијената','M3U Converter':'M3U конвертер','SD/HD/FHD/4K qualities':'Квалитет слике SD/HD/FHD/4K','130,000+ VOD':'130.000+ садржаја на захтев'})
            body=body.replace('≈ 1,500','≈ 1.500')
        if lang in ('hr','bs'):
            self.words['of operation']='poslovanja'
        self.feed(body)
        self.close()
        for start,end,value in reversed(self.edits):
            body = body[:start]+value+body[end:]
        self.result = body

    def translate(self, raw):
        key = ' '.join(unescape(raw).split())
        value = self.words.get(english.get(key,key))
        return raw.replace(raw.strip(),escape(value)) if value and key else raw

    def edit(self, raw, value):
        line,col = self.getpos()
        pos = sum(map(len,self.lines[:line-1]))+col
        self.edits.append((pos,pos+len(raw),value))

    def handle_starttag(self, tag, attrs):
        if self.skip: return
        if tag in ('script','style','select','code','figcaption') or dict(attrs).get('translate')=='no':
            self.skip = tag
            return
        raw = self.get_starttag_text()
        self.edit(raw,re.sub(r'((?:aria-label|alt|title|placeholder)=")([^"]*)"',lambda m:m[1]+self.translate(m[2])+'"',raw))

    def handle_endtag(self, tag):
        if tag==self.skip: self.skip=None

    def handle_data(self, data):
        if self.skip or not data.strip(): return
        line,col=self.getpos()
        raw=''.join(self.lines[line-1:])[col:].split('<',1)[0]
        self.edit(raw,self.translate(raw))

for lang,(name,title,desc) in copy.items():
    head,body=source.split('<body>')
    head=head.replace('<html lang="en">',f'<html lang="{lang}" data-home="{lang}">')
    head=head.replace('data-home="en"',f'data-home="{lang}"')
    head=head.replace('site-language.js?v=20260926-local','site-language.js?v=home-seo1')
    title='Orbit IPTV | '+title
    head=re.sub('<title>.*?</title>',f'<title>{title}</title>',head)
    head=re.sub(r'(<link rel="canonical" href=")[^"]*',lambda m:m[1]+urls[lang],head)
    for field,val in [('description',desc),('og:description',desc),('og:title',title),('og:url',urls[lang])]:
        head=re.sub(f'(<meta (?:name|property)="{field}" content=")[^"]*',lambda m:m[1]+val,head)
    body=local_contacts(body,lang)
    if lang!='en':
        head=re.sub(r'<script type="application/ld\+json">\{"@context":"https://schema.org","@type":"FAQPage".*?</script>','',head)
        body=Translate(body,lang).result
        body=body.replace(f'<option value="{lang}">',f'<option selected value="{lang}">')
    page=head+'<body>'+body
    assert page.count('hreflang=')==21 and page.count('data-home=')==1
    (root/('index.html' if lang=='en' else f'orbit-{lang}.html')).write_text(page)

path=root/'sitemap.xml'
xml=path.read_text()
xml=re.sub(r'  <url><loc>https://orbitiptv.github.io/orbit-[a-z]{2}.html</loc></url>\n','',xml)
xml=re.sub(r'(<loc>https://orbitiptv.github.io/</loc>)<lastmod>.*?</lastmod>',r'\1',xml)
path.write_text(xml.replace('</urlset>',''.join(f'  <url><loc>{url}</loc></url>\n' for url in list(urls.values())[1:])+'</urlset>'))
