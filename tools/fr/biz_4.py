"""Route DELF: business deck, part 4: selling, marketing, online trade, logistics, customer service, international trade.
Format and rules: CONTENT_BRIEFS.md, section 10. Check: python3 -B tools/fr/check_biz.py 4"""
B = [
dict(t="Vendre et acheter", en="Buying and selling", w='''
un client / une cliente|a customer, a client|Une cliente vous attend à l'accueil.|A customer is waiting for you at reception.
un prix|a price|Le prix est affiché sur la porte.|The price is displayed on the door.|The x is silent. «Un prix» is also a prize.
vendre|to sell|Nous vendons surtout des meubles de bureau.|We mainly sell office furniture.
acheter|to buy|J'achète mon matériel chez le même marchand.|I buy my equipment from the same dealer.|Buy from a person: «à» or «chez quelqu'un»
un magasin|a shop, a store|Le magasin ouvre à dix heures.|The shop opens at ten.|False friend: a magazine is «un magazine»
une réduction|a reduction, a discount|Les étudiants ont une réduction de dix pour cent.|Students get a ten per cent discount.|«Une remise» is often negotiated or given for quantity
un achat|a purchase|Gardez le ticket après votre achat.|Keep the receipt after your purchase.
une vente|a sale|Les ventes ont augmenté en décembre.|Sales went up in December.|A sale with reduced prices is «les soldes»
un choix|a choice, a selection|Il y a plus de choix dans l'autre magasin.|There's more choice in the other shop.
une remise|a discount|Pour dix chaises, je vous fais une remise.|For ten chairs, I'll give you a discount.
Je peux vous aider ?|Can I help you?|Bonjour, je peux vous aider ?|Hello, can I help you?|In a shop you also hear «Je peux vous renseigner ?»
un devis|a quote, an estimate|Envoyez-moi un devis avant vendredi.|Send me a quote before Friday.|Québec: often «une soumission»
coûter|to cost|Combien coûte la version complète ?|How much does the full version cost?
cher / chère|expensive|La qualité est bonne, mais c'est trop cher.|The quality is good, but it's too expensive.
bon marché|cheap|Nous cherchons un modèle bon marché.|We're looking for a cheap model.|Never changes: des chaises bon marché
gratuit / gratuite|free (no charge)|Le premier essai est gratuit.|The first trial is free.|Free = at liberty is «libre»
une vitrine|a shop window|Je voudrais essayer les bottes de la vitrine.|I'd like to try on the boots in the window.
les soldes (m. pl.)|the sales (reduced prices)|J'attends les soldes pour acheter un manteau.|I'm waiting for the sales to buy a coat.|Masculine: «des soldes intéressants»
en promotion|on special offer|Le café est en promotion cette semaine.|Coffee is on special offer this week.|Québec: «en spécial»
un article|an item|Vous pouvez essayer trois articles à la fois.|You can try on three items at a time.
à vendre|for sale|La maison du boulanger est à vendre.|The baker's house is for sale.
un ticket de caisse|a till receipt|Voulez-vous votre ticket de caisse ?|Would you like your receipt?
une caisse|a till, a checkout|Il y a la queue à toutes les caisses.|There's a queue at every checkout.
un rayon|a department, an aisle|Les lampes sont au rayon maison.|The lamps are in the home department.|Also a ray and a shelf: «un rayon de soleil»
une boutique|a small shop|Elle tient une boutique de fleurs en centre-ville.|She runs a flower shop in the town centre.
Et avec ceci ?|Anything else? (in a shop)|Voilà vos deux baguettes. Et avec ceci ?|Here are your two baguettes. Anything else?|To end: «Ce sera tout, merci.»
un tarif|a rate, a price list|Nos tarifs changent le premier janvier.|Our rates change on the first of January.|«Le prix» of one thing; «le tarif» is fixed for a service
une bonne affaire|a bargain, a good deal|À ce prix, c'est une bonne affaire.|At that price, it's a bargain.
un centre commercial|a shopping centre, a mall|Le centre commercial est fermé le dimanche.|The shopping centre is closed on Sundays.|Québec: «un centre d'achats»
un catalogue|a catalogue|Vous trouverez les couleurs dans le catalogue.|You'll find the colours in the catalogue.
un paquet cadeau|gift wrapping|C'est pour offrir ? Je vous fais un paquet cadeau.|Is it a present? I'll gift-wrap it for you.
un échantillon|a sample|Pouvez-vous nous envoyer un échantillon du tissu ?|Could you send us a sample of the fabric?
un commerçant / une commerçante|a shopkeeper|Les commerçants de la rue ferment le lundi.|The shopkeepers in this street close on Mondays.
la clientèle|customers, clientele|Notre clientèle est plutôt familiale.|Our customers are mostly families.|Singular in French: la clientèle est…
un rabais|a reduction, a discount|Il m'a accordé un rabais sur le modèle d'exposition.|He gave me a reduction on the display model.|The everyday word in Québec
une carte de fidélité|a loyalty card|Avez-vous la carte de fidélité du magasin ?|Do you have the shop's loyalty card?
un bon de réduction|a money-off voucher|Ce bon de réduction n'est plus valable.|This voucher is no longer valid.
d'occasion|second-hand, used|Ils ont équipé l'atelier avec des machines d'occasion.|They fitted out the workshop with second-hand machines.|Québec: «usagé»
Je regarde, merci.|I'm just looking, thanks.|Non, ça va, je regarde, merci.|No, I'm fine, I'm just looking, thanks.
haut de gamme|top-of-the-range, high-end|C'est un hôtel haut de gamme.|It's a high-end hotel.|Opposite: «bas de gamme» or «entrée de gamme»
le rapport qualité-prix|value for money|Ce restaurant offre un excellent rapport qualité-prix.|This restaurant offers excellent value for money.
un prix de gros|a wholesale price|À partir de cent pièces, vous avez le prix de gros.|From a hundred items, you get the wholesale price.
un grossiste|a wholesaler|Le fleuriste se fournit chez un grossiste.|The florist gets supplies from a wholesaler.
un détaillant / une détaillante|a retailer|Nos bijoux sont vendus par quelques détaillants.|Our jewellery is sold by a few retailers.|From «vendre au détail»: to sell in small quantities
en gros|wholesale, in bulk|On achète le savon en gros pour payer moins.|We buy soap in bulk to pay less.|Also means «roughly, basically»
la vente au détail|retail|La vente au détail souffre dans les petites villes.|Retail is struggling in small towns.
la grande distribution|supermarket chains, mass retail|Ce fromage n'est pas vendu dans la grande distribution.|This cheese isn't sold in supermarkets.
une enseigne|a chain, a shop sign|Cette enseigne ouvre un magasin près de la gare.|This chain is opening a shop near the station.|First the sign over the door, then the chain itself
un prospect|a potential customer, a lead|J'ai rencontré deux prospects pendant le salon.|I met two potential customers during the trade fair.|A person, not an outlook
prospecter|to look for new customers|Le lundi, elle prospecte par téléphone.|On Mondays she looks for new customers by phone.
un argument de vente|a selling point|La livraison rapide est notre meilleur argument de vente.|Fast delivery is our best selling point.
conclure une vente|to close a sale|Il a conclu la vente en une demi-heure.|He closed the sale in half an hour.
fidéliser|to build customer loyalty|Un bon accueil fidélise les clients.|A warm welcome keeps customers coming back.
un appel d'offres|a call for tenders|La mairie a lancé un appel d'offres pour la cantine.|The town council has put the canteen out to tender.
remporter un marché|to win a contract|Notre petite équipe a remporté le marché !|Our small team won the contract!|Here «un marché» is a contract; also «décrocher un marché»
faire du porte-à-porte|to sell door to door|Il a commencé en faisant du porte-à-porte.|He started out selling door to door.
faire jouer la concurrence|to shop around|Faites jouer la concurrence avant de signer.|Shop around before you sign.
hors de prix|far too expensive|Les bureaux du centre sont hors de prix.|Offices in the centre are far too expensive.
brader|to sell off cheaply|On brade les anciens modèles avant l'été.|We're selling off the old models before the summer.|«Une braderie» is a street sale or clearance sale
vendre à perte|to sell at a loss|À ce prix-là, nous vendrions à perte.|At that price, we'd be selling at a loss.
'''),
dict(t="Le marketing et la publicité", en="Marketing and advertising", w='''
la publicité|advertising|Nous faisons de la publicité à la radio.|We advertise on the radio.|Everyday short form: «la pub»
un marché|a market|Le marché du vélo électrique grandit vite.|The electric bike market is growing fast.
une annonce publicitaire|an advertisement|Notre annonce publicitaire paraît dans le journal local.|Our advertisement appears in the local paper.|False friend: «un avertissement» is a warning
une campagne publicitaire|an advertising campaign|La campagne publicitaire commence en septembre.|The advertising campaign starts in September.|«La campagne» is also the countryside
la concurrence|the competition|La concurrence est forte dans ce quartier.|Competition is strong in this area.
une cible|a target (audience)|Les étudiants sont notre cible principale.|Students are our main target.
un consommateur / une consommatrice|a consumer|Les consommateurs veulent des emballages simples.|Consumers want simple packaging.
lancer un produit|to launch a product|Nous lançons ce produit au printemps.|We're launching this product in the spring.
une affiche|a poster|L'affiche est trop chargée, on ne voit pas la date.|The poster is too busy, you can't see the date.
un slogan|a slogan|Il faut un slogan court et drôle.|We need a short, funny slogan.
un logo|a logo|Le nouveau logo est plus lisible en petit.|The new logo is easier to read when it's small.
une étude de marché|market research, a market study|Faites une étude de marché avant d'ouvrir.|Do some market research before you open.
une enquête|a survey|Une enquête auprès des clients nous aidera à choisir.|A customer survey will help us choose.|Also a police investigation
les médias (m. pl.)|the media|Les médias locaux ont parlé de notre ouverture.|The local media talked about our opening.|Always plural in this sense; one of them is «un média»
la presse|the press|La presse est invitée jeudi matin.|The press is invited on Thursday morning.
un salon professionnel|a trade fair|Nous préparons un salon professionnel à Lyon.|We're getting ready for a trade fair in Lyon.|«Un salon» is also a living room
un stand|a stand, a booth|Votre stand est à côté de l'entrée.|Your stand is next to the entrance.
une brochure|a brochure|Prenez une brochure, tout est expliqué dedans.|Take a brochure, everything is explained in it.
une nouveauté|a new product, a novelty|Nos nouveautés sont dans la vitrine.|Our new products are in the window.
le leader du marché|the market leader|Le leader du marché vient de changer de logo.|The market leader has just changed its logo.|More French: «le numéro un du marché»
attirer|to attract|Cette vitrine attire les passants.|This window display attracts passers-by.
la communication|communications, PR|Elle est responsable de la communication.|She is in charge of communications.
une agence de communication|a PR and advertising agency|L'agence de communication nous a proposé trois idées.|The agency suggested three ideas to us.
cibler|to target|Cette publicité cible les jeunes parents.|This advert targets young parents.
un spot publicitaire|a TV or radio advert|Le spot publicitaire dure vingt secondes.|The advert lasts twenty seconds.|A lamp in the ceiling is «un spot» too
une page de publicité|a commercial break|Le film est coupé par deux pages de publicité.|The film is interrupted by two commercial breaks.
un dépliant|a leaflet (folded)|J'ai laissé des dépliants à l'office de tourisme.|I left some leaflets at the tourist office.|From «déplier»: to unfold
un prospectus|a flyer|Pas de prospectus dans ma boîte aux lettres !|No flyers in my letterbox!|False friend: not a school or investment prospectus
un panneau publicitaire|a billboard|On voit nos panneaux publicitaires dès l'aéroport.|You see our billboards from the airport onwards.
un jeu-concours|a prize competition|Le jeu-concours permet de gagner un voyage.|The competition gives you the chance to win a trip.|Plural: des jeux-concours
une dégustation|a tasting|La dégustation a lieu samedi au rayon fromages.|The tasting is on Saturday in the cheese section.
la notoriété|brand awareness, fame|Ce partenariat a amélioré notre notoriété.|This partnership has improved our brand awareness.|Neutral or positive, unlike «notoriety»
l'image de marque (f.)|brand image|Une mauvaise photo abîme notre image de marque.|A bad photo damages our brand image.
une part de marché|a market share|Nous avons gagné des parts de marché en Belgique.|We've gained market share in Belgium.
innovant / innovante|innovative|C'est une idée innovante, mais difficile à expliquer.|It's an innovative idea, but hard to explain.
le grand public|the general public|Ce logiciel n'est pas destiné au grand public.|This software isn't meant for the general public.
un communiqué de presse|a press release|Le communiqué de presse part demain à huit heures.|The press release goes out tomorrow at eight.
un attaché / une attachée de presse|a press officer|Contactez notre attachée de presse pour une interview.|Contact our press officer for an interview.
une couverture médiatique|media coverage|Le festival a eu une belle couverture médiatique.|The festival got good media coverage.
une accroche|a hook, a headline|L'accroche doit donner envie de lire la suite.|The headline should make people want to read on.|From «accrocher»: to hook
accrocheur / accrocheuse|catchy, eye-catching|Trouvez un titre plus accrocheur.|Find a catchier title.
sponsoriser|to sponsor|La banque sponsorise un club de rugby.|The bank sponsors a rugby club.|More formal: «parrainer»; Québec: «commanditer»
un partenariat|a partnership|Nous avons signé un partenariat avec un musée.|We've signed a partnership with a museum.
séduire|to win over, to appeal to|Le nouveau flacon a aussi séduit les hommes.|The new bottle has won over men too.|In marketing it has nothing to do with romance
un positionnement|a (market) positioning|Le positionnement est clair : simple et pas cher.|The positioning is clear: simple and cheap.
une tranche d'âge|an age group|Quelle tranche d'âge visez-vous ?|Which age group are you aiming at?
un marché saturé|a saturated market|Les coques de téléphone, c'est un marché saturé.|Phone cases are a saturated market.
porteur / porteuse|promising, growing (market)|Le bien-être est un secteur porteur.|Well-being is a growing sector.
une charte graphique|brand guidelines, a style guide|Respectez les couleurs de la charte graphique.|Keep to the colours in the brand guidelines.
un visuel|a visual, artwork|Il me faut les visuels pour l'imprimeur.|I need the artwork for the printer.
une maquette|a mock-up, a layout|La maquette de l'annonce est prête.|The mock-up of the advert is ready.|Also a scale model
un support publicitaire|an advertising medium|Le bus est un support publicitaire efficace.|Buses are an effective advertising medium.
un objet publicitaire|a promotional gift|Les stylos restent l'objet publicitaire le plus courant.|Pens are still the most common promotional gift.|Informal: «des goodies»
diffuser|to broadcast, to run (an advert)|La chaîne diffuse notre film avant la météo.|The channel runs our advert before the weather forecast.
aux heures de grande écoute|at prime time|Une annonce aux heures de grande écoute coûte cher.|An advert at prime time is expensive.
une égérie|the face of a brand|L'actrice est la nouvelle égérie du parfum.|The actress is the new face of the perfume.|Always feminine, from the nymph Egeria; used for men too
les retombées (f. pl.)|the impact, the spin-offs|Les retombées de la campagne dépassent nos attentes.|The impact of the campaign is beyond our expectations.
la publicité mensongère|false advertising|«Cent pour cent naturel» ? C'est de la publicité mensongère.|"One hundred per cent natural"? That's false advertising.|From «un mensonge»: a lie
percer|to break through, to make it|La marque n'a pas réussi à percer en Asie.|The brand didn't manage to break through in Asia.
redorer son image|to restore one's image|Après le scandale, l'entreprise veut redorer son image.|After the scandal, the company wants to restore its image.|Literally to put new gold on it
'''),
dict(t="Le commerce en ligne", en="Online shopping and social media", w='''
un achat en ligne|an online purchase|C'est mon premier achat en ligne chez vous.|This is my first online purchase from you.
un site web|a website|Notre site web est disponible en trois langues.|Our website is available in three languages.
un panier|a basket, a cart|Votre panier est vide.|Your basket is empty.
une boutique en ligne|an online shop|Ma sœur a ouvert une boutique en ligne de thés.|My sister has opened an online tea shop.
une liste d'envies|a wish list|J'ai mis ces chaussures dans ma liste d'envies.|I've put these shoes on my wish list.
un avis|a review, an opinion|Je lis toujours les avis avant de choisir.|I always read the reviews before choosing.|Ends in s even in the singular
un réseau social|a social network|Sur quel réseau social êtes-vous le plus actif ?|Which social network are you most active on?|Plural: «les réseaux sociaux», social media
un compte client|a customer account|Retrouvez vos commandes dans votre compte client.|Find your orders in your customer account.
la livraison gratuite|free delivery|Profitez de la livraison gratuite jusqu'à dimanche.|Enjoy free delivery until Sunday.
une page d'accueil|a home page|Mettez l'offre en haut de la page d'accueil.|Put the offer at the top of the home page.
ajouter au panier|to add to the basket|Choisissez une taille, puis ajoutez l'article au panier.|Choose a size, then add the item to the basket.
un code promo|a promo code, a discount code|Entrez votre code promo avant de payer.|Enter your promo code before you pay.
les frais de port (m. pl.)|postage, delivery charges|Les frais de port sont offerts dès cinquante euros.|Delivery is free from fifty euros.|«Port» here comes from «porter», to carry; no harbour
une commande en ligne|an online order|Ma commande en ligne arrive demain.|My online order is arriving tomorrow.
un abonné / une abonnée|a follower, a subscriber|Notre page a gagné mille abonnés.|Our page has gained a thousand followers.
publier|to post, to publish|On publie une photo tous les matins.|We post a photo every morning.
partager|to share|Partagez la vidéo avec vos amis !|Share the video with your friends!
un commentaire|a comment|Répondez à chaque commentaire, même négatif.|Reply to every comment, even the negative ones.
s'abonner à|to subscribe to, to follow|Je me suis abonné à votre chaîne.|I've subscribed to your channel.
Suivez-nous !|Follow us!|Suivez-nous pour ne rien manquer !|Follow us so you don't miss anything!
un tutoriel|a tutorial, a how-to video|Notre tutoriel montre comment monter l'étagère.|Our tutorial shows how to put up the shelf.|Informal: «un tuto»
un mot-clé|a keyword|Quel mot-clé vos clients utilisent-ils ?|Which keyword do your customers use?|Plural: des mots-clés
une fiche produit|a product page, a product description|La fiche produit ne donne pas les dimensions.|The product page doesn't give the dimensions.
valider sa commande|to confirm one's order|J'ai oublié de valider ma commande.|I forgot to confirm my order.
une application mobile|a mobile app|L'application mobile est plus pratique que le site.|The mobile app is handier than the website.|Short form: «une appli»
mettre en ligne|to put online, to upload|Nous mettrons les photos en ligne lundi.|We'll put the photos online on Monday.
une lettre d'information|a newsletter|Notre lettre d'information paraît le premier jeudi du mois.|Our newsletter comes out on the first Thursday of the month.|Common anglicism: «une newsletter»; Québec: «une infolettre»
se désabonner de|to unsubscribe from|Un clic suffit pour se désabonner.|One click is enough to unsubscribe.
le trafic|(web) traffic|Le trafic du site double pendant les fêtes.|Traffic on the site doubles over the holidays.
un visiteur / une visiteuse|a visitor|La plupart des visiteurs viennent de leur téléphone.|Most visitors come from their phones.
un internaute|an internet user|Les internautes comparent tout avant d'acheter.|Internet users compare everything before buying.
un formulaire|a form|Remplissez le formulaire de contact.|Fill in the contact form.
un comparateur de prix|a price comparison site|J'ai trouvé ce vol sur un comparateur de prix.|I found this flight on a price comparison site.
une place de marché|an online marketplace|Beaucoup d'artisans débutent sur une place de marché.|Many craftspeople start out on an online marketplace.|Many people say «une marketplace»
une vente flash|a flash sale|La vente flash se termine à minuit.|The flash sale ends at midnight.
la vente à distance|distance selling|La vente à distance a ses propres règles.|Distance selling has its own rules.
le droit de rétractation|the right to cancel a purchase|Vous avez quatorze jours pour exercer votre droit de rétractation.|You have fourteen days to use your right to cancel.|EU rule for most online purchases
les conditions générales de vente (f. pl.)|the terms and conditions of sale|Cochez la case pour accepter les conditions générales de vente.|Tick the box to accept the terms and conditions.|Abbreviation: CGV
un mot-dièse|a hashtag|Ajoutez deux ou trois mots-dièses sous la photo.|Add two or three hashtags under the photo.|The official word; most people say «un hashtag». Québec: «un mot-clic»
un témoin de connexion|a cookie|Vous pouvez refuser les témoins de connexion.|You can refuse cookies.|The official word; everybody says «un cookie»
sécurisé / sécurisée|secure|Cette page n'est pas sécurisée, ne payez pas.|This page isn't secure, don't pay.|English «secure»: a site is «sécurisé», a street is «sûre»
un influenceur / une influenceuse|an influencer|L'influenceuse a présenté notre crème en vidéo.|The influencer presented our cream in a video.
du contenu|content|Il nous faut du contenu pour les réseaux.|We need content for social media.|Uncountable here; «des contenus» is also heard
une collaboration commerciale|a paid partnership|La mention «collaboration commerciale» doit être visible.|The words "paid partnership" must be visible.
une communauté|a community|Il anime une communauté de passionnés de cuisine.|He runs a community of cooking enthusiasts.
un animateur / une animatrice de communauté|a community manager|L'animatrice de communauté répond aux messages le week-end.|The community manager answers messages at the weekend.|In France often «un community manager»
modérer|to moderate|Qui modère les commentaires le soir ?|Who moderates the comments in the evening?
un faux avis|a fake review|Ces dix faux avis se ressemblent tous.|These ten fake reviews all look the same.
le référencement|search engine optimisation (SEO)|Un bon référencement prend plusieurs mois.|Good SEO takes several months.|«Naturel» = unpaid; «payant» = paid
être bien référencé|to rank well in search results|Votre blog est bien référencé pour le mot «randonnée».|Your blog ranks well for the word "hiking".
un hébergeur|a web host|Le site est en panne à cause de l'hébergeur.|The site is down because of the web host.|From «héberger»: to give someone a bed
un nom de domaine|a domain name|Réservez vite votre nom de domaine.|Reserve your domain name quickly.
un taux de conversion|a conversion rate|Avec des photos nettes, le taux de conversion augmente.|With sharp photos, the conversion rate goes up.
un abandon de panier|an abandoned basket|Des frais cachés expliquent beaucoup d'abandons de panier.|Hidden charges explain a lot of abandoned baskets.
un parcours d'achat|a customer journey|Le parcours d'achat compte trop d'étapes.|The customer journey has too many steps.
convivial / conviviale|user-friendly|Le menu est convivial, même pour un débutant.|The menu is user-friendly, even for a beginner.|For a party or a meal: friendly, warm
une refonte|a redesign, an overhaul|La refonte du site prendra tout l'hiver.|The redesign of the site will take all winter.
la portée|reach (of a post)|La portée de nos vidéos baisse le dimanche.|The reach of our videos drops on Sundays.
faire le buzz|to go viral, to create a buzz|Sa réponse au client a fait le buzz.|Her reply to the customer went viral.|Informal; also «devenir viral»
'''),
dict(t="Commandes, livraisons et logistique", en="Orders, deliveries and logistics", w='''
une commande|an order|Votre commande est prête.|Your order is ready.
livrer|to deliver|Pouvez-vous livrer au troisième étage ?|Can you deliver to the third floor?|You deliver a thing: «livrer un colis à quelqu'un»
une livraison|a delivery|La livraison est prévue mercredi matin.|The delivery is due on Wednesday morning.
un colis|a parcel|Un colis est arrivé pour vous.|A parcel has arrived for you.|Same form in the plural: des colis
commander|to order|J'ai commandé vingt cartons de papier.|I've ordered twenty boxes of paper.|The same verb in a restaurant and in the army
passer une commande|to place an order|Je voudrais passer une commande par téléphone.|I'd like to place an order by phone.|You «pass» an order in French
en stock|in stock|Ce modèle est en stock en bleu.|This model is in stock in blue.
un délai de livraison|a delivery time|Quel est le délai de livraison pour Nantes ?|What is the delivery time for Nantes?|False friend: «un délai» is a time allowed; a delay is «un retard»
un paquet|a package, a packet|Le paquet est chez la voisine.|The package is at the neighbour's.|A little bigger or more official: «un colis»
épuisé / épuisée|sold out|Cette taille est déjà épuisée.|This size is already sold out.|Of a person: exhausted
un numéro de suivi|a tracking number|Voici votre numéro de suivi.|Here is your tracking number.
suivre un colis|to track a parcel|Vous pouvez suivre votre colis en temps réel.|You can track your parcel in real time.
un carton|a cardboard box|Ce carton est trop petit pour l'imprimante.|This box is too small for the printer.
expédier|to ship, to send|Nous expédions les commandes avant midi.|We ship orders before noon.
un camion|a lorry, a truck|Le camion ne passe pas dans cette rue.|The lorry can't get down this street.
une rupture de stock|an out-of-stock situation|Une rupture de stock nous oblige à attendre.|We're having to wait because the stock has run out.|«Être en rupture de stock»: to be out of stock
un transporteur|a carrier, a haulier|Le transporteur a perdu deux colis.|The carrier has lost two parcels.
un bon de livraison|a delivery note|Signez le bon de livraison en bas, s'il vous plaît.|Please sign the delivery note at the bottom.|«Un bon» is a slip of paper here
un bon de commande|a purchase order, an order form|Rappelez le numéro du bon de commande.|Quote the purchase order number.
un emballage|packaging|L'emballage est en carton recyclé.|The packaging is made of recycled cardboard.
un point relais|a pick-up point|Je préfère retirer mes achats dans un point relais.|I prefer to collect my purchases from a pick-up point.
à domicile|to your home, at home|Nous livrons à domicile sept jours sur sept.|We deliver to your home seven days a week.
annuler une commande|to cancel an order|Il est trop tard pour annuler la commande.|It's too late to cancel the order.
emballer|to wrap, to pack|Emballez bien les verres.|Pack the glasses carefully.|Informally «ça m'emballe»: I'm keen on it
déballer|to unpack|On a déballé les ordinateurs ce matin.|We unpacked the computers this morning.
fragile|fragile|Attention, c'est fragile !|Careful, it's fragile!
peser|to weigh|La caisse pèse plus de trente kilos.|The crate weighs more than thirty kilos.
charger|to load|Deux personnes chargent la camionnette.|Two people are loading the van.
décharger|to unload|Aidez-moi à décharger les palettes.|Help me unload the pallets.
une camionnette|a van|La camionnette de l'atelier est au garage.|The workshop van is at the garage.|The ending -ette makes it small: a little lorry
un chauffeur|a driver|Le chauffeur attend un papier signé.|The driver is waiting for a signed document.|Women: «une chauffeuse» or «une chauffeure»
un inventaire|a stocktake, an inventory|Le magasin ferme demain pour inventaire.|The shop is closed tomorrow for stocktaking.
une réserve|a stockroom|Je vais vérifier dans la réserve.|I'll go and check in the stockroom.
un magasinier / une magasinière|a warehouse worker, a storekeeper|Le magasinier range les pièces par taille.|The storekeeper sorts the parts by size.|«Un magasin» was first a storeroom
une palette|a pallet|Chaque palette contient quarante sacs.|Each pallet holds forty sacks.|Also a painter's palette
un chariot élévateur|a forklift truck|Il faut une formation pour conduire un chariot élévateur.|You need training to drive a forklift truck.
un préparateur / une préparatrice de commandes|an order picker|Les préparateurs de commandes marchent beaucoup.|Order pickers walk a lot.
la logistique|logistics|La logistique du festival est un vrai casse-tête.|The logistics of the festival are a real headache.|Singular in French
en cours de livraison|out for delivery|Votre commande est en cours de livraison.|Your order is out for delivery.
une adresse de livraison|a delivery address|L'adresse de livraison est différente de la mienne.|The delivery address is different from mine.
un avis de passage|a missed-delivery card|J'ai trouvé un avis de passage sur ma porte.|I found a missed-delivery card on my door.
contre signature|on signature|Le paquet est remis contre signature.|The package is handed over on signature.
un itinéraire|a route|Le logiciel calcule le meilleur itinéraire.|The software works out the best route.
une tournée|a round, a delivery run|Sa tournée commence à six heures.|His round starts at six.|Also a tour of concerts, or a round of drinks
un quai de chargement|a loading bay|Garez-vous devant le quai de chargement.|Park in front of the loading bay.
volumineux / volumineuse|bulky|Les articles volumineux sont livrés par deux personnes.|Bulky items are delivered by two people.
périssable|perishable|Les fruits et autres denrées périssables partent en premier.|Fruit and other perishable goods leave first.
la chaîne du froid|the cold chain|La glace a fondu : la chaîne du froid a été rompue.|The ice cream has melted: the cold chain was broken.
s'approvisionner en|to get supplies of|Le boulanger s'approvisionne en farine au moulin.|The baker gets his flour from the mill.
réapprovisionner|to restock|On réapprovisionne les rayons la nuit.|The shelves are restocked at night.
une chaîne d'approvisionnement|a supply chain|La grève bloque toute la chaîne d'approvisionnement.|The strike is blocking the whole supply chain.
une pénurie|a shortage|Une pénurie de verre retarde les travaux.|A shortage of glass is delaying the work.
un lot|a batch|Tout le lot est à retirer de la vente.|The whole batch must be taken off sale.|Also a prize in a draw: «le gros lot», the jackpot
la traçabilité|traceability|La traçabilité de la viande est obligatoire.|The traceability of meat is compulsory.
acheminer|to transport, to convey|Les vaccins sont acheminés en avion.|The vaccines are transported by plane.
écouler un stock|to clear stock, to sell off stock|Nous devons écouler ce stock avant Noël.|We have to clear this stock before Christmas.|Water flows («coule»); stock flows out
à flux tendu|just in time|Le garage travaille à flux tendu, sans réserve.|The garage works just in time, with no reserve stock.|Literally «with a tight flow»; also «en flux tendus»
le dernier kilomètre|the last mile|Pour le dernier kilomètre, ils utilisent des vélos.|For the last mile, they use bikes.
honorer une commande|to fulfil an order|Sans ces pièces, impossible d'honorer la commande.|Without these parts, we can't fulfil the order.|Formal; you «honour» it as you would a promise
'''),
dict(t="Le service client et les réclamations", en="Customer service and complaints", w='''
le service client|customer service|Appelez le service client avant dix-huit heures.|Call customer service before six p.m.
une réclamation|a complaint|Je vous écris pour faire une réclamation.|I'm writing to make a complaint.|False friend: not a reclamation
Je suis désolé. / Je suis désolée.|I'm sorry.|Je suis désolé, nous n'avons plus cette taille.|I'm sorry, we no longer have this size.|Women write «désolée»: same sound
rembourser|to refund, to pay back|On m'a remboursé en deux jours.|They refunded me in two days.
un remboursement|a refund|J'attends toujours mon remboursement.|I'm still waiting for my refund.
échanger|to exchange|Je voudrais échanger ce pull contre un plus grand.|I'd like to exchange this jumper for a bigger one.|Exchange A for B: «échanger A contre B»
en panne|out of order, broken down|Le lave-vaisselle est en panne depuis lundi.|The dishwasher has been out of order since Monday.
Que puis-je faire pour vous ?|What can I do for you?|Bonjour madame, que puis-je faire pour vous ?|Good morning, madam, what can I do for you?|Polite: «puis-je» replaces «peux-je», which doesn't exist
une garantie|a guarantee, a warranty|La garantie couvre les pièces pendant deux ans.|The warranty covers parts for two years.
cassé / cassée|broken|La poignée est arrivée cassée.|The handle arrived broken.
réparer|to repair, to fix|Est-ce que ça vaut la peine de le réparer ?|Is it worth repairing?
Je m'en occupe tout de suite.|I'll see to it right away.|Ne vous inquiétez pas, je m'en occupe tout de suite.|Don't worry, I'll see to it right away.
une erreur|a mistake, an error|C'est une erreur de notre part.|It's a mistake on our part.
se plaindre de|to complain about|Plusieurs clients se plaignent du bruit.|Several customers are complaining about the noise.
satisfait / satisfaite|satisfied|Êtes-vous satisfait de votre achat ?|Are you satisfied with your purchase?|Satisfied with: «satisfait de»
mécontent / mécontente|unhappy, dissatisfied|Un client mécontent en parle à ses voisins.|An unhappy customer tells the neighbours about it.
retourner un article|to return an item|Comment retourner un article trop petit ?|How do I return an item that is too small?
un échange|an exchange|L'échange est possible pendant un mois.|Exchanges are possible for a month.
abîmé / abîmée|damaged|Le canapé est abîmé sur le côté.|The sofa is damaged on the side.
une réparation|a repair|La réparation coûte plus cher qu'un appareil neuf.|The repair costs more than a new appliance.
Il manque une pièce.|There's a part missing.|Il manque une pièce dans le carton.|There's a part missing from the box.|«Il manque» never changes: il manque deux vis
Veuillez nous excuser pour ce retard.|Please accept our apologies for this delay.|Veuillez nous excuser pour ce retard inhabituel.|Please accept our apologies for this unusual delay.|«Veuillez» is the polite imperative of «vouloir»
marcher|to work (of a machine)|La télécommande ne marche plus.|The remote control doesn't work any more.|Also to walk; more formal: «fonctionner»
une file d'attente|a queue, a waiting line|Vous êtes troisième dans la file d'attente.|You are third in the queue.
le service après-vente|after-sales service|Le service après-vente répare aussi les anciens modèles.|After-sales service also repairs older models.|Abbreviation: le SAV
sous garantie|under warranty|Votre montre est encore sous garantie.|Your watch is still under warranty.
une preuve d'achat|proof of purchase|Une photo du ticket suffit comme preuve d'achat.|A photo of the receipt is enough as proof of purchase.
un mode d'emploi|instructions for use|Le mode d'emploi n'est qu'en anglais.|The instructions are only in English.|Also «une notice»
une enquête de satisfaction|a satisfaction survey|Répondez à notre enquête de satisfaction en deux minutes.|Answer our satisfaction survey in two minutes.
un centre d'appels|a call centre|Le centre d'appels ferme à vingt heures.|The call centre closes at eight p.m.
Je voudrais parler à un responsable.|I'd like to speak to a manager.|Cela suffit, je voudrais parler à un responsable.|That's enough, I'd like to speak to a manager.
Ce n'est pas normal.|This isn't right.|Trois semaines sans réponse, ce n'est pas normal.|Three weeks without an answer: this isn't right.|A firm complaint: it means «not acceptable», not «unusual»
Nous faisons le nécessaire.|We're taking care of it.|Merci de votre appel, nous faisons le nécessaire.|Thank you for calling, we're taking care of it.
Merci de votre compréhension.|Thank you for your understanding.|L'ascenseur est arrêté. Merci de votre compréhension.|The lift is out of service. Thank you for your understanding.
défectueux / défectueuse|faulty, defective|Rapportez le chargeur défectueux en magasin.|Bring the faulty charger back to the shop.
un bon d'achat|a gift voucher, a store voucher|Ils m'ont offert un bon d'achat de vingt euros.|They gave me a twenty-euro voucher.
un avoir|a credit note, store credit|Je préfère un avoir à un échange.|I'd rather have a credit note than an exchange.|The verb «avoir» used as a noun: what you have with the shop
un geste commercial|a goodwill gesture|Pouvez-vous faire un geste commercial ?|Could you make a goodwill gesture?|The polite way to ask for a discount after a problem
présenter ses excuses|to apologise|Le directeur a présenté ses excuses par écrit.|The manager apologised in writing.
Je comprends votre mécontentement.|I understand your frustration.|Je comprends votre mécontentement et je vais vous aider.|I understand your frustration and I'm going to help you.
traiter une réclamation|to deal with a complaint|Nous traitons votre réclamation en priorité.|We're dealing with your complaint as a priority.
arranger|to sort out, to fix|Ne vous inquiétez pas, on va arranger ça.|Don't worry, we'll sort it out.|False friend: to arrange a meeting is «organiser»
une pièce détachée|a spare part|Les pièces détachées viennent d'Allemagne.|The spare parts come from Germany.
un dépannage|an emergency repair, a call-out|Le dépannage est possible même le dimanche.|Emergency repairs are possible even on Sundays.|From «une panne»: taking the breakdown away
un désagrément|an inconvenience|Nous regrettons ce désagrément.|We are sorry for this inconvenience.|Formal, in letters and announcements
une anomalie|a fault, something wrong|Signalez-nous toute anomalie à la réception.|Tell us about anything wrong on receipt.|A neutral, formal word for a problem
la satisfaction client|customer satisfaction|La satisfaction client passe avant tout.|Customer satisfaction comes first.
une foire aux questions|FAQ, frequently asked questions|La réponse est dans la foire aux questions.|The answer is in the FAQ.|Chosen to keep the letters FAQ in French
une réponse type|a standard reply|J'ai reçu une réponse type, rien de personnel.|I got a standard reply, nothing personal.
prendre en charge|to cover, to take care of|Les frais de retour sont pris en charge par le vendeur.|Return costs are covered by the seller.
à nos frais|at our expense|Nous reprenons l'appareil à nos frais.|We'll take the appliance back at our expense.
garder son calme|to keep calm|Même au téléphone, il garde son calme.|Even on the phone, he keeps calm.
courtois / courtoise|courteous, polite|Restez courtois, même si on vous crie dessus.|Stay polite, even if people shout at you.
faire preuve d'empathie|to show empathy|Un bon agent fait preuve d'empathie.|A good agent shows empathy.
conforme à|as described, matching|Le tapis reçu n'est pas conforme à la photo.|The rug I received doesn't match the photo.
un dédommagement|compensation|Après le vol annulé, elle a demandé un dédommagement.|After the cancelled flight, she asked for compensation.
un vice caché|a hidden defect|L'acheteur a découvert un vice caché dans le moteur.|The buyer discovered a hidden defect in the engine.|A legal term: «vice» here is a flaw, not a bad habit
en dernier recours|as a last resort|En dernier recours, contactez une association de consommateurs.|As a last resort, contact a consumer association.
obtenir gain de cause|to win one's case|Après trois lettres, j'ai obtenu gain de cause.|After three letters, I won my case.
'''),
dict(t="Le commerce international", en="International trade", w='''
exporter|to export|Nous exportons du vin vers le Japon.|We export wine to Japan.|Export to a country: «vers» or «au, en, aux»
importer|to import|Elle importe des tissus d'Inde.|She imports fabrics from India.|«Importer» also means to matter: peu importe, never mind
à l'étranger|abroad|Nous avons trois clients à l'étranger.|We have three customers abroad.|«Un étranger» is a foreigner
la douane|customs|Le colis est bloqué à la douane.|The parcel is stuck in customs.|Singular in French
un marché étranger|a foreign market|Chaque marché étranger a ses habitudes.|Every foreign market has its own habits.
une marchandise|goods, merchandise|La marchandise voyage par bateau.|The goods travel by ship.
une exportation|an export|Les exportations de fromage progressent.|Cheese exports are rising.
une importation|an import|L'importation de ce produit est interdite.|Importing this product is prohibited.
la frontière|the border|Les camions attendent à la frontière.|The lorries are waiting at the border.
les droits de douane (m. pl.)|customs duties, tariffs|Qui paie les droits de douane, vous ou moi ?|Who pays the customs duties, you or me?|False friend: «un tarif» is usually just a price
une devise|a (foreign) currency|Acceptez-vous les devises étrangères ?|Do you accept foreign currencies?|Also a motto: «Liberté, Égalité, Fraternité»
le taux de change|the exchange rate|Le taux de change nous est favorable ce mois-ci.|The exchange rate is in our favour this month.
un conteneur|a (shipping) container|Le conteneur arrive au Havre dimanche.|The container arrives in Le Havre on Sunday.
un port|a port, a harbour|Les machines sont restées dix jours au port.|The machines stayed at the port for ten days.
l'Union européenne (f.)|the European Union|La Suisse ne fait pas partie de l'Union européenne.|Switzerland isn't part of the European Union.|Abbreviation: l'UE
la zone euro|the eurozone|Dans la zone euro, le change ne pose pas de problème.|In the eurozone, exchange rates aren't a problem.
fabriqué en / au / aux|made in|Ces chaussures sont fabriquées au Portugal.|These shoes are made in Portugal.|en + feminine country, au + masculine, aux + plural
le pays d'origine|the country of origin|Indiquez le pays d'origine sur l'étiquette.|State the country of origin on the label.
un importateur / une importatrice|an importer|L'importateur contrôle chaque arrivage de café.|The importer checks every shipment of coffee.
un exportateur / une exportatrice|an exporter|Le Canada est un grand exportateur de blé.|Canada is a major exporter of wheat.
un douanier / une douanière|a customs officer|Le douanier a ouvert deux cartons.|The customs officer opened two boxes.
un distributeur / une distributrice|a distributor|Nous cherchons un distributeur en Pologne.|We're looking for a distributor in Poland.|«Un distributeur» is also a vending or cash machine
un partenaire commercial|a trading partner|L'Allemagne est un partenaire commercial important.|Germany is an important trading partner.
le décalage horaire|the time difference, jet lag|Avec le décalage horaire, on s'appelle tôt le matin.|With the time difference, we call each other early in the morning.
une barrière linguistique|a language barrier|Un collègue bilingue nous aide à passer la barrière linguistique.|A bilingual colleague helps us get past the language barrier.
une traduction assermentée|a certified translation|Les autorités exigent une traduction assermentée.|The authorities require a certified translation.|Made by a sworn translator, from «le serment», oath
le commerce extérieur|foreign trade|Le commerce extérieur dépend beaucoup de l'énergie.|Foreign trade depends heavily on energy.
une déclaration en douane|a customs declaration|Remplissez la déclaration en douane en ligne.|Fill in the customs declaration online.
une matière première|a raw material|Le prix des matières premières change chaque jour.|The price of raw materials changes every day.
un accord commercial|a trade agreement|Les deux pays ont signé un accord commercial.|The two countries have signed a trade agreement.
le libre-échange|free trade|Tout le monde n'est pas favorable au libre-échange.|Not everyone is in favour of free trade.
la mondialisation|globalisation|La mondialisation a changé notre métier.|Globalisation has changed our trade.
le fret|freight|Le fret aérien coûte plus cher que le maritime.|Air freight costs more than sea freight.
un navire|a ship|Le navire a pris du retard à cause du vent.|The ship was delayed by the wind.|Formal; in conversation «un bateau»
par voie maritime|by sea|Les voitures sont envoyées par voie maritime.|The cars are sent by sea.|Same pattern: par voie aérienne, par voie terrestre
conquérir un marché|to win a market, to conquer a market|Ils ont mis dix ans à conquérir le marché chinois.|It took them ten years to conquer the Chinese market.
une licence d'exportation|an export licence|Sans licence d'exportation, rien ne part.|Without an export licence, nothing leaves.|«Une licence» is also a three-year degree
une norme|a standard|Ces prises ne respectent pas la norme européenne.|These sockets don't meet the European standard.
un certificat d'origine|a certificate of origin|Le client réclame le certificat d'origine.|The customer is asking for the certificate of origin.
dédouaner|to clear through customs|La cargaison sera dédouanée demain.|The cargo will be cleared through customs tomorrow.|The noun: «le dédouanement»
un transitaire|a freight forwarder|Le transitaire s'occupe de tous les papiers.|The freight forwarder handles all the paperwork.
une cargaison|a cargo|Une partie de la cargaison a pris l'eau.|Part of the cargo got wet.|«Un cargo» is the ship, not what it carries
un Incoterm|an Incoterm (international delivery term)|Précisez l'Incoterm choisi dans chaque offre.|Specify the chosen Incoterm in every offer.|It says who pays for transport and who bears the risk
départ usine|ex works (EXW)|Le prix départ usine ne comprend pas le transport.|The ex works price doesn't include transport.|The buyer collects the goods at the seller's door
franco à bord|free on board (FOB)|Nous livrons franco à bord à Marseille.|We deliver free on board in Marseille.|Abbreviation: FAB, but most people write FOB
une barrière commerciale|a trade barrier|Les règles d'étiquetage deviennent parfois une barrière commerciale.|Labelling rules sometimes become a trade barrier.
un quota|a quota|Le quota de pêche est déjà atteint.|The fishing quota has already been reached.
un pays émergent|an emerging country|La demande vient surtout des pays émergents.|Demand comes mainly from emerging countries.
une escale|a stopover, a port of call|Le bateau fait escale à Tanger.|The ship calls at Tangier.|«Faire escale» has no article; planes do it too
le commerce équitable|fair trade|Ce chocolat est issu du commerce équitable.|This chocolate is fair trade.
la balance commerciale|the balance of trade|La balance commerciale du pays s'améliore.|The country's balance of trade is improving.
un excédent commercial|a trade surplus|Le pays affiche un excédent commercial grâce au gaz.|The country is showing a trade surplus thanks to gas.|The opposite: «un déficit commercial»
une fluctuation|a fluctuation|Les fluctuations du dollar compliquent nos calculs.|The dollar's fluctuations complicate our calculations.
relocaliser|to bring production back home|Une partie des ateliers sera relocalisée en Bretagne.|Some of the workshops will be brought back to Brittany.|The opposite, «délocaliser», is to move work abroad
la contrefaçon|counterfeiting, fakes|Ces sacs sont de la contrefaçon.|These bags are fakes.|One fake item: «une contrefaçon»
un embargo|an embargo|L'embargo touche aussi les pièces d'avion.|The embargo also affects aircraft parts.
transiter par|to pass through (in transit)|Les fleurs transitent par les Pays-Bas.|The flowers pass through the Netherlands.
le protectionnisme|protectionism|Le protectionnisme gagne du terrain.|Protectionism is gaining ground.
affréter|to charter|Ils ont affrété un avion pour livrer les masques.|They chartered a plane to deliver the masks.|From «le fret», freight
un connaissement|a bill of lading|Le capitaine signe le connaissement au départ.|The captain signs the bill of lading on departure.|The sea document: receipt, contract and title to the goods
'''),
]
