# Changelog

## 2.13.0

**Vandaag laat zien welke bonnen nog nergens zijn doorberekend.** Is een klus
afgerond en staat er een bon bij die op geen rekening staat, dan zie je onder
Te doen "Bonnen afhandelen" met het bedrag. Zo blijft er geen geld liggen.

**Per bon kies je wat ermee gebeurt.** Bij een afgeronde klus staat onder elke
open bon de knop Afhandelen:

- **Op rekening zetten** opent een nieuwe rekening met die bon er al op.
- **Al doorberekend** is voor een bon die je zelf al hebt meegerekend, bijvoorbeeld
  in één regel "Materiaalkosten".
- **Niet doorberekenen** is voor een bon die voor jezelf is.

Vergist? Met **Weer open zetten** staat de bon weer open. Een bon die al
doorberekend is, staat niet meer in het bonnenmenu van een nieuwe rekening,
zodat hij niet dubbel wordt gerekend.

## 2.12.0

**Mailen is veiliger.** De app controleert nu of de mailserver echt is wie hij
zegt. Daarvoor kon iemand op het netwerk zich als je mailserver voordoen en je
mailwachtwoord meelezen. Lukt die controle niet, dan gaat de mail niet weg en
zegt de app waarom.

**Poort 465 werkt.** Sommige mailproviders bieden alleen die. Tot nu toe werkte
alleen 587.

**Een bon van Bauhaus met meer stuks wordt goed gelezen.** Als de scan het
aantal ("5 *") niet goed opving, kwam er 1 × € 45,00 te staan in plaats van
5 × € 9,00. Nu rekent de lezer het aantal uit de stukprijs.

**De Home Assistant-versie is weg.** De app draait alleen nog op de Pi met
docker compose. Alles wat bij de zijbalk van Home Assistant hoorde is eruit.
Voor jou verandert er niets, behalve dat wachtwoord wijzigen altijd je huidige
wachtwoord vraagt. Kwijt? Dan `wachtwoord-herstellen` op de Pi.

**De handleiding staat in GEBRUIK.md**, naast DOCKER.md, zonder de stukken over
Home Assistant. Een paar dingen klopten niet meer en zijn rechtgezet: de knop
"Meesturen" bij een bon bestaat niet meer, en de bonnenlezer wacht standaard
90 seconden, niet 30.

## 2.11.3

**Personeelskorting wordt ook op een vaag gedrukte bon gevonden.** Op een
Karwei-bon las de lezer "15,00€ Korting personeei" in plaats van "15,00%
Korting personeel", en dan vond hij de korting niet. Nu wel: het percentage
telt als het precies uitkomt op de korting die op de bon staat. Dezelfde soort
leesfouten (een i voor een l, een n voor een m) worden nu ook opgevangen bij
de korting, de nettoprijs, de aanbieding en het totaal.

**Personeelskorting kun je altijd zelf invullen.** Vindt de lezer hem niet,
dan staat er een knop "+ Personeelskorting". Die zit nu ook bij een bon die je
zelf bij een klus invoert. Een minregel is niet meer nodig; de melding raadt
dat ook niet meer aan.

**Geen centverschil meer na personeelskorting.** Bij 12 zakken van € 10,19
met 15% eraf kwam de bon op € 103,92 uit, terwijl je € 103,94 betaalde. Nu
klopt het bedrag op de cent.

## 2.11.2

**Contant betekent niet meer automatisch "voldaan".** Kies je bij een rekening
Contant, dan staat er op de betaalstrook nu "Deze rekening wordt contant
afgerekend", met het bedrag dat nog betaald moet worden en de datum als je die
erbij hebt gezet. Pas als je de betaling boekt of de rekening op Betaald zet,
staat er "Contant voldaan". Een oude contante rekening waar nooit een betaling
bij geboekt is, laat bij opnieuw tekenen dus het bedrag zien; zet hem op Betaald
als het geld binnen is.

## 2.11.1

**De PDF met bonnen is weer goed te lezen op een telefoon.** Een foto van een
bon werd een reusachtige pagina, waardoor je telefoon de rekening ervoor
piepklein liet zien; het leek alsof de hele rekening op één pagina stond. Nu
staat elke bon op een eigen A4, net zo groot als de rekening. De PDF is ook
veel kleiner geworden, wat handig is voor WhatsApp.

## 2.11.0

**Een bijnaam voor materialen.** Staat er op een gescande bon een naam waar
niemand iets van snapt, dan geef je dat materiaal bij de bon een bijnaam. Op
de rekening staat het dan als "(bijnaam) echte naam", bijvoorbeeld "(witte kit
badkamer) KIT MS POLY WT 290ML". Dat kan bij Scan als bon, bij een bon bij een
klus en bij het bewerken van een bon. Staat de bon al op een rekening, dan kun
je de bijnaam nog steeds geven of wijzigen: een conceptrekening gaat mee, een
rekening met een nummer blijft zoals de klant hem kreeg. Heb je de tekst op de
rekening zelf aangepast, dan blijft jouw tekst staan.

Let op: een materiaal van minder dan € 20 gaat op de rekening in de post klein
materiaal, en dan zie je de bijnaam niet. Kies bij die regel "Altijd een eigen
regel" als hij wel los moet.

## 2.10.0

**Klein materiaal als één post.** Regels van een bon die minder dan € 20 kosten,
komen op de rekening samen als "Klein-, bevestigings- en montagemateriaal
(posten onder 20 euro)". Het gaat om het bedrag van de hele regel: veertig
balken van € 5 blijven gewoon een eigen regel. Pas vanaf twee regels wordt het
een post; één los ding houdt zijn eigen naam. In de app zie je de regels nog
los, met erbij welke samengaan, en per regel kun je kiezen voor altijd een
eigen regel of altijd bij het klein materiaal. De grens stel je in bij
Instellingen; 0 zet het uit. Zelf getypte materiaalregels blijven altijd los.

**Geen vervaldatum meer tenzij je hem aanzet.** Een nieuwe rekening, ook een
uit een offerte of een aanbetaling, heeft het vinkje voor de vervaldatum
standaard uit.

**Bij "Overmaken naar" staat de naam van de rekening bovenaan,** met het
rekeningnummer eronder.

**Keuzelijsten zijn even hoog als de velden ernaast.** In Safari stonden
Betaalmethode, Bestaande klant en Soort lager dan de rest.

## 2.9.0

**Tot drie rekeningnummers op de betaalstrook.** In Instellingen kun je naast
je eigen rekening nog twee rekeningnummers invullen, elk met een eigen naam.
Op een rekening vul je dan in hoeveel er naar rekening 2 en 3 moet; de rest
gaat vanzelf naar rekening 1, zodat het altijd optelt tot het totaal. Op de
strook staat per rekeningnummer het bedrag, met het totaal in het oranje vak
en het rekeningnummer erbij om te vermelden.

Heb je maar één rekeningnummer, of verdeel je niets, dan blijft alles zoals
het was. Is er al een deel betaald, dan staat op de strook alleen nog wat er
openstaat, op rekening 1: de app weet niet op welk nummer het geld binnenkwam.

## 2.8.5

**Materialen staan los van elkaar.** Bij het bewerken van een bon liepen de
materialen op een telefoon in elkaar over. Nu staat er tussen elk materiaal
een streep en wat ruimte, zoals al bij Scan als bon.

## 2.8.4

**Een factuur kleurt niet meer helemaal oranje.** Stond er in de uitvoering
onder een factuurregel een getal als '(1.50)', dan zag de lezer dat als een
los bedrag en markeerde hij alle regels om na te kijken. Bij een factuurregel
is aantal maal prijs al nagerekend, dus die controle slaat hij daar over.

## 2.8.3

**Een factuur van een webshop wordt nu ook gelezen.** De lezer kende alleen
kassabonnen. Op een factuur met een tabel (omschrijving, artikelcode, aantal,
btw, stukprijs, korting, subtotaal) haalt hij nu elke regel eruit, met de maat
of uitvoering eronder achter de omschrijving. Regels van € 0,00, zoals
verzending, laat hij weg. Ook nieuw: bedragen boven de duizend euro
('1.119,95' werd 119,95), 'Totaal incl. BTW' als totaal, een datum die over
twee regels staat, de verkoper als naam met 'bv.' erachter, en
bankoverschrijving of iDEAL als betaalwijze.

## 2.8.2

**Personeelskorting als eigen veld bij Scan als bon.** Vindt de lezer
personeelskorting op de bon, dan staat onder de materialen het veld
Personeelskorting met het percentage, bijvoorbeeld 15. Je kunt het aanpassen
of leeg maken; het totaal rekent meteen mee. De materialen houden in het
formulier de prijzen van de bon, en bij bewaren gaat de korting van elk
materiaal af. Zonder personeelskorting op de bon staat het veld er niet.

**Uploaden op Scans.** Met de knop Uploaden zet je een PDF of foto van je
computer of telefoon in de inbox, zonder de opdracht op de iPhone. Daarna gaat
het net zo: de bon wordt vanzelf gelezen. Een lege inbox zegt nu wat er
gebeurt: ingescande bonnen belanden hier en worden automatisch uitgelezen.

## 2.8.1

**Personeelskorting zit in de prijs van elk product.** Staat er een korting
als percentage op de bon, zoals 15% personeelskorting, dan vult Scan als bon
elk materiaal in met die korting eraf. De materialen tellen samen op tot wat
je betaald hebt, dus ook het bedrag bij de klus klopt meteen. Een cent
verschil door het afronden komt op het duurste product van één stuk.

**De bonnenlezer leest Karwei-aanbiedingen beter.**

- Een bon met een aanbieding en daarna "Bedrag korting" telde die korting
  dubbel. Daardoor kwam de controle niet uit en zag je de personeelskorting
  niet. Die korting zit al in de nettoprijs; nu ziet de lezer dat.
- Leest de OCR op de nettoprijsregel een cijfer verkeerd ("10,56" in plaats
  van "10,58" bij twee keer 5,29), dan wint nu de prijs die de regel erboven
  bevestigt.

## 2.8.0

**Elke nacht een back-up**, en een tweede kopie op je Mac.

- `backup.py` pakt de administratie in terwijl de app gewoon doordraait. De
  laatste 14 blijven op de Pi staan, alleen voor jou leesbaar. Een kapotte
  database levert geen back-up op die er goed uitziet, maar een foutmelding.
- De Mac haalt de back-ups elke dag op en bewaart ze 60 dagen, zodat een
  kapotte schijf in de Pi niet alles meeneemt.

**Vandaag stelt een herinnering voor.** Bij een rekening die te laat is staat
nu Herinnering sturen, die meteen naar het controlescherm gaat. Na een
herinnering zie je een week lang wanneer je hem stuurde in plaats van de vraag.

**Tekstknoppen op één lijn.** Verwijderen op de klant- en kluspagina, Weer als
aanvraag en Bewerken bij een gewerkte dag stonden een stukje ingesprongen ten
opzichte van de tekst erboven.

## 2.7.1

**Marges en witruimte rechtgezet**, vooral op de telefoon.

- Een regel op een rekening of offerte openklikken: "Nieuwe regel", het
  bedrag en het kruisje staan niet meer tegen de rand van het witte vlak.
- Bij een nieuwe klant op een rekening of offerte zit er weer ruimte tussen
  Klantnaam, Adres en E-mailadres.
- Geen rand meer om een rand bij de knoppen onderaan: nieuwe rekening,
  nieuwe offerte, klanten importeren, mailen en Klus starten.
- Betalingen: een bedrag breekt niet meer af na het euroteken.
- Aanbetaling: de uitleg onder het percentage plakt niet meer tegen het
  volgende veld, en de velden zien eruit als op de andere formulieren.
