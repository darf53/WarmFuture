"""Build en/index.html and fr/index.html from the Dutch index.html.

Usage (from the repository root):  python3 tools/build_translations.py

Every visible Dutch string must have an entry in T below. The script prints
any string it could not translate, so new Dutch copy is never silently left
untranslated.
"""
import re, sys, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'index.html')
# NL -> (EN, FR). Keys are whitespace-normalised Dutch strings.
T = {
# head
"Warm Future · Vandaag je ketel onderhouden, morgen klaar voor de overstap": ("Warm Future · Your boiler serviced today, ready to switch tomorrow", "Warm Future · Votre chaudière entretenue aujourd'hui, prêt à changer demain"),
"Warm Future neemt je verplichte ketelonderhoud over en bereidt je overstap van gas voor: een plan op maat met een eerlijke rekening. Gaat je ketel stuk, dan schakel je binnen 24 uur over. Nu in Gent.": ("Warm Future takes over your mandatory boiler service and prepares your switch away from gas: a tailored plan with an honest calculation. If your boiler breaks, you switch within 24 hours. Now in Ghent.", "Warm Future reprend l'entretien obligatoire de votre chaudière et prépare votre sortie du gaz : un plan sur mesure, avec un calcul honnête. Si votre chaudière tombe en panne, vous changez en 24 heures. Maintenant à Gand."),
"Warm Future · Klaar voor de overstap van gas": ("Warm Future · Ready to switch away from gas", "Warm Future · Prêt à sortir du gaz"),
"Gaat je ketel stuk? Dan schakel je binnen 24 uur over, zonder paniek. Transitieplan, voorbereiding en ondersteuning in Gent.": ("Boiler broken? Switch within 24 hours, without panic. Transition plan, preparation and support in Ghent.", "Chaudière en panne ? Vous changez en 24 heures, sans panique. Plan de transition, préparation et accompagnement à Gand."),
# header
"Warm Future, naar boven": ("Warm Future, back to top", "Warm Future, retour en haut"),
"Hoofdmenu": ("Main menu", "Menu principal"),
"Taal": ("Language", "Langue"),
"Hoe het werkt": ("How it works", "Comment ça marche"),
"De open rekening": ("The open calculation", "Le calcul transparent"),
"Over ons": ("About us", "Qui sommes-nous"),
"Vragen": ("FAQ", "Questions"),
"Vraag info aan": ("Request info", "Demander des infos"),
# hero
"Nu van start in Gent": ("Now launching in Ghent", "Lancement à Gand"),
"Vandaag onderhouden we je gasketel.": ("Today we service your gas boiler.", "Aujourd'hui, nous entretenons votre chaudière."),
"Morgen": ("Tomorrow,", "Demain,"),
"ben je klaar voor de overstap.": ("you're ready to switch.", "vous êtes prêt à sortir du gaz."),
"Warm Future neemt je verplichte ketelonderhoud over en bereidt intussen je overstap van gas voor: een plan op maat van jouw woning, met een eerlijke rekening. Begeeft je ketel het? Dan liggen plan en prijs klaar en schakel je": ("Warm Future takes over your mandatory boiler service and, in the meantime, prepares your switch away from gas: a plan tailored to your home, with an honest calculation. Boiler gives up? Then the plan and price are ready and you switch", "Warm Future reprend l'entretien obligatoire de votre chaudière et prépare en parallèle votre sortie du gaz : un plan sur mesure pour votre logement, avec un calcul honnête. Votre chaudière lâche ? Le plan et le prix sont prêts, et vous changez"),
"binnen 24 uur": ("within 24 hours", "en 24 heures"),
"over. Zonder paniek, en zonder opnieuw vast te zitten aan gas.": (". No panic, and no getting locked into gas again.", ". Sans panique, et sans vous retrouver à nouveau coincé avec le gaz."),
"Vraag vrijblijvend info aan": ("Request info, no strings attached", "Demander des infos sans engagement"),
"Hoe werkt het?": ("How does it work?", "Comment ça marche ?"),
"Geen verplichting om nu over te stappen": ("No obligation to switch now", "Aucune obligation de changer maintenant"),
"Geen verkooppraatje, wel cijfers voor jouw huis": ("No sales pitch, just figures for your home", "Pas de discours de vente, des chiffres pour votre maison"),
"Eén vast aanspreekpunt": ("One dedicated contact", "Un interlocuteur unique"),
"Voorbeeld: zo verloopt een panne met Warm Future": ("Example: a breakdown with Warm Future", "Exemple : une panne avec Warm Future"),
"Voorbeeld: rijwoning in Gentbrugge": ("Example: terraced house in Gentbrugge", "Exemple : maison de rangée à Gentbrugge"),
"Overstap voorbereid ✓": ("Switch prepared ✓", "Transition préparée ✓"),
"Dinsdag 07:12, ketel in storing": ("Tuesday 07:12, boiler fault", "Mardi 7h12, chaudière en panne"),
"Buiten is het 2°C. Geen verwarming, geen warm water.": ("It's 2°C outside. No heating, no hot water.", "Il fait 2°C dehors. Pas de chauffage, pas d'eau chaude."),
"Eén telefoontje naar je vaste contact": ("One call to your dedicated contact", "Un seul appel à votre interlocuteur"),
"Ochtend": ("Morning", "Matin"),
"Plan en afgesproken prijs liggen al klaar": ("Plan and agreed price are already in place", "Le plan et le prix convenu sont déjà prêts"),
"Middag": ("Afternoon", "Après-midi"),
"Erkende installateur aan de slag": ("Certified installer gets to work", "Un installateur agréé se met au travail"),
"Binnen 24 uur": ("Within 24 hours", "En 24 heures"),
"Weer warm, nu zonder gas": ("Warm again, now without gas", "De nouveau au chaud, sans gaz"),
"Geen gasketel onder druk, geen 15 tot 20 jaar extra aan gas vast.": ("No gas boiler bought under pressure, no extra 15 to 20 years locked into gas.", "Pas de chaudière au gaz achetée dans l'urgence, pas 15 à 20 ans de plus avec le gaz."),
# problem
"Het probleem": ("The problem", "Le problème"),
"Gas gaat eruit. Maar niemand weet wanneer.": ("Gas is on its way out. But nobody knows when.", "Le gaz va disparaître. Mais personne ne sait quand."),
"Er is geen einddatum voor gas in bestaande woningen. Dus wachten we tot de ketel stuk gaat. En dan heb je een paar koude dagen om een beslissing van twintig jaar te nemen.": ("There is no end date for gas in existing homes. So we wait until the boiler breaks. And then you have a few cold days to make a twenty-year decision.", "Il n'y a pas de date de fin du gaz pour les logements existants. Alors on attend que la chaudière tombe en panne. Et vous avez quelques jours de froid pour prendre une décision qui vous engage pour vingt ans."),
"Panne = gas voor gas": ("Breakdown = gas for gas", "Panne = gaz pour gaz"),
"Bij een panne plaatst de technieker gewoon weer een gasketel. Alternatieven komen niet eens ter sprake. Je zit opnieuw 15 tot 20 jaar vast aan gas.": ("When it breaks down, the technician simply installs another gas boiler. Alternatives never even come up. You're locked into gas for another 15 to 20 years.", "En cas de panne, le technicien installe simplement une nouvelle chaudière au gaz. Les alternatives ne sont même pas évoquées. Vous voilà repartis pour 15 à 20 ans de gaz."),
"“Dat kan niet in mijn huis”": ("“That won't work in my house”", "« Ce n'est pas possible chez moi »"),
"“Je moet diep boren.” “Dat kost €40.000.” “Niet in een Gentse rijwoning.” Wat de overstap tegenhoudt, zijn vaak overtuigingen die nooit voor jouw woning zijn nagerekend.": ("“You have to drill deep.” “That costs €40,000.” “Not in a Ghent terraced house.” What holds people back is often beliefs that were never checked for their own home.", "« Il faut forer profondément. » « Ça coûte 40 000 €. » « Pas dans une maison de rangée gantoise. » Ce qui freine, ce sont souvent des idées reçues jamais vérifiées pour votre logement."),
"Elk cijfer voelt gekleurd": ("Every figure feels biased", "Chaque chiffre semble orienté"),
"Installateurs spreken elkaar tegen, verkopers duwen hun eigen product en premies veranderen elk jaar. Wie geeft je een eerlijk antwoord voor jouw huis?": ("Installers contradict each other, sellers push their own product and subsidies change every year. Who gives you an honest answer for your home?", "Les installateurs se contredisent, les vendeurs poussent leur propre produit et les primes changent chaque année. Qui vous donne une réponse honnête pour votre maison ?"),
"van de Vlaamse woningen is klaar voor een warmtepomp": ("of Flemish homes are ready for a heat pump", "des logements flamands sont prêts pour une pompe à chaleur"),
"heeft er vandaag effectief een": ("actually have one today", "en ont réellement une aujourd'hui"),
"Europa legt een CO₂-prijs op brandstof voor verwarming (ETS2)": ("Europe puts a CO₂ price on heating fuel (ETS2)", "L'Europe instaure un prix du CO₂ sur les combustibles de chauffage (ETS2)"),
"“De vraag is niet óf je overstapt, maar of je dat doet op jouw moment, of op het moment dat je ketel kiest.”": ("“The question isn't whether you'll switch, but whether you do it at a moment you choose, or at the moment your boiler chooses.”", "« La question n'est pas de savoir si vous allez changer, mais si vous le ferez au moment que vous choisissez, ou à celui que votre chaudière choisira. »"),
# how
"Zo werkt het": ("How it works", "Comment ça marche"),
"Van ketelonderhoud tot overstap: één partner": ("From boiler service to switch: one partner", "De l'entretien de la chaudière à la transition : un seul partenaire"),
"Je ketel moet toch om de twee jaar onderhouden worden. Wij maken van dat bezoek het startpunt van je overstap. Zolang je ketel goed werkt, blijft hij gewoon draaien.": ("Your boiler has to be serviced every two years anyway. We turn that visit into the starting point of your switch. As long as your boiler works well, it simply keeps running.", "Votre chaudière doit de toute façon être entretenue tous les deux ans. Nous faisons de cette visite le point de départ de votre transition. Tant que votre chaudière fonctionne bien, elle continue simplement de tourner."),
"Stap 1 · Vandaag": ("Step 1 · Today", "Étape 1 · Aujourd'hui"),
"We onderhouden je ketel": ("We service your boiler", "Nous entretenons votre chaudière"),
"We nemen het wettelijk verplichte onderhoud van je gasketel over, en doen meteen meer.": ("We take over the legally required service of your gas boiler, and do more while we're there.", "Nous reprenons l'entretien légalement obligatoire de votre chaudière au gaz, et nous en faisons plus."),
"Erkend onderhoud en attest": ("Certified service and certificate", "Entretien agréé et attestation"),
"Lichte energie-audit bij elk bezoek": ("Light energy audit at every visit", "Audit énergétique léger à chaque visite"),
"Snelle winst: bv. je aanvoertemperatuur van 70 naar 55°C bespaart tot ~13% op je verwarmingsgas": ("Quick wins: e.g. lowering your flow temperature from 70 to 55°C saves up to ~13% of your heating gas", "Gains rapides : p. ex. passer la température de départ de 70 à 55°C économise jusqu'à ~13 % de gaz de chauffage"),
"Stap 2 · Voorbereiden": ("Step 2 · Prepare", "Étape 2 · Préparer"),
"Je persoonlijk overstapplan": ("Your personal switch plan", "Votre plan de transition personnel"),
"Een plan voor jouw woning, niet voor een gemiddeld huis. Met cijfers die je zelf kunt nagaan.": ("A plan for your home, not for an average house. With figures you can check yourself.", "Un plan pour votre logement, pas pour une maison moyenne. Avec des chiffres que vous pouvez vérifier vous-même."),
"Wat er moet gebeuren, en in welke volgorde": ("What needs to be done, and in which order", "Ce qu'il faut faire, et dans quel ordre"),
"Gas en alternatief naast elkaar, met de volledige rekening": ("Gas and the alternative side by side, with the full calculation", "Gaz et alternative côte à côte, avec le calcul complet"),
"Vanaf welk jaar de overstap zichzelf terugbetaalt": ("The year from which the switch pays for itself", "L'année à partir de laquelle la transition est rentable"),
"Stap 3 · Overstappen": ("Step 3 · Switch", "Étape 3 · Changer"),
"Klaar wanneer jij het bent": ("Ready when you are", "Prêt quand vous l'êtes"),
"Jij kiest het moment. Of je ketel kiest het voor jou, en dan zijn we er snel.": ("You choose the moment. Or your boiler chooses it for you, and then we're there fast.", "Vous choisissez le moment. Ou votre chaudière le choisit pour vous, et nous intervenons rapidement."),
"Plan en afgesproken prijs liggen klaar": ("Plan and agreed price are ready", "Le plan et le prix convenu sont prêts"),
"Bij een panne: binnen 24 uur overgeschakeld": ("If it breaks down: switched within 24 hours", "En cas de panne : transition en 24 heures"),
"Wij regelen installateurs, premies en papierwerk": ("We handle installers, subsidies and paperwork", "Nous gérons installateurs, primes et paperasse"),
# promise
"24u": ("24h", "24h"),
"van panne tot warm": ("from breakdown to warm", "de la panne au confort"),
"Onze belofte": ("Our promise", "Notre promesse"),
"Gaat je ketel stuk? Binnen 24 uur ben je over.": ("Boiler broken? You're switched within 24 hours.", "Chaudière en panne ? Transition faite en 24 heures."),
"Omdat plan, toestel en prijs vooraf zijn afgesproken, hoef je op de dag zelf niets meer te beslissen. Geen gas voor gas onder druk, geen weken in de kou.": ("Because the plan, the system and the price are agreed in advance, there's nothing left to decide on the day itself. No gas for gas under pressure, no weeks in the cold.", "Comme le plan, l'appareil et le prix sont convenus à l'avance, vous n'avez plus rien à décider le jour même. Pas de gaz pour gaz dans l'urgence, pas de semaines dans le froid."),
"Ik wil klaar zijn": ("I want to be ready", "Je veux être prêt"),
# open sum
"Geen verkooppraatje. Gewoon de rekening, voor jouw huis.": ("No sales pitch. Just the numbers, for your home.", "Pas de discours de vente. Juste le calcul, pour votre maison."),
"Je stapt pas over als het voor jou klopt. Daarom leggen we beide scenario's naast elkaar: gas houden of overstappen. Met de echte cijfers van jouw woning, niet met gemiddelden.": ("You only switch when it makes sense for you. That's why we put both scenarios side by side: keep gas or switch. With the real figures for your home, not averages.", "Vous ne changez que si c'est intéressant pour vous. C'est pourquoi nous comparons les deux scénarios : garder le gaz ou changer. Avec les vrais chiffres de votre logement, pas des moyennes."),
"Cijfers die je zelf kunt nagaan": ("Figures you can check yourself", "Des chiffres que vous pouvez vérifier"),
"Op basis van je eigen verbruik en je eigen woning.": ("Based on your own consumption and your own home.", "Sur la base de votre propre consommation et de votre logement."),
"Ook als het antwoord “nog niet” is": ("Even if the answer is “not yet”", "Même si la réponse est « pas encore »"),
"Dan krijg je een route: wat eerst moet gebeuren om wél klaar te zijn.": ("Then you get a route: what needs to happen first to get ready.", "Vous recevez alors un parcours : ce qu'il faut faire d'abord pour être prêt."),
"Jij beslist": ("You decide", "Vous décidez"),
"Wij duwen geen product. Erkende partners voeren uit, wij volgen alles op.": ("We don't push any product. Certified partners do the work, we follow up on everything.", "Nous ne poussons aucun produit. Des partenaires agréés réalisent les travaux, nous assurons tout le suivi."),
"Voorbeeld van een open rekening": ("Example of an open calculation", "Exemple de calcul transparent"),
"Jouw rekening over 15 jaar": ("Your costs over 15 years", "Votre calcul sur 15 ans"),
"Illustratief voorbeeld": ("Illustrative example", "Exemple illustratif"),
"Gas houden": ("Keep gas", "Garder le gaz"),
"Overstappen": ("Switch", "Changer"),
"Investering na premies": ("Investment after subsidies", "Investissement après primes"),
"Energiekost per jaar": ("Energy cost per year", "Coût énergétique par an"),
"Onderhoud": ("Maintenance", "Entretien"),
"Totale kost": ("Total cost", "Coût total"),
"Terugverdiend vanaf": ("Pays for itself from", "Rentabilisé à partir de"),
"jaar ●": ("year ●", "l'année ●"),
". Pas daarna adviseren we de overstap.": (". Only then do we advise switching.", ". Ce n'est qu'alors que nous conseillons de changer."),
"Jouw cijfers berekenen we na het eerste bezoek.": ("We calculate your figures after the first visit.", "Nous calculons vos chiffres après la première visite."),
# comparison
"Het verschil": ("The difference", "La différence"),
"Een gewoon onderhoudscontract houdt je aan het gas": ("A regular service contract keeps you on gas", "Un contrat d'entretien classique vous garde au gaz"),
"Klassiek onderhoud": ("Regular service", "Entretien classique"),
"Houdt je gasketel draaiende, meer niet": ("Keeps your gas boiler running, nothing more", "Fait tourner votre chaudière au gaz, rien de plus"),
"Bij een panne: een nieuwe gasketel": ("If it breaks down: a new gas boiler", "En cas de panne : une nouvelle chaudière au gaz"),
"Beslissen onder druk, zonder vergelijken": ("Deciding under pressure, without comparing", "Décider dans l'urgence, sans comparer"),
"Elke vraag over de toekomst: zoek het zelf maar uit": ("Any question about the future: figure it out yourself", "Toute question sur l'avenir : débrouillez-vous"),
"Onderhoud én snelle besparingen bij elk bezoek": ("Service plus quick savings at every visit", "Entretien et économies rapides à chaque visite"),
"Bij een panne: binnen 24 uur over, plan en prijs al klaar": ("If it breaks down: switched within 24 hours, plan and price already in place", "En cas de panne : transition en 24 heures, plan et prix déjà prêts"),
"Rustig beslist, op basis van jouw rekening": ("A calm decision, based on your own numbers", "Une décision sereine, basée sur votre calcul"),
"Eén vertrouwd contact, van ketel tot overstap en daarna": ("One trusted contact, from boiler to switch and beyond", "Un interlocuteur de confiance, de la chaudière à la transition et au-delà"),
# who
"Voor wie": ("Who it's for", "Pour qui"),
"Herken je jezelf?": ("Sound familiar?", "Vous vous reconnaissez ?"),
"Je ketel is 10+ jaar oud": ("Your boiler is 10+ years old", "Votre chaudière a plus de 10 ans"),
"Hij doet het nog, maar je weet dat het einde nadert.": ("It still works, but you know the end is near.", "Elle fonctionne encore, mais vous savez que la fin approche."),
"De rekening moet kloppen": ("The numbers have to add up", "Le calcul doit être bon"),
"Je stapt over als het voor jouw huis loont. Niet om groen te doen, wel om slim te zijn met je geld.": ("You'll switch when it pays off for your home. Not to be green, but to be smart with your money.", "Vous changerez quand ce sera rentable pour votre maison. Pas pour faire écolo, mais pour être malin avec votre argent."),
"Je woont in een oudere rijwoning": ("You live in an older terraced house", "Vous habitez une maison de rangée ancienne"),
"Weinig ruimte, oudere gevel, typisch Gents. Juist daar maken we het verschil.": ("Little space, an older façade, typical of Ghent. That's exactly where we make the difference.", "Peu de place, une façade ancienne, typiquement gantoise. C'est justement là que nous faisons la différence."),
"Je renoveert of verhuurt": ("You're renovating or renting out", "Vous rénovez ou vous louez"),
"Net gekocht met renovatieplicht, of verhuurder met strengere huurregels? Dan helpt een plan nu.": ("Just bought a home with a renovation obligation, or a landlord facing stricter rental rules? Then a plan helps now.", "Vous venez d'acheter avec une obligation de rénovation, ou vous êtes propriétaire-bailleur face à des règles de location plus strictes ? Un plan vous aide dès maintenant."),
# team
"Wie zijn we": ("Who we are", "Qui sommes-nous"),
"Vijf oprichters met één doel: niemand blijft achter": ("Five founders with one goal: no one gets left behind", "Cinq fondateurs, un seul objectif : ne laisser personne de côté"),
"We bundelen ervaring in engineering, technologie, operations, klimaat en regelgeving, en commercialisatie. We voeren de werken niet zelf uit: erkende partners doen het onderhoud en de installatie. Wij bewaken je plan, de volgorde, de rekening en de opvolging.": ("We combine experience in engineering, technology, operations, climate and regulation, and commercialisation. We don't do the works ourselves: certified partners handle the service and installation. We look after your plan, the order of works, the numbers and the follow-up.", "Nous réunissons une expérience en ingénierie, technologie, opérations, climat et réglementation, et commercialisation. Nous ne réalisons pas les travaux nous-mêmes : des partenaires agréés assurent l'entretien et l'installation. Nous veillons à votre plan, à l'ordre des travaux, au calcul et au suivi."),
"Medeoprichter": ("Co-founder", "Équipe fondatrice"),
"Waarom we dit doen:": ("Why we do this:", "Pourquoi nous faisons cela :"),
"één van ons zag zijn eigen overstapmoment voorbijgaan toen zijn ketel stopte, en zit nu weer een ketelleven lang aan gas vast. Dat willen we anderen besparen. Wie nog niet klaar is, steunen we tot het wel zover is.": ("one of us missed his own chance to switch when his boiler gave out, and is now stuck with gas for another boiler lifetime. We want to spare others that. If you're not ready yet, we'll support you until you are.", "l'un de nous a laissé passer son propre moment de transition quand sa chaudière a lâché, et le voilà coincé avec le gaz pour toute la durée de vie d'une chaudière. Nous voulons éviter cela aux autres. Si vous n'êtes pas encore prêt, nous vous accompagnons jusqu'à ce que vous le soyez."),
# faq
"Veelgestelde vragen": ("Frequently asked questions", "Questions fréquentes"),
"Goed om te weten": ("Good to know", "Bon à savoir"),
"Moet ik meteen overstappen?": ("Do I have to switch right away?", "Dois-je changer tout de suite ?"),
"Nee. Zolang je ketel goed werkt, blijft hij gewoon draaien en onderhouden wij hem. Intussen zorgen we dat alles klaar staat, zodat je overstapt wanneer het voor jou klopt, of meteen wanneer je ketel het begeeft.": ("No. As long as your boiler works well, it keeps running and we service it. Meanwhile we make sure everything is ready, so you switch when it makes sense for you, or straight away when your boiler gives up.", "Non. Tant que votre chaudière fonctionne bien, elle continue de tourner et nous l'entretenons. Entre-temps, nous veillons à ce que tout soit prêt, pour que vous changiez quand c'est intéressant pour vous, ou immédiatement si votre chaudière lâche."),
"Hoe kunnen jullie binnen 24 uur overschakelen?": ("How can you switch within 24 hours?", "Comment pouvez-vous changer en 24 heures ?"),
"Omdat het meeste werk vooraf gebeurt. Je plan ligt klaar, het juiste systeem en de prijs zijn afgesproken en de voorbereidende werken zijn gedaan. Op de dag zelf gaat het enkel nog om de installatie, door een erkende partner.": ("Because most of the work happens in advance. Your plan is ready, the right system and the price are agreed, and the preparatory works are done. On the day itself, all that's left is the installation, by a certified partner.", "Parce que l'essentiel du travail se fait à l'avance. Votre plan est prêt, le bon système et le prix sont convenus et les travaux préparatoires sont faits. Le jour même, il ne reste que l'installation, réalisée par un partenaire agréé."),
"Is een warmtepomp wel mogelijk in mijn rijwoning?": ("Is a heat pump even possible in my terraced house?", "Une pompe à chaleur est-elle possible dans ma maison de rangée ?"),
"Vaker dan je denkt: zo'n 70% van de Vlaamse woningen is klaar voor een warmtepomp. Of het voor jouw huis klopt, zoeken we uit in je overstapplan. Is het antwoord “nog niet”, dan krijg je een route met wat eerst moet gebeuren.": ("More often than you think: around 70% of Flemish homes are ready for a heat pump. Whether it works for your home is what we figure out in your switch plan. If the answer is “not yet”, you get a route showing what needs to happen first.", "Plus souvent que vous ne le pensez : environ 70 % des logements flamands sont prêts pour une pompe à chaleur. Si c'est le cas pour votre maison, nous le déterminons dans votre plan de transition. Si la réponse est « pas encore », vous recevez un parcours avec ce qu'il faut faire d'abord."),
"Wat als mijn ketel morgen al stuk gaat?": ("What if my boiler breaks down tomorrow?", "Et si ma chaudière tombe en panne demain ?"),
"Neem contact met ons op. Ook als je nog niet voorbereid bent, zoeken we samen de snelste goede oplossing, zonder dat je overhaast weer twintig jaar aan gas vastzit.": ("Get in touch. Even if you're not prepared yet, we'll find the fastest good solution together, without rushing you into another twenty years of gas.", "Contactez-nous. Même si vous n'êtes pas encore préparé, nous chercherons ensemble la solution rapide la plus adaptée, sans vous enfermer dans la précipitation pour vingt ans de gaz."),
"Waarom zou ik er nu al mee bezig zijn?": ("Why should I think about this now?", "Pourquoi m'en occuper dès maintenant ?"),
"Omdat een ketel meestal in de winter stopt, en dan heb je geen tijd om te vergelijken. Bovendien verandert de rekening: vanaf 2028 komt er een Europese CO₂-prijs op verwarmingsbrandstoffen, en een warmtepomp valt onder 6% btw, tegenover 21% voor een nieuwe gasketel.": ("Because boilers usually fail in winter, and then there's no time to compare. On top of that, the numbers are changing: from 2028 there will be a European CO₂ price on heating fuels, and a heat pump is subject to 6% VAT, compared with 21% for a new gas boiler.", "Parce qu'une chaudière tombe généralement en panne en hiver, et vous n'avez alors pas le temps de comparer. En plus, le calcul évolue : à partir de 2028, un prix européen du CO₂ s'appliquera aux combustibles de chauffage, et une pompe à chaleur bénéficie d'une TVA de 6 %, contre 21 % pour une nouvelle chaudière au gaz."),
"Wat kost het?": ("What does it cost?", "Combien ça coûte ?"),
"Je ketelonderhoud moet sowieso gebeuren. Bij ons krijg je er bij elk bezoek een energie-audit en een overstapplan bovenop. Laat je gegevens na, dan bespreken we vrijblijvend wat dat voor jouw woning betekent.": ("Your boiler service has to happen anyway. With us, every visit also includes an energy audit and a switch plan. Leave your details and we'll discuss, without obligation, what that means for your home.", "L'entretien de votre chaudière doit de toute façon être fait. Avec nous, chaque visite inclut en plus un audit énergétique et un plan de transition. Laissez vos coordonnées et nous discuterons sans engagement de ce que cela signifie pour votre logement."),
"In welke regio zijn jullie actief?": ("Which area do you cover?", "Dans quelle région êtes-vous actifs ?"),
"We starten in Gent en de deelgemeenten. Woon je in de buurt? Laat zeker iets weten, we breiden uit op basis van de interesse.": ("We're starting in Ghent and its districts. Live nearby? Do let us know, we'll expand based on interest.", "Nous commençons à Gand et dans ses sections. Vous habitez dans les environs ? Faites-nous signe, nous nous étendrons en fonction de l'intérêt."),
# contact
"Vrijblijvend info aanvragen": ("Request info, no obligation", "Demander des infos sans engagement"),
"Wil je weten hoe klaar jouw woning is?": ("Want to know how ready your home is?", "Vous voulez savoir si votre logement est prêt ?"),
"Laat je gegevens na. We nemen binnen twee werkdagen contact met je op voor een eerste, vrijblijvend gesprek.": ("Leave your details. We'll get in touch within two working days for a first conversation, with no obligation.", "Laissez vos coordonnées. Nous vous contactons dans les deux jours ouvrables pour un premier échange sans engagement."),
"Snel antwoord": ("Quick reply", "Réponse rapide"),
"Binnen twee werkdagen hoor je van ons.": ("You'll hear from us within two working days.", "Vous aurez de nos nouvelles dans les deux jours ouvrables."),
"Geen verplichtingen": ("No obligations", "Aucune obligation"),
"Een gesprek verplicht je tot niets.": ("A conversation commits you to nothing.", "Un échange ne vous engage à rien."),
"Je gegevens zijn veilig": ("Your data is safe", "Vos données sont en sécurité"),
"We gebruiken ze enkel om je te contacteren.": ("We only use it to contact you.", "Nous les utilisons uniquement pour vous contacter."),
"Laat dit veld leeg": ("Leave this field empty", "Laissez ce champ vide"),
"Naam": ("Name", "Nom"),
"Postcode": ("Postcode", "Code postal"),
"E-mail": ("Email", "E-mail"),
"Telefoon": ("Phone", "Téléphone"),
"(optioneel)": ("(optional)", "(facultatif)"),
"Wat beschrijft jouw situatie het best?": ("What best describes your situation?", "Qu'est-ce qui décrit le mieux votre situation ?"),
"Mijn ketel werkt, ik wil voorbereid zijn": ("My boiler works, I want to be prepared", "Ma chaudière fonctionne, je veux être prêt"),
"Mijn ketel is oud of hapert": ("My boiler is old or acting up", "Ma chaudière est ancienne ou capricieuse"),
"Mijn ketel is nu stuk": ("My boiler is broken now", "Ma chaudière est en panne"),
"Ik zoek iemand voor mijn ketelonderhoud": ("I'm looking for someone to service my boiler", "Je cherche quelqu'un pour l'entretien de ma chaudière"),
"Ik ben": ("I am", "Je suis"),
"Kies…": ("Choose…", "Choisir…"),
"Eigenaar en bewoner": ("Owner-occupier", "Propriétaire occupant"),
"Verhuurder": ("Landlord", "Propriétaire-bailleur"),
"Huurder": ("Tenant", "Locataire"),
"Net gekocht / aan het renoveren": ("Just bought / renovating", "Je viens d'acheter / je rénove"),
"Type woning": ("Type of home", "Type de logement"),
"Rijwoning": ("Terraced house", "Maison de rangée (2 façades)"),
"Halfopen bebouwing": ("Semi-detached house", "Maison 3 façades"),
"Open bebouwing": ("Detached house", "Maison 4 façades"),
"Appartement": ("Apartment", "Appartement"),
"Andere": ("Other", "Autre"),
"Leeftijd van je ketel": ("Age of your boiler", "Âge de votre chaudière"),
"Minder dan 5 jaar": ("Less than 5 years", "Moins de 5 ans"),
"5 tot 10 jaar": ("5 to 10 years", "5 à 10 ans"),
"10 tot 15 jaar": ("10 to 15 years", "10 à 15 ans"),
"Meer dan 15 jaar": ("More than 15 years", "Plus de 15 ans"),
"Weet ik niet": ("Don't know", "Je ne sais pas"),
"Je vraag": ("Your question", "Votre question"),
"Bijvoorbeeld: ik heb een rijwoning uit 1930 en wil weten of een warmtepomp mogelijk is.": ("For example: I have a terraced house from 1930 and want to know if a heat pump is possible.", "Par exemple : j'ai une maison de rangée de 1930 et je voudrais savoir si une pompe à chaleur est possible."),
"Ik ga akkoord dat Warm Future mijn gegevens gebruikt om contact met mij op te nemen over mijn aanvraag. Meer info in onze": ("I agree that Warm Future may use my details to contact me about my request. More info in our", "J'accepte que Warm Future utilise mes données pour me contacter au sujet de ma demande. Plus d'infos dans notre"),
"privacyverklaring": ("privacy statement", "déclaration de confidentialité"),
"Verstuur mijn aanvraag": ("Send my request", "Envoyer ma demande"),
"Gratis en vrijblijvend.": ("Free and without obligation.", "Gratuit et sans engagement."),
"Bedankt, we hebben je aanvraag goed ontvangen!": ("Thank you, we've received your request!", "Merci, nous avons bien reçu votre demande !"),
"We nemen binnen twee werkdagen contact met je op.": ("We'll get in touch within two working days.", "Nous vous contactons dans les deux jours ouvrables."),
"Is je ketel nu stuk? Dan bellen we je zo snel mogelijk.": ("Is your boiler broken right now? Then we'll call you as soon as possible.", "Votre chaudière est en panne ? Nous vous appelons dès que possible."),
# footer
"Contact": ("Contact", "Contact"),
"Privacy": ("Privacy", "Confidentialité"),
"Warm Future · Gent": ("Warm Future · Ghent", "Warm Future · Gand"),
}
KEEP = {"Warm Future", "21°C", "J", "A", "H", "N", "Joke", "Aurore", "Hans", "Jef", "Nataliya", "04xx xx xx xx", "ja", "NL", "EN", "FR",
        "width=device-width, initial-scale=1", "nl_BE"}
