# Facturen App

Simpele rekeningen-app voor losse klussen. Geen BTW-administratie, geen KvK-koppeling:
materiaalkosten + arbeidsloon optellen, PDF maken en versturen. Vooraf een prijs
afgeven kan ook, met een offerte.

Installeren, bijwerken en back-ups staan in [DOCKER.md](DOCKER.md).

## Inloggen

De eerste keer dat je de app opent, vraagt hij je een **gebruikersnaam en wachtwoord**
te kiezen. Daarmee log je voortaan in. Vink je "Onthoud me op dit apparaat" aan, dan
blijf je dertig dagen ingelogd; laat je het uit, dan ben je eruit zodra je de browser
afsluit. Na vijf mislukte pogingen op rij gaat de deur een kwartier dicht, zodat
niemand in je netwerk rustig wachtwoorden kan blijven proberen.

Je wachtwoord wijzigen of uitloggen doe je onder **Instellingen → Inloggen**. Ben je
het kwijt, zie dan [Problemen oplossen](#problemen-oplossen).

Zet de app niet open naar internet. Van buitenaf gebruik je de VPN.

Het mailwachtwoord staat leesbaar in de database in `data`, want de app moet ermee
kunnen inloggen bij je mailserver. Gebruik daarom een **app-specifiek wachtwoord** en
niet je gewone wachtwoord: zo'n wachtwoord kun je later intrekken zonder dat je verder
iets kwijtraakt.

## Eerste gebruik

1. Kies eerst een gebruikersnaam en wachtwoord; zie [Inloggen](#inloggen) hierboven.
2. Ga naar **Instellingen** in de app: vul naam, adres en IBAN in. Upload je logo.
3. Voor automatisch mailen: vul de SMTP-gegevens in. Voor Gmail gebruik je een
   [app-wachtwoord](https://myaccount.google.com/apppasswords), niet je normale
   wachtwoord.
4. Ga naar **Nieuw** om een rekening te maken: klant kiezen of nieuwe gegevens invullen,
   regels voor materiaal en arbeid, betaalmethode kiezen. Kies je een bestaande klant,
   dan klappen de detailvelden in; met **Gegevens bewerken** zet je ze weer open. De
   regels zelf staan ook compact: één rij per regel, tik om te bewerken. Bij opslaan
   wordt automatisch een PDF gegenereerd.
5. Wil je eerst een prijs afgeven, begin dan onder **Offertes**. Zegt de klant ja, dan
   maak je er met één knop een rekening van.
6. Heb je je klanten al ergens anders staan, dan lees je ze in één keer in onder
   **Klanten → Importeren**.

## Concept, definitief en betaald

Een nieuwe rekening is eerst een **concept**. Hij heeft dan nog geen nummer: bovenaan de
PDF staat "CONCEPT" en in de lijst "nog geen nummer". Zo laat een rekening die je toch
niet verstuurt geen gat achter in je nummering — handig, want een boekhouding hoort een
doorlopende reeks te hebben.

Het nummer komt er zodra de rekening vastligt. Dat gebeurt met **Definitief maken**
in het menu als je hem zelf uitprint of appt, of pas als een **mail** door de
mailserver is aangenomen. Op **Mail controleren** zie je al welk nummer hij zou
krijgen, ook op de PDF. Dat nummer is dan nog voorlopig: lukt het mailen niet, dan
blijft hij concept en komt het nummer weer vrij. Je raakt geen nummer kwijt aan een
mail die nooit is aangekomen.

Opslaan van de rekening of de offerte stuurt zelf geen mail. Met **Mailen** zie je
eerst wat er weggaat: het onderwerp, de tekst, de PDF en de bonnetjes die bij deze
rekening horen. Je kunt één eigen zin toevoegen; die komt direct na de aanhef. Pas
als je op **Mail versturen** drukt, gaat de mail de deur uit. Een herinnering gaat
door hetzelfde scherm.

Op elke rekening staan de knoppen die je op dat moment waarschijnlijk nodig hebt. De rest
zit achter de **drie puntjes** rechts op de kaart: bekijken, bewerken, downloaden,
kopiëren, betalingen, herinnering, PDF vernieuwen en verwijderen.

### Betalingen bijhouden

Is de rekening in één keer voldaan, dan druk je op **Betaald** en ben je klaar. Betaalt
de klant in termijnen, of heb je vooraf een deel gekregen, kies dan **Betalingen** in het
menu. Daar boek je per keer een datum, een bedrag en een notitie. Zodra alles binnen is,
gaat de rekening vanzelf op betaald; haal je een boeking weg, dan gaat hij weer open.

In de lijst zie je bij zo'n rekening staan hoeveel er al binnen is, en bovenaan de pagina
telt **Openstaand** alleen nog wat er echt moet komen.

### Als er niet betaald wordt

Elke rekening heeft zijn eigen **vervaldatum**, net als de geldigheid bij een offerte:
een datumveld met een vinkje. Staat het vinkje aan, dan is de standaard veertien dagen na
de factuurdatum; haal je hem weg, dan komt er geen einddatum op de PDF, in de lijst of in
de herinneringsmail.

Rekeningen waarvan de vervaldatum voorbij is, krijgen een chip **Te laat** en staan apart
in de balk bovenaan, met een eigen filter. Zonder termijn op de rekening komt die chip er
niet. Bij **Openstaand** staat de langst wachtende rekening bovenaan.

Met **Herinnering sturen** in het menu open je hetzelfde controlescherm als bij mailen.
Je ziet de tekst (openstaand bedrag, en of de termijn voorbij is) en de PDF, en pas
daarna gaat de mail weg. Is er al een deel binnen, dan bedankt de mail daar netjes voor.
Bonnetjes die op deze rekening staan en op meesturen staan, gaan ook bij de herinnering
mee; notitiefoto's nooit.

Op **Vandaag** staat bij elke rekening die te laat is **Herinnering sturen**. Tik je
erop, dan kom je op hetzelfde controlescherm. Na een verstuurde herinnering staat er
een week lang alleen wanneer je hem stuurde, zodat je niet elke dag dezelfde vraag
krijgt; daarna stelt de app een nieuwe voor.

### Terugkerend werk

Doe je elke maand hetzelfde bij dezelfde klant, kies dan **Kopiëren naar nieuwe rekening**
in het menu. Je krijgt een nieuw concept met dezelfde klant en dezelfde regels, met de
datum van vandaag. De koppeling met een klus gaat niet mee: die uren staan al op de
rekening waarvan je kopieert.

## Zoeken

Op de rekeningen, de offertes en de klanten staat een zoekveld. Je zoekt op nummer, naam,
e-mailadres, telefoonnummer of adres. Losse woorden hoeven niet in hetzelfde veld te
staan, dus `jansen 2026-007` vindt precies die ene rekening. Heb je een filter aanstaan,
dan blijft het zoeken binnen dat filter.

## Offertes

Onder het tabblad **Offertes** geef je vooraf een prijs af. Het formulier is hetzelfde
als bij een rekening — dezelfde regels voor materiaal en arbeid — met twee extra velden:

- **Geldig tot**: tot wanneer de prijs geldt, bovenaan naast het nummer en de datum.
  Staat standaard op dertig dagen na de offertedatum. In de lijst zie je welke offertes
  verlopen zijn. Wil je er geen einddatum bij, haal dan het vinkje eronder weg: dan komt
  er niets over geldigheid op de PDF en ook niet in de mail aan de klant.
- **Toelichting**: wat er wel en niet bij de prijs zit, hoe lang het werk duurt, dat
  soort dingen. Komt onder de bedragen op de PDF.

De PDF ziet eruit als je rekening, maar zonder de betaalstrook onderaan: er valt nog
niets te betalen. Mailen, downloaden en opnieuw maken werkt net als bij een rekening.
Offertes hebben hun eigen nummers, met `OFF-` ervoor.

Wat de klant ervan vindt leg je vast met **Geaccepteerd** of **Afgewezen**. Zegt de klant
ja, dan maak je er met **Naar rekening** in één klik een rekening van: de klant, de regels
en het bedrag gaan mee. Je komt in het bewerkscherm terecht, zodat je nog iets kunt
aanpassen voordat je hem verstuurt. De offerte zelf blijft staan als vastlegging van wat
er is afgesproken, met een link naar de rekening die eruit is gekomen.

### Een deel vooraf

Moet je eerst materiaal inkopen, kies dan **Aanbetaling in rekening brengen** in het menu
van de offerte. Je vult een percentage in — dertig is de standaard — en de app maakt daar
een concept-rekening van met één regel erop. Wat dat in euro's is, zie je meteen terwijl
je typt. De offerte blijft gewoon staan, zodat je de rest later kunt factureren.

## Uit een CSV-bestand inlezen

### Klanten

Onder **Klanten → Importeren** lees je in één keer een hele klantenlijst in, bijvoorbeeld
een export uit je oude boekhouding, uit Excel of uit Google Contacten. Zet de kopjes op de
eerste regel; puntkomma's, komma's en tabs worden alle drie herkend.

Alleen een kolom **naam** is verplicht. De app herkent dezelfde kolom onder verschillende
namen — `naam`, `klant`, `bedrijf` of `name`; `email`, `e-mail` of `mail`; `telefoon`,
`mobiel` of `phone`. Staan postcode en plaats in aparte kolommen, dan komen die onder het
adres te staan.

Klanten die er al zijn worden overgeslagen. Wil je ze bijwerken met wat er in het bestand
staat, zet dan het vinkje aan; een lege kolom wist dan niet wat je zelf had ingevuld. Na
afloop zie je hoeveel klanten erbij zijn gekomen, zijn bijgewerkt en zijn overgeslagen.
Er staat een voorbeeldbestand klaar om te downloaden.

### Regels van een rekening of offerte

Bij **Regels** kun je een CSV-bestand kiezen in plaats van alles over te typen — handig
bij een materiaallijst of een bon van de groothandel. Kopjes: **omschrijving**,
**aantal**, **prijs** en eventueel **soort** (`materiaal`, `uur`, `dag` of `vaste prijs`).
Bedragen mogen met een komma of een punt, met of zonder euroteken.

Het bestand wordt in je browser gelezen en niet naar de app gestuurd: de regels
verschijnen meteen in het formulier (eerst als compacte rijen; tik om te bewerken), je
kunt ze nog aanpassen en pas als je opslaat komen ze op de rekening. Zit er iets niet
goed bij, dan haal je die regel met het kruisje weg.

## Uren bijhouden

Onder het tabblad **Uren** maak je een klus aan, bijvoorbeeld "badkamer Voorbeeldstraat". Geef
er eventueel een klant en een uurtarief bij. Op de kluspagina zet je per gewerkte dag een
regel neer: de datum, van hoe laat tot hoe laat en een notitie voor jezelf. De uren worden
opgeteld; werk je door tot na middernacht, dan telt dat gewoon door. Bovenaan staat wat
die uren opleveren, en daarnaast het totaal van de bonnen: de som van de aankopen bij
deze klus, het bedrag dat je op de rekening terugkrijgt.

Wat je invult wordt vanzelf bewaard zodra je uit een veld klikt; je hoeft er niet apart
op Opslaan te drukken.

Ga je de klus factureren, kies hem dan bij een nieuwe rekening onder **Regels** bij "Uren
van een klus toevoegen". In die lijst staan alleen klussen van de klant op de rekening;
heeft de rekening nog geen klant, dan alleen klussen zonder klant. Er komt één arbeidsregel
op de rekening met het aantal uren maal
het uurtarief. De losse dagen en je notities blijven op het Uren-tabblad en komen dus niet
op de rekening te staan. Vanaf de kluspagina kan het ook andersom, met de knop **Op
rekening zetten**.

Uren die op een rekening staan, tellen daarna niet meer mee: in de keuzelijst zie je
alleen nog wat openstaat, en bij zo'n dag staat het rekeningnummer. De app markeert
alleen hele dagen die in het aantal uur op de regel passen, van oud naar nieuw. Een
regel van € 0 zet niets vast. Verwijder je de rekening, dan komen de uren vrij; haal
je hem terug uit de prullenbak, dan hangen ze weer aan die rekening, zodat je ze niet
per ongeluk een tweede keer factureert.

Een klus die klaar is zet je op afgerond. Hij zakt dan naar onderen in de lijst, maar de
uren blijven bewaard.

### Foto's en bonnetjes

Onderaan de kluspagina zet je foto's en bonnetjes neer: een bon van de groothandel, een
foto van hoe het eruitzag voordat je begon, of van het eindresultaat. Meerdere tegelijk
kiezen mag; JPG, PNG, HEIC en PDF worden geaccepteerd, samen hooguit 32 MB per keer.
Een HEIC-foto van een iPhone wordt wel bewaard, maar de app kan er geen voorbeeld van
tonen en hem niet op de rekening tekenen. Gebruik daarvoor JPG of PNG. Op de iPhone:
Instellingen → Camera → Formaten → Meest compatibel.

Een bon die op de rekening staat, gaat als bijlage mee met de mail. Op het mailscherm
kun je hem nog weglaten. De rest blijft alleen voor jezelf.

De bestanden staan in `data` en gaan mee in de nachtelijke back-up. Verwijder je de
klus, dan gaan ze mee.

### Scans vanaf de iPhone

Het bestandskeuzescherm van Safari heeft geen «Scan documenten». In de Opdrachten-app
maak je daarom een opdracht «Naar Facturen» die in het deelpaneel staat («Toon in
deelpaneel»). Die stuurt elke scan apart naar
`http://192.168.1.70:8099/api/scans` (het adres staat ook onder Instellingen). Een
adres op internet is daar niet voor nodig: thuis is het het adres op je eigen netwerk, en onderweg
hetzelfde adres zodra de VPN aanstaat.

Zet bij Ontvang pdf’s, bestanden, afbeeldingen en URL’s aan. Notities stuurt het
bestand zelf; een factuur uit een andere app komt vaak als link of als los blad,
en die valt anders buiten de opdracht.

Zet om de scan heen «Herhaal voor elk onderdeel», over de invoer van de opdracht, en
stop bij «Stop herhalen». Eerst «Maak PDF» (in de lijst ook «Maak pdf aan»), van
«Herhaal onderdeel»: daar maakt de iPhone zelf een echt pdf-bestand van, ook als
het deelpaneel alleen een link of een plaatje meegaf. Daarna «Haal inhoud van URL
op», tik op «Toon meer» en zet de methode op POST. Voeg een koptekst `Authorization`
toe met als waarde `Bearer <code>`. Bij «Vraag om hoofdtekst» kies je Bestand, en
als waarde de uitkomst van «Maak PDF». Dan is de scan zelf de inhoud, zonder
veldnaam.

Lukt Bestand niet, kies dan Formulier (op de iPhone soms «Vorm»). Het veld heet
`bestand` en het type is Bestand. Alleen een tekstveld, zonder het bestand erin,
komt aan als «geen bestand». De waarde is weer de uitkomst van «Maak PDF». Eén
bestand per verzoek.

Komt er een link binnen in plaats van een bestand, dan zegt de app dat. Die link
wordt niet opgehaald.

De code en de stappen staan bij Instellingen, onder iPhone-scans. De code zie je één
keer, zolang die pagina open is, en je kunt hem daar kopiëren. Een binnengekomen scan
staat onder Scans. Daar maak je er een bon of een notitie van, of je verwijdert hem.
Heb je de bon al als bestand, bijvoorbeeld uit een mail of op je computer, dan zet
je hem met **Uploaden** op dezelfde pagina in de inbox. Hij wordt dan net zo gelezen.
PDF, JPG, PNG en HEIC mogen, per bestand hooguit 25 MB, samen iets minder dan 100 MB,
en hooguit 20 bestanden per keer. De aanvraag eromheen telt mee, dus houd een
beetje ruimte over.

Kies je **Scan als bon**, dan staan de materialen al ingevuld, met de prijzen zoals
op de bon. Vindt de lezer personeelskorting op de bon, dan staat onder de materialen
het veld **Personeelskorting (%)** met het percentage. Dat kun je aanpassen of leeg
maken. Het totaal rekent meteen mee, en bij bewaren gaat het percentage van de prijs
van elk materiaal af. Samen zijn de materialen dan precies wat je betaald hebt; een
cent verschil door het afronden komt op het duurste product van één stuk. Andere
kortingen verschillen per product en zitten al in de nettoprijs op de bon.

## De klantpagina

Klik op een klant en je ziet alles van die klant bij elkaar: hoeveel er in totaal is
gefactureerd, wat er nog openstaat, of er rekeningen over hun vervaldatum zijn, hoeveel er
nog uitstaat aan offertes en hoeveel uren er nog te factureren zijn. Daaronder staan zijn
klussen, zijn offertes en zijn rekeningen, elk met de knoppen die daarbij horen.

## Data en back-up

Alle data (database, PDF's, logo, bijlagen en scans) staat in de map `data`. Die
overleeft updates en herstarts.

`backup.py` maakt elke nacht een back-up terwijl de app gewoon doorwerkt, en je
Mac haalt de archieven op als tweede kopie. Hoe je dat aanzet en terugzet staat in
DOCKER.md, hoofdstuk 3.

## Problemen oplossen

**De app start niet.** Kijk op de Pi in de log:
`docker compose logs --tail 50 facturen`. Zet `LOG_LEVEL=debug` in `.env` voor meer
detail.

**Mailen lukt niet.** De app zegt zelf wat er misgaat — server niet gevonden, wachtwoord
geweigerd, afzender niet toegestaan — in de gele balk bovenaan. Controleer host, poort
(587 of 465) en of je een app-wachtwoord gebruikt in plaats van je gewone
wachtwoord. Voor iCloud is de server `smtp.mail.me.com` en moet het afzenderadres bij je
iCloud-account horen.

**Ik ben mijn wachtwoord kwijt.** Op de Pi, in de map van de app:
`docker compose exec facturen wachtwoord-herstellen`. Zie DOCKER.md.

**"Deze opdracht kwam niet van de app zelf."** Je hebt een pagina gebruikt die al heel
lang openstond, of de app is tussendoor herstart. Ververs de pagina en probeer het
opnieuw. Hetzelfde gebeurde als je wisselde tussen deze app en Mijn Overzicht: die
draaien op dezelfde computer en de browser houdt hun cookies niet uit elkaar. Vanaf
1.41.1 heeft deze app een eigen sessie. Na het bijwerken log je één keer opnieuw in.

**De pagina laadt niet in je browser.** Typ het adres voluit inclusief `http://` en met
een schuine streep aan het eind: `http://192.168.1.70:8099/`. Browsers maken een
ingetypt adres tegenwoordig vaak automatisch `https://`, en daar luistert de app niet
op — je krijgt dan een lege pagina zonder duidelijke foutmelding.

## Belangrijk

Dit is geen fiscaal geldige factuur zolang er geen KvK-inschrijving achter zit. Voor
incidentele bijverdiensten is dat meestal geen probleem, maar bij structurele inkomsten
moet je dit opgeven bij de Belastingdienst als resultaat uit overige werkzaamheden.