- Klantpagina: Betaald, Betalingen en PDF passen weer op één regel.
- Klussen: op een heel smal scherm schuift het bedrag in het overzicht naar
  de volgende regel in plaats van tegen de rand.
- Een foto groot bekijken: met Tab ga je nu ook in Safari langs Sluiten,
  Vorige en Volgende. Safari sloeg die knoppen over.

## 2.7.0

**Materialen bepalen nu de prijs van een bon**, en zijn achteraf te wijzigen.

- Heeft een bon materialen, dan is het totaal de som daarvan: aantal maal
  prijs, bij elkaar opgeteld. Haal je een materiaal weg of zet je er een bij,
  dan verandert het totaal mee. Een bon zonder materialen houdt het bedrag dat
  je zelf intypt.
- Tellen de materialen op tot iets anders dan het totaal op de bon, dan zie
  je een oranje waarschuwing. Vaak zit er korting op de bon: zet die erbij
  als materiaal met een min-prijs.
- Bonnen die je al had zijn bij deze update meteen herrekend. Een bon die al
  op een rekening staat is niet aangeraakt.
- Materialen pas je aan met **Bewerken** bij de bon: omschrijving, aantal en
  prijs staan dan in het formulier.
- Staat een bon op een rekening, dan liggen de materialen vast, net als een
  gewerkte dag. De rekening is ermee gemaakt; haal de bon daar eerst af.
- De vakjes voor een nieuw materiaal staan niet meer standaard open. Tik op
  **+ Materiaal** en bewaar met **Bewaren**.
- **Taken** ziet er nu uit als de andere kaarten: een **+ Taak**-knop
  rechtsboven en een dun lijntje tussen de taken.

## 2.6.0

**Sturen**, **betalen** en **bonnen met materialen** zijn duidelijker.

- Op een rekening staat nu **Sturen**. Je kiest daar: per mail (zoals altijd,
  de app verstuurt hem) of via WhatsApp. Voor WhatsApp download je één PDF,
  met of zonder de bonnen erachter. Een concept krijgt daarbij zijn nummer en
  staat daarna op verzonden. Een bon die als HEIC-foto is bewaard kan niet in
  de PDF; dat staat er dan bij.
- Als betaalmethode kun je nu ook **Tikkie** kiezen, naast bank en contant.
  Op de PDF staat dan dat de klant een Tikkie-betaalverzoek krijgt, zonder
  IBAN. Is hij betaald, dan staat er "Voldaan via Tikkie".
- Bij een betaling kies je **hoe** hij binnenkwam: contant, bank of Tikkie.
  Betaalt een klant een deel contant en de rest met Tikkie, kies dan Tikkie op
  de rekening en boek het contante deel onder Betalingen. Op de PDF staat
  bijvoorbeeld "€ 50,00 contant" bij al betaald.
- Een **bon met materialen** komt nu als losse regels op de rekening: elk
  materiaal op een eigen regel met aantal en prijs, zonder de naam en het
  totaal van de bon. Een bon zonder materialen blijft één regel, zoals eerst.

## 2.5.0

Bij een **aanvraag** kies je nu uit een keuzelijst hoe het ervoor staat, in
plaats van losse vinkjes.

- De keuzes zijn: Aanvraag, Intake gepland, Intake geweest, Offerte gestuurd,
  Akkoord van klant, Materiaal besteld en Ingepland. Het is geen vaste volgorde:
  je kiest gewoon wat nu klopt. Een offerte hoeft niet, en iets kan ingepland
  staan voordat het besteld is. Een nieuwe aanvraag begint op Aanvraag.
- Kiezen slaat meteen op. Onder de lijst zie je wanneer je hem voor het laatst
  hebt bijgewerkt.
- In het overzicht van de klussen staat de stand als label bij de aanvraag.
- **Klus starten** blijft een eigen knop eronder.
- Aanvragen waarbij je de intake al had afgevinkt of een offerte had gemaakt,
  staan na de update meteen goed.

## 2.4.0

Het scherm **Scan als bon** is rustiger geworden.

- **Drie kaarten in plaats van één lange lijst**: de klus, wat er op de bon
  staat, en de materialen. Op een telefoon scheelt dat veel scrollen door een
  rij losse velden.
- **Velden laten met een kleur zien hoe het ervoor staat.** Een dunne groene
  rand betekent: dit heeft de app van de bon gelezen en het klopt. Oranje
  betekent: kijk dit even na. De regels tekst onder de velden zijn verdwenen;
  de reden staat nu als tekstballon op het veld zelf, en een schermlezer leest
  hem ook voor.
- Tussen de materialen staat een lijntje, zodat je ziet waar de ene regel
  ophoudt. Tussen de gewone velden staat dat lijntje juist niet meer.
- In de Scans-inbox staat voortaan kort **"Bon gelezen"** in plaats van een
  hele zin.

## 2.3.3

**Een bon die ondersteboven gescand is wordt nu ook gelezen.** Dat ging eerst
mis: de app kon de tekst wel lezen, maar las de bon van onder naar boven en
vond de artikelen dus niet.

- De app probeert nu allebei de richtingen en houdt de beste. Dat kost niets:
  het lezen zelf duurt geen honderdste seconde.
- Bij zo'n omgekeerde bon kloppen de bedragen, het totaal, de datum en de
  betaalwijze. De omschrijvingen van de artikelen zijn vaak rommelig — die
  staan op de scan letterlijk achterstevoren — dus die kijk je even na. Ze
  worden als onzeker gemarkeerd.

## 2.3.2

**Een grote scan werd ten onrechte als onleesbaar afgewezen.** Een scan van je
telefoon is al gauw twee megabyte, en het uitpakken daarvan duurde op de
Raspberry Pi net te lang — de app gaf het op en meldde dat de bon niet te lezen
was, terwijl er niets mis mee was.

- Het plaatje wordt nu uit de scan gehaald zonder het om te zetten. Dat scheelt
  op de Pi 22 seconden per bon: het duurt nu een fractie van een seconde in
  plaats van een halve minuut.
- De app heeft ook meer geduld gekregen voor het geval een bon toch zwaar is.

## 2.3.1

**Een bon die je rechtstreeks uit de app van een winkel deelt wordt nu gelezen.**
Dat ging mis: zo'n bon is geen foto maar een PDF met echte tekst erin, en het
enige plaatje erin is het logo van de winkel. De app las dat logo, herkende
daardoor alleen de winkelnaam, en liet de rest leeg.

- Zit er echte tekst in de PDF, dan gebruikt de app die nu meteen. Dat is niet
  alleen volledig, het is ook foutloos — geen verkeerd gelezen letters — en het
  gaat in een oogwenk in plaats van tien tot twintig seconden.
- Een gescande bon of een foto gaat gewoon door de herkenning heen, zoals
  voorheen.
- Een logo of streepjescode wordt niet meer voor de bon aangezien.

## 2.3.0

**Eén takenlijst per klus.** Tot nu had elke notitie een eigen lijstje, en dan
stond wat je nog moest doen verspreid over je aantekeningen. Nu staat er één
lijst onder Notities, met alles wat er bij die klus nog ligt.

- Je bestaande taken verhuizen mee. Ze komen in één lijst per klus te staan, op
  volgorde van de notitie waar ze bij hoorden. Wat je al had afgevinkt blijft
  afgevinkt.
- De teller ("2 van 5 klaar") staat nu in de takenkaart zelf, in plaats van bij
  elke notitie apart.
- Een notitie weggooien laat je taken staan. Dat was eerst niet zo: dan
  verdween je lijstje mee. Een klus weggooien neemt de taken wél mee, zoals
  altijd.
- Een notitie zonder tekst en zonder foto's kan niet meer blijven bestaan. Dat
  kon alleen omdat de taken hem overeind hielden, en daar is nu geen reden meer
  voor.

## 2.2.1

Eerste ronde verbeteringen aan het lezen van bonnen, na het uitproberen op een
echte Karwei-bon op de Raspberry Pi.

- **Je ziet nu dat de app bezig is.** In de Scans-inbox staat onder een nieuwe
  scan "De bon wordt gelezen…" met een kloppend stipje, en zodra hij klaar is
  verandert die regel vanzelf in "Bon gelezen". Op het formulier staat een
  balkje dat loopt zolang er gewerkt wordt. Op de Pi duurt het lezen tien tot
  twintig seconden, en daar leek het eerst alsof er niets gebeurde.
- **Drie leesfouten op echte bonnen verholpen.** Een subtotaal dat de app
  verkeerd las ("Subtoteal") werd niet als subtotaal herkend, waardoor het
  subtotaal en de personeelskorting als artikelregels op de bon kwamen. Een
  regel "Aanbieding t/m …" werd een artikel in plaats van een korting die al in
  de prijs zat. En de datum van zo'n aanbieding won het van de datum van de bon
  zelf — dat was de vervelendste, want daar was niets aan te zien.
- **Een datum die een gok is wordt nu gemeld**, net als de andere onzekere velden.
- De app wacht langer op de lezer (90 in plaats van 30 seconden) en de lezer
  krijgt meer geheugen (1 GB in plaats van 768 MB). Beide grenzen bleken te krap
  op de Pi: een bon van 2 MB duurde tot 22 seconden en piekte op 626 MB.
- **Een nieuwe rekening krijgt het kenmerk van de klus** waar hij over gaat. Gaat
  hij over meer klussen, dan staan ze er allemaal in. Vul je zelf een kenmerk in,
  dan blijft dat staan, en bij het bewerken van een rekening verandert er niets.

## 2.2.0

**Bonnen worden nu voor je ingevuld.** Stuur je een bon vanaf je telefoon naar
Scans, dan leest de app hem op de achtergrond en staat 'Scan als bon' al klaar:
de winkel, de datum, het totaalbedrag en de regels die erop stonden. Jij kijkt
het na en past aan wat niet klopt; pas als jij op *Bon maken* tikt wordt er iets
bewaard.

- Velden die de app niet zeker weet staan **gemarkeerd** met een streepje en een
  regel eronder die zegt waarom. Een winkel die niet in de lijst staat is altijd
  een gok, en als de btw niet klopt met het totaal krijg je dat te zien. Zo weet
  je waar je moet kijken in plaats van alles te controleren.
- De datum van de bon telt nu, niet de dag waarop je hem indeelt. Een bon van
  vorige week staat bij de klus dus op zijn eigen dag.
- De regels van de bon (wat je gekocht hebt, hoeveel en voor hoeveel per stuk)
  komen als materiaalregels onder de bon te staan. Ze tellen niet mee in het
  bedrag: dat blijft het totaal van de bon.
- Dit gebeurt **helemaal bij jou thuis**. Er gaat geen bon en geen bedrag naar
  internet; het lezen doet een tweede container op de Pi die alleen de app kan
  bereiken. Zonder internet werkt het ook.
- Staat die container uit of kan een bon niet gelezen worden, dan verandert er
  niets: je vult de bon in zoals je altijd deed. In Instellingen staat een
  schakelaar om het lezen uit te zetten.