# value="" attributes on hidden inputs / radios / options keep their Dutch value (stable data for the team)
LOCALE = {'en': ('en', 'en_BE', 'EN', 0), 'fr': ('fr-BE', 'fr_BE', 'FR', 1)}

def norm(t): return re.sub(r'\s+', ' ', t).strip()

def fr_typo(t):
    t = re.sub(r'(\d) (heures|ans|façades|%)', '\\1\u00a0\\2', t)
    t = t.replace(' ?', ' ?').replace(' !', ' !').replace(' :', ' :').replace(' ;', ' ;')
    t = t.replace('« ', '« ').replace(' »', ' »')
    return t

def build(lang):
    htmllang, locale, code, idx = LOCALE[lang]
    s = open(SRC, encoding='utf-8').read()
    missing = set()
    def tr(t):
        n = norm(html.unescape(t))
        if not n or not any(c.isalpha() for c in n) or n in KEEP: return None
        if n not in T: missing.add(n); return None
        out = T[n][idx]
        if lang == 'fr': out = fr_typo(out)
        return html.escape(out, quote=False)
    def text_sub(m):
        txt = m.group(1)
        new = tr(txt)
        if new is None: return m.group(0)
        lead = re.match(r'\s*', txt).group(0); trail = re.search(r'\s*$', txt).group(0)
        if new[:1] in '.,;:': lead = ''
        return '>' + lead + new + trail + '<'
    head_end = s.index('<body>')
    # attributes (whole doc)
    def attr_sub(m):
        name, val = m.group(1), m.group(2)
        new = tr(val)
        return m.group(0) if new is None else f'{name}="{new.replace(chr(34), "&quot;")}"'
    s = re.sub(r'\b(placeholder|aria-label|content)="([^"]*)"', attr_sub, s)
    # text nodes (skip <script>/<style>)
    parts = re.split(r'(<script.*?</script>|<style.*?</style>)', s, flags=re.S)
    parts = [p if p.startswith(('<script', '<style')) else re.sub(r'>([^<]+)<', text_sub, p) for p in parts]
    s = ''.join(parts)
    # page-level settings
    s = s.replace('<html lang="nl-BE">', f'<html lang="{htmllang}">')
    s = s.replace('content="nl_BE"', f'content="{locale}"')
    s = s.replace('href="styles.css"', 'href="../styles.css"').replace('src="main.js"', 'src="../main.js"')
    s = s.replace('name="taal" value="NL"', f'name="taal" value="{code}"')
    subj = {'en': ('New info request via the Warm Future website (EN)', 'Warm Future website (EN)'),
            'fr': ('Nouvelle demande d\'information via le site Warm Future (FR)', 'Site Warm Future (FR)')}[lang]
    s = s.replace('value="Nieuwe info-aanvraag via de Warm Future website"', f'value="{subj[0]}"')
    s = s.replace('name="from_name" value="Warm Future website"', f'name="from_name" value="{subj[1]}"')
    # language switch
    sw_nl = '''        <a href="./" hreflang="nl" lang="nl" aria-current="page">NL</a>
        <a href="en/" hreflang="en" lang="en">EN</a>
        <a href="fr/" hreflang="fr" lang="fr">FR</a>'''
    assert sw_nl in s
    links = {'nl': '../', 'en': '../en/', 'fr': '../fr/'}
    sw = '\n'.join(f'        <a href="{"./" if l == lang else links[l]}" hreflang="{l}" lang="{l}"{" aria-current=\"page\"" if l == lang else ""}>{l.upper()}</a>' for l in ('nl', 'en', 'fr'))
    s = s.replace(sw_nl, sw)
    return s, missing

if __name__ == '__main__':
    allmissing = set()
    for lang in ('en', 'fr'):
        out, missing = build(lang)
        allmissing |= missing
        os.makedirs(os.path.join(ROOT, lang), exist_ok=True)
        open(os.path.join(ROOT, lang, 'index.html'), 'w', encoding='utf-8').write(out)
    if allmissing:
        print('Untranslated strings (add them to T):', *sorted(allmissing), sep='\n  ')
        sys.exit(1)
    print('Built en/index.html and fr/index.html')