- Nieuw in `.env`: `BON_OCR_URL`, `BON_OCR_TIJD` en `OCR_DRADEN`. Leeg laten van
  `BON_OCR_URL` zet het lezen uit. Zie
  [DOCKER.md](https://github.com/stsanders06/facturen-app/blob/main/DOCKER.md).
- In Home Assistant verandert er niets: daar is geen bonnenlezer, dus de app
  blijft precies zoals hij was.

## 2.1.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien. Op poort 8099 log je daarna
één keer opnieuw in; via de zijbalk merk je niets.

- **Na een nieuw wachtwoord ben je overal uitgelogd.** Wijzig je je wachtwoord
  in Instellingen, dan moeten je andere apparaten opnieuw inloggen; het
  apparaat waarop je het wijzigde blijft binnen. Na
  `wachtwoord-herstellen` is elk apparaat uitgelogd, ook een telefoon met
  "onthoud mij".
- Als losse container (Docker) start de app niet meer bij een onduidelijke
  instelling, zoals een tikfout in `ZELFSTANDIG` of `PUID=0`, en zegt hij wat
  er mis is. Zo kan een vergissing de inlog nooit stilletjes uitzetten.
- Losse container: `docker compose stop` stopt meteen in plaats van na tien
  seconden. Met `LUISTER_ADRES` in `.env` luistert de app alleen op het adres
  dat je kiest, en `SESSION_COOKIE_SECURE=1` is er voor wie de app via https
  opent. [DOCKER.md](https://github.com/stsanders06/facturen-app/blob/main/DOCKER.md)
  legt nu ook uit waarom de firewall (ufw) de poort niet dichtzet, hoe de
  geheugengrens op een Raspberry Pi gaat werken, en begint het bijwerken met
  een back-up.
- Je administratie, `secret_key` en `.env` komen nooit meer in een image
  terecht, ook niet als ze naast de broncode staan.
- Alle onderdelen hebben nu een vaste versie, zodat een nieuwe bouw over een
  maand hetzelfde oplevert.

## 2.1.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **De app draait nu ook zonder Home Assistant**, als losse container met
  Docker, bijvoorbeeld op een Raspberry Pi. Hoe je dat opzet en je administratie
  uit Home Assistant meeneemt staat stap voor stap in
  [DOCKER.md](https://github.com/stsanders06/facturen-app/blob/main/DOCKER.md).
- Als losse container log je altijd in, ook als iemand de app probeert aan te
  spreken alsof hij uit de zijbalk komt. Wachtwoord kwijt? Dan zet
  `docker compose exec facturen wachtwoord-herstellen` op de Pi een nieuw.
- Voor de add-on in Home Assistant verandert er niets.

## 2.0.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Klanten staat nu los in de balk onderin op de iPhone.** De volgorde is
  Vandaag, Rekeningen, Klussen, Klanten en Meer. Scans zit onder Meer, samen
  met Offertes en Instellingen. Wachten er scans, dan staat het rode getal op
  de puntjes en naast Scans in het menu. Op een Mac staat alles nog in de
  zijbalk links.
- De filterknoppen bij Offertes en Rekeningen blijven op één regel. Past het
  niet op een smalle telefoon, dan veeg je de rij opzij. Het filter dat aan
  staat is altijd in beeld. Ga je er met Tab langs, dan schuift de knop met
  focus mee in beeld. Een schermlezer leest voor welk filter aan staat.

## 2.0.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **De app ziet eruit als een rustig overzicht.** Vandaag toont wat openstaat,
  wat te laat is, en waar je mee bezig bent. Op een Mac zit het menu links,
  op de iPhone onderin. Knoppen zijn zwart of wit; kleur is alleen voor een
  status, zoals te laat of betaald.
- Alles wat er al was blijft bereikbaar: rekeningen, offertes, klussen, scans,
  klanten en instellingen. Op de iPhone zitten offertes, klanten en
  instellingen onder Meer, naast de tabbladen. De tabbladen houden hun naam.
- Lijsten, filters en formulieren volgen hetzelfde rustige kaartpatroon.
  Op een rekening die je bewerkt zie je eerst de regels; Wijzigen opent het
  formulier. Definitief maken en Mailen blijven onderaan staan.
- Op een klus voeg je een dag, notitie of bon toe met de plus in de kop.
  Een tik op de regel opent het invulveld.
- Het openstaande bedrag op Vandaag blijft wit, ook in de lichte stand.
  Bij Klussen staat hoeveel uur er nog openstaat, niet alleen een getal.
- Een tik op het nummer of de status opent de rekening. De naam van de klant
  is apart te raken en pakt de regel eronder niet mee. Op een klus pakt die
  naam ook de tegels erboven niet meer mee. Een webadres in de notitie
  pakt de status erboven niet mee. Zonder klant blijft die extra ruimte weg.
- Op de telefoon blijft + Regel vrij van Definitief maken en Mailen.
  De pagina schuift gewoon door; een veld dat je aanwijst verdwijnt niet
  onder die balk.
- Het vinkje bij «Hoe ver staat het» is met een duim te raken en blijft
  in lijn met de andere stappen.
- Een lange rekening drukt weer over meer dan één pagina af.

## 1.44.3

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een definitieve rekening blijft definitief.** Hij houdt zijn nummer als je
  hem bewerkt. In de lijst staat dan Definitief, niet meer Concept, en er wordt
  geen nieuw nummer verbruikt.
- **Het menu bij de regels rekt de knop ernaast niet meer op.** Gewerkte dagen
  blijft een gewone knop, ook als Bon van een klus openstaat.
- **Datum, bedrag en notitie staan op één lijn** als je een betaling boekt.
- **De rondjes bij een aanvraag staan onder elkaar.** Het vinkje zit in het
  midden en loopt niet over de tekst.

## 1.44.2

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een materiaalregel gaat weg met een prullenbakje.** Het staat rechts op de
  regel, klein en grijs, net als bij een taak. Het rode woord Weg is daar weg.
- **Aantal en bedrag staan naast elkaar.** Bij een nieuw materiaal op een
  telefoon zakt het bedrag niet meer alleen naar de volgende regel.

## 1.44.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een bijlage haal je weg met een kruisje op de foto.** Het staat rechtsboven
  in het vak, bij een bon en bij een notitie. De bestandsnaam blijft eronder.
  Een tik op de foto of de PDF opent hem nog steeds.

## 1.44.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een PDF-bon toont de eerste pagina.** In het kleine vak zie je de bovenkant
  van de bon, niet meer alleen het grijze woord PDF. Het plaatje verschijnt
  vanzelf zodra het klaar is. Dat geldt voor bonnen, notities, de inbox van
  scans en de bijlagen bij een mail. Lukt het tekenen niet, dan blijft het
  grijze vak staan. Een tik opent nog steeds de PDF zelf.

## 1.43.3

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een taak blijft leesbaar op een telefoon.** Het vinkje staat naast de
  tekst, en omhoog, omlaag en weg zitten er als kleine knoppen direct onder,
  rechts. Weg is een grijs prullenbakje, niet het rode kruis van de notitie.
  De knop Bewaar zie je alleen als JavaScript uit staat. Hoeveel er af is,
  staat één keer bij de notitie.

## 1.43.2

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een scan vult het geheugen niet meer.** Een groot tekstveld wordt op schijf
  gezet, en er komt maar één scan tegelijk binnen. Is de app daar nog mee bezig,
  probeer het zo nog eens. Een veel te diepe aanvraag wordt netjes geweigerd.
  Een link naast een echt bestand blijft zichtbaar; die link wordt niet opgehaald.

## 1.43.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een taak bewaar je met Enter.** Een nieuwe regel in de taak zelf komt er
  niet meer bij; die wordt een spatie. Zonder JavaScript staat er een knop
  Bewaar. Een te lange aanpassing springt terug naar de tekst die er stond.
  Een net toegevoegde lange taak is meteen helemaal te lezen. Haal je een
  notitie terug uit de prullenbak, dan komen de taken mee, ook als hun nummer
  intussen opnieuw gebruikt is.

## 1.43.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een notitie kan een takenlijst hebben.** Bij een klus schrijf je op wat er
  nog moet gebeuren en vink je het af. Klaar is doorgestreept en blijft staan.
  Bovenaan zie je hoeveel er al af is, bijvoorbeeld «3 van 7 klaar». Hetzelfde
  staat bij de notitie zelf en bij de klus. Annuleren bij verwijderen laat de
  taak staan. Een taak mag 500 tekens, een lijst 200 taken. Haal je de notitie
  weg, dan gaan de taken mee, ook als je terugvalt op de vorige versie.

## 1.42.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een scan uit een andere app komt ook aan.** Notities stuurde het bestand
  zelf. Een factuur uit een winkel-app komt vaak als link of als los blad, en
  dan zei de app dat er geen bestand bij zat. Vink bij Ontvang ook bestanden
  en URL’s aan, en zet «Maak PDF» op «Herhaal onderdeel» vóór het versturen.
  «Vraag om hoofdtekst» zet je op Bestand. Een link haalt de app niet zelf op.

## 1.42.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een scan vanaf de iPhone komt meteen in de app.** In de Opdrachten-app maak
  je een opdracht met «Toon in deelpaneel». «Herhaal voor elk onderdeel» stuurt
  elk bestand apart, via «Haal inhoud van URL op». Hij verschijnt onder Scans.
  Daar koppel je hem aan een bon of een notitie, of je gooit hem weg.
- **De code en het adres staan bij Instellingen, onder iPhone-scans.** De code
  zie je één keer, zolang die pagina open is, en je kunt hem daar kopiëren. In
  de opdracht zet je hem in de koptekst Authorization, met als waarde
  `Bearer <code>`. Ben je niet thuis, zet dan eerst de VPN aan. Daarna is het
  hetzelfde adres als op de wifi thuis.

## 1.41.2

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **De regels op een offerte vullen de pagina.** Ze stopten te vroeg, met een
  leeg vlak onder de laatste regel. Nu lopen ze door tot onderaan, net als op
  een rekening. Alleen het totaal en de toelichting gaan samen naar de volgende
  pagina als ze er niet meer onder passen. De toelichting blijft in haar geheel
  bij het totaal. Alleen een toelichting die niet op één vel past, loopt door;
  het kopje blijft dan bij de eerste regels. De laatste regel blijft staan.

## 1.41.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien. **Log daarna één keer opnieuw in.**

- **Regels vullen de pagina.** De laatste regel blijft staan als hij nog past.
  Alleen het totaal en de betaalstrook gaan samen naar de volgende pagina als
  ze eronder niet meer passen, met «vervolg» bovenaan. Hetzelfde geldt voor een
  offerte, ook als de rekening al meerdere pagina's telt.
- **Log één keer opnieuw in na het bijwerken.** De melding «Deze opdracht kwam
  niet van de app zelf» bij het wisselen tussen deze app en Mijn Overzicht is
  verholpen.

## 1.41.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **De lijst met bonnen of dagen schuift niet meer onder de knoppen.** Annuleren
  en Rekening aanmaken blijven onder de lijst staan, zodat je de onderste regel
  kunt lezen en aantikken. Hetzelfde geldt voor een offerte.
- **Na het versturen gaat het mailscherm vanzelf dicht.** Zodra de bedenktijd om
  is en de mail echt weg is, kom je terug bij de rekeningen of de offertes. Lukt
  het versturen niet, of houd je de mail tegen, dan blijf je op dat scherm.
- **Een bon op de rekening gaat mee met de mail.** Het vinkje per bon op de klus
  is weg. Op het mailscherm staat hij aan; daar kun je hem nog uitvinken. Staat
  de bon niet op de rekening, dan gaat hij niet mee.
- **Elke mail gaat ook naar jou, als BCC.** Standaard naar het afzenderadres.
  Onder Instellingen kun je een ander adres invullen of de kopie uitzetten. De
  klant ziet dat adres niet. Op het mailscherm staat het wel, klein onder Aan.
- **De PDF en de foto's zitten als bijlage aan de mail.** In Apple Mail gingen
  ze anders meteen op ware grootte open onderaan de brief. Een naam als «café»
  blijft leesbaar, ook in een mailprogramma dat de nieuwere schrijfwijze niet kent.
- **Twee adressen in het veld krijgen allebei de mail.** Weigert de server een
  adres van de klant, dan blijft de rekening onverstuurd. Je krijgt dan een
  melding, ook als de kopie naar jou wel aankwam.
- **Nog een keer op versturen drukken stuurt de mail niet nog eens.**
- **Duurt het versturen lang, dan komt er een zin met een link** in plaats van
  een scherm dat op «wordt verstuurd» blijft staan.
- **Het adres voor de kopie laat je leeg om het afzenderadres te gebruiken.**
  Dat adres staat als voorbeeld in het veld. De kopie uitzetten blijft uit,
  ook als het adresveld niet klopt.

## 1.40.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Op een regel staat het bedrag van die regel groot.** Daaronder, in het klein,
  hoe het is opgebouwd, bijvoorbeeld «8,5 u × € 65,00». Wijzig je het aantal of
  het tarief, dan verandert het bedrag meteen. Bij één stuk of een bon blijft
  alleen het grote bedrag staan.
- **De tijden in een dagregel blijven bij elkaar.** Een puntje begint niet meer
  een nieuwe regel.
- **Bij een bedrag of een aantal komt het cijfertoetsenbord** naar voren.

## 1.39.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **De regels op een rekening staan op een telefoon netter.** De omschrijving
  staat bovenaan, met de uren rechts op dezelfde regel. Daaronder staat het
  bedrag links en het kruisje rechts, op één lijn. Elke kaart heeft dezelfde
  ruimte, en tussen de kaarten zit overal evenveel wit.

## 1.39.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een foto opent overal groot in beeld.** Bij een notitie en bij een bon op
  de klus, net als op het mailscherm. Staan er meer foto's op de pagina, dan
  ga je met de pijlen of een veeg naar de vorige en de volgende. Onderaan staat
  welke het is, bijvoorbeeld «Foto 2 van 4». Kan de browser een HEIC-foto niet
  tonen, dan staat er een zin en een link om het bestand alsnog te openen.
  Een PDF opent nog steeds in een tabblad.

## 1.38.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Bijlagen op het mailscherm kun je nog even bekijken.** Elke bijlage is een
  regel met een vinkje, een voorbeeld en de naam. Een foto opent groot in beeld,
  een PDF in een nieuw tabblad. Het vinkje zelf opent niets. Wat aangevinkt is
  gaat mee, en notitiefoto's gaan nooit mee.
- **Het kruisje van een melding staat rechtsboven**, op de hoogte van het
  icoon. De tekst loopt er niet meer onderdoor.
- **De bestandsnaam van de rekening staat op een eigen regel**, zodat hij op
  een smalle telefoon niet midden in de naam afbreekt.

## 1.37.2

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Dagen kies je net als bonnen.** De knop "Dag van een klus" opent hetzelfde
  menu. Bovenaan staat "Alle dagen toevoegen", daaronder elke afgesloten dag
  die nog niet op een rekening staat: datum, begin en eind, en de klus.
  De vroegste dag staat bovenaan. Een dag die je erop zet verdwijnt uit het
  menu en komt terug als je de regel weghaalt. Het menu gaat daarna dicht,
  en op een telefoon is het even breed als de knop.

## 1.37.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **De voorbeelden in de app zijn verzonnen.** Adressen, telefoonnummers,
  e-mailadressen en de voorbeeld-IBAN horen nergens bij een echt bedrijf of
  een echt persoon.

## 1.37.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Dagen van een klus zet je één voor één op de rekening**, of allemaal
  tegelijk met "Alle dagen toevoegen". Elke dag blijft een eigen regel, met
  datum, begin, eind en een eventuele pauze.
- **Een dag die al op een rekening staat, zie je niet meer in die lijst.**
  Haal je de regel eraf, dan komt de dag terug. Een dag die nog bezig is
  (geen eindtijd) staat er niet tussen.
- **Hetzelfde voor bonnen.** Per bon, of "Alle bonnen toevoegen". Een bon die
  al op een rekening staat verdwijnt uit de lijst en komt terug als je hem
  eraf haalt. Het bedrag in die lijst staat met een komma, net als op de
  rest van de rekening.
- **Een dag of een bon kan niet op twee rekeningen tegelijk**, ook niet als
  je twee schermen open hebt. De melding noemt de datum van die dag, en het
  formulier blijft staan zoals je het had ingevuld.

## 1.36.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **De duur tussen haakjes staat niet meer op de rekening.** Je zag
  "7,33 u (7 u 20 min)". Nu blijft het "7,33 u", bij het maken, het bewerken
  en op de PDF. Datum en tijden staan nog in de omschrijving. Het bedrag
  rekent nog steeds met de minuten.

## 1.36.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Elke gewerkte dag komt op een eigen regel.** Datum en tijden blijven
  staan, bijvoorbeeld "di 13 okt 2026, 07:30–16:00". De klusnaam en een notitie
  komen erbij als die er zijn. Een pauze, in minuten, gaat van de uren af en
  staat in de omschrijving.
- **Opnieuw opslaan voegt die dagen niet samen.** Dezelfde dag blijft aan
  dezelfde regel hangen. Een dag die nog bezig is komt er niet op, en een dag
  die al op een rekening staat wordt niet nog een keer gerekend.
- **Een rekening die al één regel voor alle uren had, blijft zo.** Die wordt
  niet vanzelf opgesplitst.
- **Een dag die al op een rekening staat, komt er niet nog een keer op.** Ook
  niet als je twee schermen open hebt en allebei opslaat. Het jaaroverzicht
  telt hem dan één keer.
- **Een halve cent gaat omhoog.** 1,5 uur maal € 45,55 is € 68,33. Een rekening
  die er al stond houdt het bedrag dat erop staat; die wordt niet opnieuw
  afgerond.
- **Het bedrag van een dag rekent met de minuten.** 07:00 tot 14:20 zie je als
  7,33 uur, het bedrag is dat van 7 uur en 20 minuten. Het aantal op die regel
  volgt de dag. Een korting zet je op een aparte regel.
- **Een dag op een rekening verwijder of verschuif je niet zomaar.** Eerst van
  de rekening af, of pas de tijden daar. De melding linkt naar die rekening.
- **Op de PDF staat het paginanummer**, bijvoorbeeld "Pagina 1 van 5". Een
  lange omschrijving loopt niet meer in de kolom met het aantal. De eerste
  pagina is wat krapper, zodat er meer dagen op passen.
- **Een oude rekening houdt zijn bedrag.** Ook als dat niet mooi op centen
  uitkomt. Wijzig je het aantal, de prijs of de soort, dan rekent de app
  dat opnieuw uit.
- **Een klus met dagen op een rekening kun je niet verwijderen.** De melding
  linkt naar die rekening. Een concept heet daar een conceptrekening, met de
  klant en de datum, en de link staat onder de tekst zodat je hem op een
  telefoon kunt lezen.
- **Een verwijderde rekening komt niet terug als de dagen al op een andere
  rekening staan.** Je ziet op welke. De regels verdwijnen daarbij niet stil.
- **Bij een dagregel zie je de duur**, bijvoorbeeld "7,33 u (7 u 20 min)",
  zodat het bedrag te volgen is. Op de PDF staat die duur er ook bij.
- **Het totaal en de betaalstrook staan op dezelfde pagina.** Past dat niet
  meer onder de laatste dagen, dan gaan ze samen naar de volgende pagina,
  met die laatste dagen erbij.
- **Een opslag die niet doorgaat laat het formulier staan.** Klant, datums
  en de regels die wel mochten blijven ingevuld. Alleen de dag die al op een
  andere rekening staat, gaat eraf. Er wordt niets opgeslagen.

## 1.35.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een gewerkte dag mag zonder eindtijd.** 's Ochtends vul je de begintijd in.
  De dag staat dan als bezig, bijvoorbeeld "Bezig sinds 07:30". Als je klaar bent
  tik je op Dag afsluiten. De eindtijd staat al op de huidige tijd; die kun je
  nog aanpassen.
- **Een dag die nog bezig is telt nergens mee.** Niet in de uren, niet in het
  bedrag en niet op een rekening. Zet je de klus toch op een rekening, dan zegt
  de app dat de open dag niet meegaat.
- **Een eindtijd vóór de begintijd wordt geweigerd.** 07:30 tot 07:00 is meestal
  een tikfout. Wil de klus echt doorlopen na middernacht, zet dan het vinkje
  **Loopt door na middernacht** aan. Dat geldt bij het invoeren en bij het
  afsluiten.
- **Gewerkte dagen kun je als CSV downloaden.** Op de rekening staat die knop
  bij CSV inlezen en Uren van een klus. Een dag die nog bezig is zit er niet in.
- **Een rekening opnieuw opslaan laat de dagen staan die er al op stonden.**
  Een oudere dag die je daarna afsluit komt er niet stilletjes voor in de plaats.
- **Op één datum loopt er maar één dag.** Een tweede begintijd op dezelfde dag
  vraagt om eerst de open dag af te sluiten.
- **Bezig sinds noemt de datum als het niet vandaag is.** Bijvoorbeeld
  "Bezig sinds di 13 okt 06:45". Vandaag blijft het alleen de tijd.

## 1.34.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Het adres staat weer naast Adres.** Op een iPhone stond er een groot leeg
  vlak omheen, en de keuze voor Google Maps, Apple Kaarten of Waze verscheen
  onderaan over de telefoon en de kaart eronder. Die keuze staat nu direct
  onder het adres, ook op een smalle telefoon. Het adres blijft aantikbaar.
  Een oud adres met lege regels of spaties ervoor komt netjes op de regels.

## 1.34.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Vanaf een klant begin je een rekening, een offerte of een klus.** Op de
  klant staat daarvoor + Nieuw. De klant is dan al gekozen. In de klantenlijst
  zit Klus bij diezelfde knop.
- **Een adres is aantikbaar.** Je kiest Google Maps, Apple Kaarten of Waze, en
  de route gaat naar dat adres. Zonder adres is er niets om aan te tikken.
- **Een webadres in een notitie is aanklikbaar.** Bij een klant, een klus, een
  gewerkte dag en een betaling. Het opent in een nieuw venster. Wat je hebt
  opgeschreven blijft zoals het was.

## 1.33.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **De klussen staan in drie groepen.** Bovenaan wat er loopt, daaronder de
  aanvragen — ook een klus die je weer een aanvraag maakte — en onderaan wat
  afgerond is. Een groep zonder klussen zie je niet.
- **Afgeronde klussen zijn lichter**, zodat ze niet om aandacht vragen. Je kunt
  ze nog gewoon openen en heropenen.
- **De status is duidelijker van kleur.** Lopend is groen, een aanvraag blauw
  en afgerond grijs. Dezelfde kleuren op de klus zelf.

## 1.32.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een gestarte klus kun je weer een aanvraag maken**, ook later. Op de klus en
  in de lijst staat daarvoor **Weer als aanvraag**. Gewerkte dagen, notities en
  bonnen blijven staan. De dagen zie je pas weer als je de klus opnieuw start;
  de app vraagt het eerst als die er zijn, en ook als er al dagen op een
  rekening staan.
- **De intake vink je aan en uit met het vinkje zelf.** De knop Toch niet is
  weg. Het vinkje weer uitzetten vraagt even of je dat wilt, want de datum van
  de intake gaat dan weg. Het rondje staat op één lijn met de andere stappen.
- **Dagen van een aanvraag tellen nergens mee tot je de klus start.** Niet bij
  de klant, niet bij nog niet gefactureerd, en je kunt ze niet op een rekening
  zetten. Opnieuw starten houdt de oorspronkelijke startdatum. Een afgeronde
  klus heropen je eerst.

## 1.31.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Gewerkte dagen, notities en inkopen zien er hetzelfde uit.** Elke sectie is
  één kaart: bovenaan vul je iets in, daaronder een lijntje, en dan de lijst.
  Een dag toevoegen staat niet meer in een losse kaart. Bij een bon zit het
  formulier niet meer in een kaart in de kaart. Weghalen is overal hetzelfde
  kruisje.

## 1.30.4

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Het kruisje bij een materiaalregel zit weer naast die regel.** Op een telefoon
  stond het los in de lege ruimte onder aantal en prijs, als je bij een nieuwe bon
  materiaal toevoegde. Het zit nu in een vak met dezelfde rand als de invoervelden,
  zodat het een knop is en geen los teken.

## 1.30.3

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Een gewerkte dag toevoegen springt niet meer naar boven.** Hetzelfde geldt
  voor een dag wijzigen, een bon, een notitie, iets verwijderen en ongedaan
  maken, en voor dezelfde soort handeling op een andere lange pagina: je blijft
  waar je was, ook als er geen melding bij staat.
- **Een melding kun je zelf weghalen.** Veeg hem opzij of tik op het kruisje.
  Een gewone bevestiging verdwijnt nog vanzelf. Ongedaan maken en een mail
  tegenhouden blijven staan tot je ze zelf weghaalt.

## 1.30.2

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Na een bon of andere handeling blijf je waar je was.** De pagina springt niet
  meer naar boven.
- **De melding blijft in beeld**, ook als je halverwege de pagina werkt. Hij hangt
  vast bovenaan het scherm, onder de tabbladen. Een gewone bevestiging verdwijnt
  vanzelf; een knop om iets terug te halen blijft staan.

## 1.30.1

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Bovenaan een klus zie je wat de bonnen opleveren.** Naast de uren staat het
  totaal van de aankopen bij die klus: het bedrag dat je terugkrijgt op de rekening.

## 1.30.0

Na het bijwerken: **stop de add-on en start hem opnieuw**. Alleen opslaan is niet
genoeg; anders blijft de vorige versie draaien.

- **Uren en bonnen van een andere klant gaan niet meer op de rekening.** Wissel je
  van klant terwijl er al een regel aan een klus of bon hangt, dan vraagt de app of
  die regels weg mogen. Opslaan weigert ze als ze toch meegaan.
- **Niet alle open dagen gaan meer dicht bij een ander aantal of € 0.** Alleen hele
  dagen die in de uren op de regel passen worden als gefactureerd gemarkeerd, de
  oudste eerst. Een bedrag van nul laat de dagen open, met een melding.
- **Ongedaan maken koppelt de uren en bonnen weer aan die rekening**, zodat je ze
  niet een tweede keer kunt factureren.
- **De PDF wordt opnieuw getekend** vlak voor elke mail, en ook als je Betaald of
  Toch niet betaald zet. De strook klopt dan met wat er openstaat.
- **Een mislukte mail geeft een concept geen nummer.** Het nummer wordt pas
  vastgelegd als de mailserver de mail aanneemt. Lukt het niet, dan blijft het een
  concept.
- **Op Mail controleren is de PDF dezelfde als die de klant krijgt**, inclusief het
  voorlopige nummer. Dat nummer is pas echt als de mail lukt.
- **Offertes en herinneringen gaan door hetzelfde controlescherm.** Je ziet
  onderwerp, tekst en PDF, en kunt één eigen zin toevoegen na de aanhef. Het vinkje
  om een offerte direct bij opslaan te mailen is weg.
- **Lange omschrijvingen op de PDF lopen over meerdere regels** in plaats van
  afgekapt te worden. Een lange toelichting gaat door op een volgende pagina.
- **Openstaand bij Klanten telt betalingen mee**, net als op de klantpagina en het
  beginscherm.
- **Een aanbetaling hoort bij de offerte.** Nog een aanbetaling die samen meer is
  dan de offerte, wordt geweigerd. Naar rekening maakt een concept voor het restant
  en neemt de bonnen van de offerte mee.
- **Alleen bonnetjes van bonnen op deze rekening gaan mee in de mail.** Notitiefoto's
  nooit. Op het controlescherm kun je per bestand uitzetten wat niet mee hoeft.
- **Via de zijbalk kun je een nieuw wachtwoord zetten zonder het oude.** Op poort
  8099 blijft het huidige wachtwoord nodig.
- **Datums volgen de tijdzone van Home Assistant, of anders Nederland.** Zo kloppen
  "vandaag", te laat en het jaar in het nummer ook na middernacht.
- **Een HEIC-foto krijgt een melding** dat een voorbeeld of logo alleen met JPG of
  PNG kan.

Nog niet in deze versie: een jaaroverzicht met CSV, een back-upknop, btw aanzetten,
en een materialenlijst om regels van te kiezen. Dagen zelf aanvinken bij uren kan
ook nog niet; de app boekt nu hele dagen die in het aantal passen.

## 1.29.1

- **Uren van een klus zijn alleen van dezelfde klant.** Onder "Uren van een klus"
  staan alleen klussen van de klant op de rekening. Heeft de rekening nog geen
  klant, dan zie je alleen klussen zonder klant. Wissel je van klant, dan past
  de lijst mee.
- **Op Mail controleren staan de kaarten niet meer tegen elkaar.** Rekening,
  bericht en bijlagen hebben weer ruimte ertussen.

## 1.29.0

- **Bonnen bij een rekening zijn alleen van dezelfde klant.** Onder "Bon van een
  klus" staan alleen aankopen van klussen van die klant. Heeft de rekening nog
  geen klant, dan zie je alleen bonnen van klussen zonder klant.
- **Voor het mailen zie je wat er de deur uitgaat.** Onderwerp, tekst, de PDF van
  de rekening en de bonnetjes die meegaan. Pas als je op Mail versturen drukt,
  gaat de mail weg.
- **Opslaan stuurt geen mail meer.** Het vinkje om meteen te mailen na het
  aanmaken of bewerken van een rekening is weg. Mailen doe je met Mailen, na
  die controle.

## 1.28.2

- **Geen type-badge/label op offerte-regels** — zelfde als op de rekening: alleen
  omschrijving + eenheid, ook in de PDF. (1.28.1 deed dit al voor rekeningen.)

## 1.28.1

- **Geen type-badge/label op rekeningregels.** Ingeklapte regels op een rekening
  tonen geen M/U/D/V/B meer — de omschrijving zegt al genoeg. In de PDF van een
  rekening verdwijnt het grijze type onder elke regel. Eenheden (st/u/dg) blijven
  gewoon zichtbaar. (Offerte: zie 1.28.2.)
- **Knoppenrij Regels netjes op smalle schermen.** De drie haal-op-menu's (Uren,
  Bon, CSV) stapelen op telefoon onder elkaar op volle breedte, zodat "CSV inlezen"
  niet meer wordt afgekapt.

## 1.28.0

- **Inkopen op de kluspagina: duidelijkere kaarten.** Het toevoegformulier en
  elke bestaande bon staan in een eigen kader. Bestanden, materialen en
  acties (Bewerken / + Bestand / Verwijderen) horen per bon bij elkaar; bestand
  weggooien is kort "Weg", net als bij materiaal. Geen nieuwe functies.


## 1.27.0

- **Inkopen (bonnen) bij een klus.** Een aankoop heeft een omschrijving en een
  totaalbedrag; een foto of PDF is optioneel. Wat er in de tas zat kun je eronder
  zetten als materiaal — dat is alleen een notitie, geen aparte regel op de rekening.
- **Op de rekening kun je een regel van het type Bon zetten** (badge B), met het
  bedrag van de aankoop. Open bonnen van een klus kun je overnemen; die bon wordt
  dan als gefactureerd gemarkeerd, net als uren.
- Losse bonnetjes van vóór deze versie worden automatisch één inkoop per bestand.


## 1.26.0

- Minder uitleg onder kopjes en velden; wat al duidelijk is uit label of placeholder
  is weg.

## 1.25.0

- **Menu's onder de regelknoppen openen weer onder de knop.** Op telefoon hing
  "Uren van een klus" en "CSV inlezen" onderaan de hele Regels-kaart (over Totaal /
  Annuleren), omdat elke `.menu` `position: static` kreeg. Die regel geldt nu alleen
  voor menus in de knoppenrij van een lijstkaart (`.acties`); elders blijft het menu
  aan de knop zelf hangen.
- **De twee regelknoppen naast elkaar zijn even hoog.** Labels die verschillend
  afbreken ("Uren van een klus" vs "CSV inlezen") trokken de knoppen scheef; ze
  strekken nu mee en centreren de tekst.

## 1.24.0

- **Regels op rekening en offerte zijn compact op telefoon (Prototype C).** Elke regel
  staat standaard ingeklapt als één rij: soort als letter (M / U / D / V), omschrijving,
  aantal en eenheidsprijs, met het kruisje om te verwijderen. Tik op de rij om soort,
  omschrijving, aantal en prijs te bewerken; er staat er maar één open tegelijk.
  **+ Regel** zet meteen een nieuwe open. CSV-inlezing, uren van een klus, totaal en
  "meer dan tien regels" blijven werken; verborgen regels gaan gewoon mee bij opslaan.

## 1.23.0

- **Bestaande klantgegevens klappen in** op het formulier voor een rekening of offerte.
  Kies je een klant uit de lijst, dan zie je alleen de naam (en eventueel het adres) met
  een knop **Gegevens bewerken**. De velden blijven ingevuld meegaan bij opslaan. Bij
  een nieuwe klant blijven de velden en het vinkje "bewaren" gewoon zichtbaar, net als
  voorheen. Bij bewerken van een bestaande rekening of offerte start het formulier
  ook ingeklapt.

## 1.22.0

- **De vervaldatum hoort bij de rekening, niet bij Instellingen.** Bij elke rekening
  kies je zelf tot wanneer hij betaald moet zijn — met een datumveld en een vinkje,
  net als de geldigheid bij een offerte. Zet het vinkje uit, dan komt er geen
  vervaldatum op de PDF, in de lijst of in de herinneringsmail, en ook geen chip
  "Te laat". Nieuwe rekeningen starten standaard op veertien dagen.
- Het veld **Betaaltermijn** onder Instellingen → Betalen is weg (dat zat alleen in
  1.21). De kolom in de database blijft staan; hij wordt niet meer gelezen of
  geschreven.

## 1.21.0

- **De betaaltermijn is in te stellen.** Onder Instellingen → Betalen kies je hoeveel
  dagen de klant heeft om te betalen. Dat bepaalt de vervaldatum op de rekening, de
  chip "Te laat", de herinneringsmail en de betaalstrook. Standaard blijft het veertien
  dagen, ook voor bestaande installaties.

## 1.20.0

- **Klikken op een rekening of offerte opent nu het bewerkscherm** in plaats van de
  PDF. Dat is wat je vanuit een lijst meestal wilt. De PDF is er niet uit: die staat
  onder de drie puntjes als "PDF bekijken", en op de klantpagina als knop.
- De waarschuwing **"Deze rekening staat op betaald"** boven het bewerkscherm is weg.
- **De regels bij een rekening en een offerte zijn opgeruimd.** Het inlezen van een
  CSV en het overnemen van uren van een klus zaten in twee grote grijze vakken boven
  de regels; het zijn nu gewoon knoppen onder de lijst, naast "+ Regel".
- **Staan er meer dan tien regels, dan worden ze ingeklapt** met een knop "Toon alle
  … regels" eronder. Bij een lange materiaallijst was het formulier één muur met
  velden. De verborgen regels gaan gewoon mee als je opslaat.
- **Notities bij een klus, met foto's erbij.** Wat er is besproken of is opgevallen,
  met de datum en de foto's die erbij horen. Los van de bonnetjes: die kunnen met de
  rekening mee naar de klant, een notitie blijft altijd bij de klus.
- Een notitie mag ook alleen een foto zijn, je kunt er later foto's bij zetten, en
  een verwijderde notitie staat dertig dagen in de prullenbak.
- **Het notitieveld is een tekstvak geworden dat meegroeit** met wat je typt. Enter
  maakt nu een nieuwe regel in plaats van de notitie meteen te bewaren, dus je kunt
  er een lijstje in kwijt. Opschrijven doe je met de knop ernaast.
- **De tekst van een notitie is achteraf aan te passen** met "Bewerken". Wat je ter
  plekke opschrijft scherp je later aan; daarvoor hoorde je hem niet te moeten
  weggooien en de foto's opnieuw te moeten kiezen. De datum en de foto's blijven staan.
- **De betaalstrook rekent met wat er al binnen is.** Was er een deel betaald, dan
  stond er toch het hele bedrag op de strook, terwijl de herinneringsmail ernaast
  het openstaande bedrag noemde. Er staat nu "Al betaald" bij en in het vak "Nog te
  betalen". De PDF wordt opnieuw gemaakt zodra je een betaling boekt of terugdraait.
- **De lijsten staan op datum**, niet op de volgorde waarin je ze intypte. Voer je
  een rekening van vorige maand nu pas in, dan springt hij niet meer bovenaan.
- Een offerte zonder nummer zegt **"nog geen nummer"** in plaats van een losse punt.
- **Bestanden kiezen gaat overal via een knop** — ook het logo en het CSV-bestand bij
  het inlezen van klanten. Daarmee is de laatste Engelse tekst ("No file chosen") uit
  de app verdwenen.
- Kleiner spul uit een doorloop op telefoon- en laptopbreedte: knoppen bij de
  notities en bonnetjes zijn met een vinger te raken, foto's staan op een telefoon
  naast elkaar in plaats van elk over de volle breedte, een leeg blok onder het
  notitieveld is weg, en "€ 1.273,75" breekt niet meer af na het euroteken.
- Bij een notitie die er al staat is **"+ Foto erbij"** één knop: kiezen is versturen.

## 1.19.0

- **Aanvragen bijhouden.** Iemand belt dat hij iets wil: dat zet je er nu meteen in,
  nog voordat er een intake of offerte is geweest. Aanvragen staan bovenaan op het
  tabblad, met de langst wachtende eerst en hoe lang hij al ligt.
- Op een aanvraag staan de stappen die nog moeten gebeuren: **aangevraagd → intake
  geweest → offerte gestuurd**. Niet elke klus heeft een offerte nodig, dus die stap
  mag je overslaan; met "Klus starten" ga je door naar de uren. Maak je de offerte
  wel vanaf de aanvraag, dan blijft hij eraan hangen zodat je ziet welke het was.
- **Het tabblad "Uren" heet nu "Klussen".** Een klus loopt van aanvraag tot afgerond,
  en de uren zijn daar een stap in — ze stonden nooit los van elkaar.
- Bij een nieuwe klus staat een vinkje "dit is nog een aanvraag". Zet je dat uit, dan
  begin je er meteen aan zoals eerst.

## 1.18.0

- **Adressuggesties tijdens het typen.** Vanaf drie letters verschijnt er een lijstje
  onder het adresveld. Bovenaan staan adressen van klanten die je al hebt, met hun
  naam erbij; daaronder de officiële adressen uit de adressenlijst van het Kadaster.
  Kiezen kan met de muis of met de pijltjes en Enter. Het gekozen adres komt er
  meteen in de vaste vorm in te staan.
- Wat je in het adresveld typt gaat daarvoor naar **pdok.nl**, de open adressendienst
  van het Kadaster. Geen account, geen sleutel, en er gaat verder niets naartoe. Werkt
  je Home Assistant zonder internet, dan krijg je alleen je eigen klanten te zien en
  kun je verder gewoon typen.

## 1.17.0

- **Adressen krijgen overal dezelfde vorm.** Typ je "voorbeeldstraat 1, 1234ab
  voorbeeldstad", dan staat er zodra je het veld verlaat:

      Voorbeeldstraat 1
      1234 AB Voorbeeldstad

  Straat en huisnummer op de eerste regel, postcode en plaats op de tweede.
  Tussenvoegsels blijven klein ("Dorp aan den Berg") en wat je zelf met hoofdletters
  schrijft blijft staan. Een buitenlands adres wordt met rust gelaten.
- **Telefoonnummers ook.** "06-12345678" wordt "06 12345678", "+31612345678" wordt
  "+31 6 12345678", en een vast nummer als "0101234567" wordt "010 1234567". Een
  nummer uit een ander land blijft zoals het is.
- Dit geldt ook voor wat er uit een CSV komt, en **wat er al in de app stond is
  eenmalig meegenomen** — dat hoor je één keer bij het opstarten.
- Op een telefoon opent het telefoonveld nu het cijfertoetsenbord, en je browser mag
  adres en nummer aanvullen uit je contacten.

## 1.16.0

- **Belangrijk: het wachtwoord op poort 8099 was te omzeilen.** De app ging ervan uit
  dat een verzoek uit de zijbalk van Home Assistant kwam zodra er een bepaald kenmerk
  in stond, en dat kenmerk kan iedereen zelf meesturen. Wie dat wist, kwam op
  `http://<ip>:8099` zonder wachtwoord binnen en kon alles inzien én veranderen. De app
  kijkt nu ook of het verzoek écht van Home Assistant komt. **Werk zo snel mogelijk
  bij**, zeker als die poort openstaat.
- **Je mailwachtwoord stond in de instellingenpagina.** Het werd bij elk bezoek mee
  teruggestuurd naar je browser, waar het in de bron van de pagina zichtbaar was. Het
  veld blijft nu leeg; laat je het leeg, dan blijft het opgeslagen wachtwoord staan.
- Een knop kon je na afloop naar een website van iemand anders sturen als die je een
  geprepareerde pagina had laten openen. Nu kom je altijd binnen de app terug.
- Op het inlogscherm stond de melding als onleesbare regel programmacode in plaats van
  als nette tekst.

## 1.15.0

- **Een kenmerk voor jezelf op een rekening of offerte.** Een eigen aantekening om
  twee stukken voor dezelfde klant uit elkaar te houden — "tweede voorstel",
  "achterstallig onderhoud". Hij staat in je lijst en je kunt erop zoeken, maar hij
  komt niet op de PDF en de klant ziet hem nergens. Zet je een offerte om in een
  rekening of maak je een kopie, dan gaat het kenmerk mee.
- **Bij een klus staat alleen nog "Lopend"**, zonder het aantal dagen erachter. Met
  de knoppen ernaast paste dat op een telefoon niet meer op één regel.
- **De tabbalk staat op een telefoon op dezelfde kantlijn als de rest.** Hij liep net
  iets verder naar buiten dan de kaarten eronder.

## 1.14.0

- **Verwijderen is niet meer definitief.** Bij de melding staat nu "Ongedaan maken".
  Dat werkt voor een rekening, offerte, klant, klus, foto, betaling en een gewerkte
  dag — compleet met alles wat eraan hing, dus een rekening komt met haar regels en
  betalingen terug. Wat je weggooit blijft dertig dagen bewaard.
- **Een mail gaat pas na tien tellen weg.** Zolang loopt er een balkje leeg met een
  knop "Toch niet" ernaast. Een verkeerde klant of een bedrag dat niet klopt zie je
  meestal net te laat; nu kun je hem nog tegenhouden. Een concept krijgt zijn nummer
  ook pas als de mail écht weggaat, dus tegenhouden laat geen gat in je nummering.
- **De meldingen zien er niet meer uit alsof er iets misgaat.** Ze waren allemaal
  geel met een rand, ook "Instellingen opgeslagen". Nu draagt de kleur de betekenis:
  groen als het gelukt is, rood als het niet kon, blauw als er nog iets loopt.
- **"Bekijken" is uit het menu.** De kaart zelf opent de rekening al.

## 1.13.1

- **"Verwijderen" stond in het menu een stukje naar rechts** ten opzichte van de
  andere regels. Staat weer op dezelfde kantlijn.

## 1.13.0

- **Een rekening openen vanuit de zijbalk downloadt hem nu.** In het venster zelf liet
  iOS alleen het eerste blad zien, en een eigen tabblad laat Home Assistant niet toe.
  Als download opent je toestel hem in zijn eigen viewer: alle bladen, en je lijst
  blijft staan. Op poort 8099 gaat er nog gewoon een tabblad open.
- **Eén "+ Nieuw"-knop op de klantenlijst** met daarachter Rekening en Offerte.
  "Nieuwe rekening", "Nieuwe offerte" en "Bewerken" pasten samen net niet op één regel.
- **Kortere uitleg.** Bij de instellingen en de formulieren stonden lappen tekst van
  drie of vier regels. Die zijn teruggebracht tot wat je echt moet weten.

## 1.12.2

- **Een PDF openen vanuit de zijbalk van Home Assistant gaf "401: Unauthorized".**
  De rekening opende in een eigen browservenster, en dat venster hoort niet bij het
  paneel van Home Assistant — die liet het verzoek dus niet door. Vanuit de zijbalk
  opent een rekening, offerte of foto nu in hetzelfde venster. Op poort 8099 gaat er
  nog steeds een apart tabblad open, want daar werkte het al en blijft je lijst zo
  gewoon openstaan.
- **De status en de knoppen onderaan een kaart staan op een telefoon weer naast
  elkaar**: de status links, "Mailen" en de drie puntjes rechts. Ze stonden alle drie
  onder elkaar en dat maakte de kaarten onnodig lang. Past het samen niet op één
  regel, dan zakken de knoppen door maar blijven ze rechts uitgelijnd.

## 1.12.1

- **De app is nagelopen op een smal scherm.** Op een telefoon liepen een paar dingen
  buiten beeld: bedragen als "€ 1.407,75" braken middenin na het euroteken, in de
  klantenlijst stak het gefactureerde bedrag rechts de kaart uit, en op de klantpagina
  vielen de knoppen achter een rekening voorbij de rand. Dat staat nu allemaal netjes
  binnen de kaart.
- **Het menu achter de drie puntjes past nu ook op een klein toestel.** Stond er nog een
  knop naast de puntjes, dan begon het menu halverwege het scherm en liep de rechterkant
  eruit. Het opent nu over de volle breedte van de kaart.

## 1.12.0

- **Rustiger kaarten.** Op elke rekening stond een rij van acht knoppen en op elke
  offerte negen. Nu staat alleen de eerstvolgende stap er los — mailen bij een verse
  rekening, betaald bij een verzonden rekening, geaccepteerd bij een offerte die
  uitstaat — en zit de rest achter de drie puntjes rechts.
- **Zoeken.** Op de rekeningen, offertes en klanten zit een zoekveld: op nummer, naam,
  e-mailadres, telefoonnummer of adres. Losse woorden mogen uit verschillende velden
  komen, dus "jansen 2026-007" vindt precies die ene. Zoeken blijft binnen het filter
  dat je hebt gekozen.
- **Te laat betaald valt op.** Rekeningen die over hun vervaldatum zijn, krijgen een
  chip "Te laat", staan als bedrag apart in de balk bovenaan en hebben een eigen filter.
  Bij "Openstaand" staat voortaan de oudste bovenaan, want die wacht het langst.
- Op elke onbetaalde rekening staat nu naast de datum tot wanneer hij mag blijven staan.
- **Een rekening begint als concept en krijgt zijn nummer pas als hij vastligt** — bij het
  mailen, of met "Definitief maken" in het menu. Een concept dat je toch weggooit, laat zo
  geen gat achter in je nummering. Lukt het mailen niet, dan blijft hij concept, zodat je
  geen nummer kwijtraakt aan een mail die nooit is aangekomen. Op de PDF van een concept
  staat "CONCEPT" waar anders het nummer staat.
- **Deelbetalingen.** Via "Betalingen" in het menu boek je per keer een datum, een bedrag
  en een notitie — handig bij een aanbetaling of een klant die in termijnen betaalt. Is
  alles binnen, dan gaat de rekening vanzelf op betaald. In de lijst zie je hoeveel er al
  binnen is, en "Openstaand" bovenaan telt alleen nog wat er echt moet komen. Draai je
  "Betaald" terug, dan blijven je eigen boekingen staan.
- **Herinnering sturen.** Eén knop die de klant een vriendelijke mail stuurt met de
  rekening er nog eens bij. De app rekent uit hoeveel dagen de vervaldatum voorbij is,
  noemt alleen wat er nog openstaat en bedankt voor wat er al binnen is.
- **Aanbetaling vanuit een offerte.** Vul een percentage in en de app maakt daar een
  concept-rekening van. De offerte blijft staan, zodat je de rest later kunt factureren.
- **Kopiëren naar nieuwe rekening**, voor werk dat elke maand terugkomt: zelfde klant,
  zelfde regels, datum van vandaag.
- **Foto's en bonnetjes bij een klus.** Onderaan de kluspagina zet je foto's of bonnen
  neer, meerdere tegelijk. Vink je er een aan met "Meesturen", dan gaat die als bijlage
  mee zodra je de uren van die klus factureert en de rekening mailt. Verwijder je de klus,
  dan gaan de bestanden mee.
- **De klantpagina laat meer zien:** naast gefactureerd en openstaand nu ook wat er te
  laat is, wat er nog uitstaat aan offertes en hoeveel uren er nog te factureren zijn.
  Openstaand houdt rekening met deelbetalingen, en bij elke rekening staat een knop naar
  zijn betalingen.

- **Een account met wachtwoord voor poort 8099.** Tot nu toe kon iedereen in je netwerk
  zomaar bij je rekeningen. De eerste keer dat je de app in je browser opent, kies je nu
  een gebruikersnaam en een wachtwoord. Het wachtwoord staat gehasht in de database, je
  kunt dertig dagen ingelogd blijven, en na vijf mislukte pogingen gaat de deur een
  kwartier dicht. **Via de zijbalk van Home Assistant hoef je niet apart in te loggen** —
  daar zit de login van Home Assistant al voor. Wachtwoord wijzigen en uitloggen staan
  onder Instellingen.

- Twee opmaakfoutjes verholpen die in de browser aan het licht kwamen: de knoppen van
  de kaart eronder prikten dwars door een open menu heen, en het PDF-icoontje bij een
  bijlage stond onderstreept alsof het een kapotte link was.

### Onder de motorkap

- **Tests.** De app heeft nu een testset die de nummering, de urenberekening, het
  inlezen van CSV-bestanden en de PDF nakijkt. Draait automatisch bij elke wijziging.
- De code die de PDF tekent stond in één functie van ruim tweehonderd regels; die is
  opgesplitst in losse stukken per onderdeel van het vel. Aan de PDF zelf verandert
  niets — die is regel voor regel hetzelfde gebleven.
- De laatste resten van Tikkie zijn opgeruimd: de ongebruikte kolom verdwijnt uit
  bestaande databases en de documentatie noemt hem niet meer.

## 1.11.1

- Het akkoordvak onderaan de offerte is eruit. Onder de bedragen staat nu alleen nog
  de toelichting en de voetregel; tot wanneer de prijs geldt staat bovenaan naast het
  nummer en de datum.
- **Die geldigheid is nu een keuze.** Met het vinkje bij een offerte bepaal je of er een
  einddatum op komt. Laat je het uit, dan staat er niets over geldigheid op de PDF en
  ook niet in de mail aan de klant.

## 1.11.0

- **Offertes.** Een nieuw tabblad naast Rekeningen. Je maakt een offerte precies zoals
  een rekening — dezelfde regels voor materiaal en arbeid — met daarbij een datum tot
  wanneer de prijs geldt en een veld voor een toelichting. De PDF ziet eruit als de
  rekening, maar met een akkoordvak onderaan in plaats van een betaalstrook: de klant
  kan hem tekenen en terugsturen.
- Je legt vast wat de klant ervan vond (verzonden, geaccepteerd, afgewezen) en ziet in
  één oogopslag wat er nog uitstaat en wat er verlopen is.
- **Van offerte naar rekening met één knop.** De regels, de klant en het bedrag gaan
  mee; je komt in het bewerkscherm terecht zodat je nog iets kunt aanpassen voordat je
  verstuurt. De offerte blijft staan als vastlegging van wat er is afgesproken.
- Offertes hebben hun eigen nummerreeks (`OFF-2026-001`) en kunnen net als een rekening
  gemaild, gedownload en opnieuw gemaakt worden.
- **Klanten importeren uit een CSV-bestand.** Onder Klanten → Importeren lees je een
  export uit je oude boekhouding, Excel of Google Contacten in. Kolomkoppen worden
  herkend in meerdere schrijfwijzen (naam/klant/bedrijf, email/e-mail, telefoon/mobiel),
  puntkomma's, komma's en tabs werken alle drie, en staan postcode en plaats in aparte
  kolommen dan komen die onder het adres. Klanten die er al zijn worden overgeslagen,
  of bijgewerkt als je daarvoor kiest — een lege kolom wist dan niet wat je zelf had
  ingevuld.
- **Regels importeren uit een CSV-bestand.** Bij een rekening of offerte kun je een
  materiaallijst inlezen in plaats van alles over te typen. Dat gebeurt in je browser,
  dus je ziet de regels meteen staan en kunt ze nog aanpassen voordat je opslaat.
  Bedragen mogen met een komma of een punt, met of zonder eurotekens.
- Voor beide imports staat een voorbeeldbestand klaar om te downloaden.
- Een bedrag met een komma in een regel werd stilletjes overgeslagen; die regel telt nu
  gewoon mee.

## 1.10.8

- De meetpagina is weer verwijderd; die had zijn werk gedaan. Het versienummer blijft
  onderaan elke pagina staan, zodat je kunt zien of een update is doorgekomen.

## 1.10.7

- De compensatie voor het uitstekende datum- en tijdveld op de iPhone gebeurt nu door
  de breedte vooraf te verminderen, in plaats van door de rand en de marge naar het
  vakje eromheen te verplaatsen. Beide werken op het toestel, maar deze ziet er beter
  uit. De regel geldt alleen op iOS; andere browsers rekenen wél volgens `box-sizing`
  en houden gewoon de volle breedte.
- De correctie geldt nu voor **alle** datum- en tijdvelden in de app, dus ook de
  factuurdatum bij een nieuwe rekening — daar stak hij net zo goed uit.

## 1.10.6

- **De oorzaak van het uitstekende tijdveld gevonden, dankzij de meting op het toestel.**
  Het veld werd steeds precies 22 pixels te breed: 187 in een vak van 165, en eerder 360
  in een vak van 338. Die 22 zijn de marge van 10 pixels aan weerszijden plus 2 pixels
  rand. Safari op de iPhone telt die namelijk bóvenop de opgegeven breedte in plaats van
  erin, ook al staat `box-sizing: border-box` ingesteld. Daarom hielp geen enkele
  breedte-instructie. De rand en de marge zitten nu op het vakje eromheen en het veld
  zelf is kaal, zodat 100% ook echt 100% is. Aan de buitenkant ziet het er hetzelfde uit.
- De meetpagina test nu vier manieren naast elkaar en zegt welke jouw toestel
  respecteert, zodat dit niet meer op gissen aankomt.

## 1.10.5

- **Het uitstekende tijdveld op de iPhone is nu bij de wortel aangepakt.** Uit de meting
  op het toestel zelf bleek dat iOS zo'n veld 187 pixels breed maakte terwijl er 164
  beschikbaar was, en dat het zich niets aantrok van de opgegeven breedte. Van en Tot
  staan nu in een raster van twee kolommen van elk precies de helft; zo'n kolom kán niet
  breder worden dan die helft, hoe breed iOS de widget ook wil hebben. Daarbovenop mag
  een veld nooit meer buiten zijn eigen vak komen.
- Getest op negen schermbreedtes van 280 tot 430 pixels: overal staan Van en Tot naast
  elkaar en past alles binnen het vlak.
- De meetpagina toont nu ook de beschikbare ruimte en de breedte van elk vak, zodat te
  zien is of een veld te breed is of zijn vak.

## 1.10.4

- Het datumveld op de kluspagina rekte zich op een telefoon uit tot zo'n 330 pixels,
  met de datum eenzaam in het midden en het urental helemaal aan de rand. Het neemt nu
  de breedte die het nodig heeft.
- De waarde in een datum- of tijdveld staat links uitgelijnd, in één lijn met de
  notitie eronder. iOS zette die standaard in het midden.

## 1.10.3

- **Onderaan elke pagina staat nu welke versie er draait.** In Home Assistant is dat de
  versie die de Supervisor daadwerkelijk heeft geïnstalleerd, zodat je kunt zien of een
  update echt is doorgekomen — het wissen van je browsergegevens verandert daar namelijk
  niets aan.
- Nieuwe **meetpagina** (linkje naast het versienummer). Die meet op je eigen toestel hoe
  breed het datum- en tijdveld worden, of de pagina is ingezoomd en of er iets buiten zijn
  vlak steekt. Bedoeld om weergaveproblemen te kunnen naspeuren die alleen op een telefoon
  optreden en niet in een browser op een computer.

## 1.10.2

- **De eigenlijke oorzaak van het niet-passende tijdveld gevonden.** Safari op de iPhone
  zoomt de hele pagina in zodra je een veld aantikt waarvan de tekst kleiner is dan 16
  pixels. Onze velden stonden op 15, dus na één tik werd het scherm effectief 327 pixels
  breed in plaats van 430 — en in die kleinere ruimte paste de tijdwidget niet meer.
  Velden hebben op een aanraakscherm nu 16 pixels tekst, waardoor er niet meer wordt
  ingezoomd.
- De tijdvelden hebben geen vaste minimumbreedte meer. Zo'n ondergrens liet het veld
  juist krimpen tot onder zijn eigen inhoud; nu weigert de browser te krimpen voorbij
  wat het veld nodig heeft en wijkt "Tot" vanzelf naar een eigen regel. Dat werkt
  ongeacht hoe breed iOS die widget maakt en of je klok op 24 of 12 uur staat.

## 1.10.1

- Op een iPhone paste het veld **Tot** niet in de rij en stak het buiten het grijze blok
  uit. Safari geeft een tijd- of datumveld een eigen minimumbreedte die niet in een
  smalle kolom past. De rij is nu zo opgebouwd dat **Van** en **Tot** allebei de helft
  van de volle breedte krijgen — op een scherm van 430 pixels is dat 165 pixels per veld
  in plaats van 108. Past het echt niet, dan gaat Tot naar een eigen regel in plaats van
  buiten het blok te steken.
- De kolommen voor datum en tijd zijn ook op een groot scherm iets ruimer gemaakt.

## 1.10.0

De hele app is nagelopen op fouten, op de weergave op een telefoon en op
kwetsbaarheden. Wat daaruit kwam, is hier opgelost.

### Rechtgezet

- **Factuurnummers liepen terug na het verwijderen van een rekening.** Het volgende
  nummer werd geteld op het aantal rekeningen in plaats van op het hoogste nummer, dus
  na een verwijdering kreeg een nieuwe rekening een nummer dat al bestond — en omdat de
  PDF naar het nummer heet, werd de PDF van de oude rekening overschreven. Er wordt nu
  doorgeteld op het hoogste nummer. Staan er al dubbele nummers in je administratie, dan
  worden die bij de eerste start hersteld: de oudste houdt zijn nummer, de nieuwere
  krijgt een vrij nummer, en alle PDF's worden opnieuw getekend. Je krijgt daar een
  melding van te zien.
- **Een naam met een apostrof ('t Huys, d'Hondt) brak de bevestigingsvraag**, waardoor
  een klant of klus zonder enige vraag werd verwijderd zodra je op Verwijderen klikte.
- **Mislukt mailen gaf een lege foutpagina.** Nu krijg je te lezen wat er misgaat:
  server niet gevonden, wachtwoord geweigerd, afzender niet toegestaan, en zo verder.
  Bij "direct mailen na opslaan" blijft de rekening gewoon bewaard.
- **PDF's van verwijderde rekeningen bleven als los bestand achter.** Die gaan nu mee.
- **Een logo dat niet op de rekening getekend kan worden** (een HEIC-foto van een
  iPhone, een SVG) werd geaccepteerd waarna het logo stilletjes van de factuur verdween.
  Zo'n bestand wordt nu geweigerd met uitleg.
- **Dezelfde uren konden twee keer op een rekening.** Gefactureerde dagen worden nu
  vastgelegd bij die rekening: de keuzelijst toont alleen nog wat openstaat, en op de
  kluspagina zie je bij zo'n dag het rekeningnummer staan. Verwijder je de rekening, dan
  komen de uren weer vrij.
- Een klus hield een verwijderde klant vast; een rekening zonder regels kon worden
  aangemaakt; een onleesbare datum werd rauw opgeslagen. Alle drie opgelost.
- Bij het bewerken van een betaalde rekening verschijnt een waarschuwing.

### Op de telefoon

- De kopbalk was 101 pixels hoog en nam twee regels; nu 49 pixels op één regel.
- **Verwijderen lag vier pixels naast Betaald**, allebei 30 pixels hoog. Alle knoppen
  zijn nu minstens 44 pixels (de richtlijn van Apple en Google) en Verwijderen staat
  apart, aan de andere kant.
- Een gewerkte dag was een blok van zo'n 300 pixels; dat is gehalveerd. De kolomkoppen
  staan één keer boven de lijst in plaats van bij elke regel, en het kruisje om een dag
  te verwijderen staat niet meer verweesd op een eigen regel.

### Makkelijker

- Bovenaan de rekeningen staat wat er **openstaat** en wat er dit jaar is gefactureerd,
  met knoppen om te filteren op alles, openstaand of betaald.
- Uren worden **automatisch bewaard** zodra je een veld verlaat; je hoeft niet meer per
  dag op Opslaan te klikken.
- De Uren-tab toont hoeveel uur er in totaal nog niet gefactureerd is.
- Kies je een klus bij een nieuwe rekening, dan wordt de klant van die klus meteen
  ingevuld. Op de klantpagina staan nu ook zijn klussen.
- **Mailen vraagt om een bevestiging**, met het e-mailadres erbij.
- Op de rekening zelf staat nu "Rekening" in plaats van "Factuur".
- Periodes lezen korter: "10 – 12 aug 2026" in plaats van "10 aug 2026 t/m 12 aug 2026".

### Veiligheid

- Opdrachten van andere websites worden geweigerd: elk formulier krijgt een kenmerk mee
  dat gecontroleerd wordt. Zonder dat kon elke site die je bezocht in de achtergrond een
  rekening laten verwijderen, omdat poort 8099 geen wachtwoord heeft.
- Uploads zijn begrensd op 8 MB, zodat de opslag van Home Assistant niet vol te
  schrijven is via het logoveld.
- Flask, Werkzeug, waitress en reportlab zijn bijgewerkt. Daarmee zijn acht bekende
  kwetsbaarheden weg, waaronder twee in de webserver zelf.

## 1.9.0

- Nieuw tabblad **Uren**. Je maakt een klus aan (met eventueel een klant en een
  uurtarief) en houdt daar per dag bij hoelang je hebt gewerkt: datum, van-tot en een
  notitie voor jezelf. De uren worden vanzelf opgeteld; een eindtijd na middernacht
  telt gewoon door.
- Gewerkte dagen zijn direct in de lijst aan te passen of te verwijderen, en terwijl je
  tijden intikt zie je meteen hoeveel uur dat is.
- Klussen zijn af te ronden; afgeronde klussen zakken naar onderen maar blijven staan.
- Bij een rekening kies je onder **Regels** een klus om de uren toe te voegen. Er komt
  één arbeidsregel op met het totaal aantal uren maal het uurtarief — de losse dagen
  blijven op het Uren-tabblad en komen dus niet op de factuur. Vanaf een klus kun je met
  **Op rekening zetten** ook meteen een rekening beginnen.
- Een rekening die per ongeluk op betaald staat, zet je met **Toch niet betaald** weer
  open. Hij komt terug op de status van daarvoor: concept of verzonden.

## 1.8.0

- Onderaan elke rekening staat nu in kleine letters: "Deze factuur is vrijgesteld van btw
  i.v.m. particuliere levering van diensten."
- Rekeningen zijn opnieuw te maken nadat je je instellingen hebt gewijzigd. Per rekening
  met de knop **Vernieuwen**, of in één keer met **Alle rekeningen opnieuw maken** onderaan
  de instellingenpagina. Bedragen en regels blijven daarbij ongewijzigd; alleen je eigen
  gegevens, logo en IBAN worden bijgewerkt.
- De hele kaart van een rekening is nu een knop die de factuur opent; de losse knop
  **Bekijken** is daarmee vervallen. Hetzelfde geldt voor de klantenkaarten, die openen de
  klant. De knoppen op de kaart blijven gewoon werken.

## 1.7.0

- Nieuw tabblad **Klanten**. Je bewaart per klant naam, adres, e-mail, telefoon en een
  notitie voor jezelf. Per klant zie je hoeveel rekeningen er zijn, wat er in totaal is
  gefactureerd en wat er nog openstaat.
- Bij een nieuwe rekening kies je een bestaande klant uit een lijst; de gegevens worden
  dan vanzelf ingevuld. Vul je een onbekende klant in, dan wordt die standaard bewaard
  voor de volgende keer — dat vinkje kun je uitzetten voor een eenmalige klus.
- Vanaf een klantpagina start je met één klik een nieuwe rekening voor die klant, en de
  klantnaam in de rekeningenlijst linkt naar de klant.
- Bestaande rekeningen worden eenmalig omgezet: per klantnaam wordt een klant aangemaakt
  en de rekeningen worden eraan gekoppeld, inclusief adres en e-mailadres.
- Een klant verwijderen laat zijn rekeningen staan; alleen de koppeling verdwijnt. De
  naam op een al gemaakte rekening verandert niet mee als je de klant hernoemt.
- De pijltjes bij aantal en prijs lopen nu met hele stappen in plaats van met stapjes van
  een cent. Halve uren of centen typen kan nog gewoon.

## 1.6.0

- Arbeid kan nu op drie manieren op de rekening: **per uur**, **per dag** of als **vaste
  prijs voor de hele klus**. De velden passen zich aan je keuze aan: je vult uren met een
  uurtarief in, dagen met een dagtarief, of alleen een bedrag bij een vaste prijs.
- Op de factuur staat de eenheid achter het aantal (3 st, 2,5 u, 2 dg) en eronder waar
  het om gaat: Materiaal, Arbeid per uur, Arbeid per dag of Arbeid, vaste prijs.
- Bij een vaste prijs staat er geen aantal en geen tarief op de regel, alleen het bedrag.
- Bestaande arbeidsregels zijn automatisch omgezet naar arbeid per uur, want zo werden
  ze eerder gerekend.

## 1.5.0

- Rekeningen zijn nu aan te passen: naast elke rekening staat **Bewerken**, waarmee je
  klantgegevens, datum, betaalmethode en regels kunt wijzigen. Het factuurnummer en de
  status blijven staan, en de PDF wordt meteen opnieuw getekend.
- De regel "O.v.v." is van de betaalstrook gehaald.

## 1.4.0

- Nieuw ontwerp voor de rekening zelf: ruime opzet met een oranje bies langs de zijkant,
  je logo en naam bovenaan, en "Van" en "Voor" naast elkaar.
- Onderaan staat een betaalstrook, gescheiden door een stippellijn, met de IBAN, de
  tenaamstelling, het kenmerk en de vervaldatum. Het te betalen bedrag staat daarnaast
  in een omkaderd vak, zodat het niet over het hoofd te zien is.
- Rekeningen hebben nu een vervaldatum: veertien dagen na de factuurdatum.
- Bij contant afgerekende klussen heet de strook "Voldaan" en staan er geen
  bankgegevens op.
- Aantallen staan in Nederlandse notatie (1,5 in plaats van 1.5) en een lange
  omschrijving wordt netjes afgekapt in plaats van over de kolommen te lopen.
- Loopt de rekening over meerdere pagina's, dan herhaalt de vervolgpagina het
  factuurnummer en de kolomkoppen.

## 1.3.0

- De tenaamstelling van je bankrekening is nu een eigen instelling. Stond er eerst
  altijd je bedrijfsnaam bij "T.n.v.", nu kun je invullen op wiens naam de rekening
  echt staat. Laat je het leeg, dan blijft je eigen naam staan.
- Tikkie is eruit gehaald: de link uit de instellingen en de betaalmethode uit het
  formulier. Bestaande rekeningen die op Tikkie stonden, tonen voortaan gewoon je
  bankgegevens.
- Nieuwe knop **Bekijken** opent de rekening in een tabblad van je browser, zonder de
  PDF eerst te moeten downloaden. **Downloaden** blijft ernaast staan.
- Het tabblad **Nieuw** is uit de menubalk gehaald; de knop "+ Nieuwe rekening" op de
  rekeningenpagina doet hetzelfde.

## 1.2.0

- Compleet nieuwe interface in de vormgeving van Home Assistant zelf: kaarten in plaats
  van een tabel, HA's blauw en typografie, en een donkere variant die meegaat met de
  instelling van je systeem.
- Poort 8099 staat nu standaard open, zodat je de app gewoon in je browser kunt openen
  op `http://<ip-van-home-assistant>:8099`. Via de zijbalk van Home Assistant werkt hij
  ook nog steeds.
- Het invoerscherm telt het totaal mee terwijl je typt, regels zijn te verwijderen en
  worden op een telefoon onder elkaar gezet in plaats van in een smalle rij.
- Bedragen staan in Nederlandse notatie met een komma.

## 1.1.0

- Omgebouwd tot een volwaardige Home Assistant add-on repository: toe te voegen via
  **Add-on Store → Repositories** in plaats van handmatig kopiëren naar `/addons`.
- Gebouwd op de officiële Home Assistant base images (aarch64, amd64). `armv7` is
  vervallen: Home Assistant ondersteunt die architectuur niet meer sinds 2025.12.
- Ingress-ondersteuning: de app draait nu in het Home Assistant zijmenu, zonder dat er
  een poort open hoeft.
- Poort 8099 is standaard dicht en optioneel open te zetten.
- Draait achter waitress in plaats van de Flask ontwikkelserver.
- De sessiesleutel wordt eenmalig gegenereerd en bewaard in `/data` in plaats van een
  vaste standaardwaarde.
- Configureerbaar log-niveau.

## 1.0.0

- Eerste versie: rekeningen aanmaken met materiaal- en arbeidsregels, PDF genereren,
  per e-mail versturen, markeren als betaald.
