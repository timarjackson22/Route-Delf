"""Route DELF: business deck 6, money and law in the company: accounting, results, taxes, the economy, business law, starting up.
Format: tools/fr/CONTENT_BRIEFS.md section 10. Check: python3 -B tools/fr/check_biz.py 6"""
B = [
dict(t="La comptabilité", en="Accounting", w='''
la comptabilité|accounting, bookkeeping|Je fais la comptabilité le vendredi matin.|I do the accounts on Friday mornings.|colleagues shorten it to «la compta»
les comptes (m. pl.)|the accounts, the books|Les comptes sont justes ce mois-ci.|The accounts are right this month.
une dépense|an expense, spending|Je note toutes mes dépenses dans un tableau.|I write down all my expenses in a table.
un coût|a cost|Le coût du transport est trop élevé.|The transport cost is too high.|the family: coûter, coûteux
les frais (m. pl.)|expenses, costs|Les frais de déplacement sont remboursés chaque mois.|Travel expenses are reimbursed every month.|always plural
un total|a total|Le total ne correspond pas aux tickets.|The total doesn't match the receipts.|the plural is des totaux
la petite caisse|petty cash|On paie les timbres avec la petite caisse.|We pay for stamps out of petty cash.
un justificatif|a supporting document, proof|Sans justificatif, on ne peut pas vous rembourser.|Without a supporting document, we can't reimburse you.|from justifier: the paper that justifies the expense
noter une dépense|to record an expense|N'oubliez pas de noter cette dépense.|Don't forget to record this expense.
additionner|to add up|J'additionne les tickets à la fin de la semaine.|I add up the receipts at the end of the week.
une différence|a difference|Je ne comprends pas cette différence de deux euros.|I don't understand this two-euro difference.
se faire rembourser|to get your money back, to claim back|Je me suis fait rembourser le taxi.|I claimed the taxi back.
calculer|to calculate, to work out|Calculez d'abord le total hors frais.|First work out the total without expenses.
vérifier les comptes|to check the accounts|Deux personnes vérifient les comptes avant l'envoi.|Two people check the accounts before they are sent.
une erreur de calcul|a miscalculation|Il y a une erreur de calcul à la ligne 12.|There's a miscalculation in line 12.
tenir la comptabilité|to keep the books|Qui tient la comptabilité de l'association ?|Who keeps the association's books?
un expert-comptable / une experte-comptable|a chartered accountant|Notre expert-comptable passe une fois par trimestre.|Our accountant comes once a quarter.|usually an outside firm; Québec: CPA, comptable professionnel agréé
un cabinet comptable|an accounting firm|Elle travaille dans un petit cabinet comptable.|She works in a small accounting firm.|professionals (lawyers, doctors, accountants) have un cabinet
un logiciel de comptabilité|accounting software|Le nouveau logiciel de comptabilité fait les totaux tout seul.|The new accounting software does the totals by itself.|un logiciel can be counted; «software» can't
une colonne|a column|La colonne de droite indique les entrées d'argent.|The right-hand column shows the money coming in.
l'argent liquide (m.)|cash|Nous acceptons très peu d'argent liquide.|We take very little cash.|also: payer en espèces
se tromper de|to get the wrong (one)|Attention, tu t'es trompé de colonne.|Careful, you've got the wrong column.
pointer|to tick off, to check off|Je pointe chaque ligne avec un crayon.|I tick off every line with a pencil.
les charges (f. pl.)|expenses, overheads|Le loyer est une de nos plus grosses charges.|Rent is one of our biggest overheads.|in the accounts, charges is the opposite of produits
les produits (m. pl.)|income, revenue (in the accounts)|Les produits sont inscrits en face des charges.|Income is entered opposite expenses.|not only «products»: in the accounts it means income
les frais généraux (m. pl.)|overheads|Il faut réduire les frais généraux cette année.|We have to cut overheads this year.
une charge fixe|a fixed cost|L'abonnement au logiciel est une charge fixe.|The software subscription is a fixed cost.
une charge variable|a variable cost|L'emballage est une charge variable, il suit les ventes.|Packaging is a variable cost: it follows sales.
un exercice comptable|a financial year, fiscal year|Notre exercice comptable se termine le 30 juin.|Our financial year ends on 30 June.|not a physical exercise: here it is the accounting period
la clôture des comptes|the closing of the accounts|La clôture des comptes nous prend deux semaines.|Closing the accounts takes us two weeks.
clôturer|to close (accounts, a year)|Nous clôturons l'année à la fin du mois.|We're closing the year at the end of the month.
une écriture comptable|an accounting entry|Chaque écriture comptable porte une date et un numéro.|Every accounting entry has a date and a number.|from écrire: the entry used to be written by hand
saisir une écriture|to enter an item, to post an entry|Je saisis les écritures au fur et à mesure.|I post the entries as I go along.
comptabiliser|to enter in the accounts, to book|Ce repas n'est pas encore comptabilisé.|This meal hasn't been entered in the accounts yet.|the p is silent, as in compter
le débit|the debit side|Cette somme va au débit, pas de l'autre côté.|This sum goes on the debit side, not the other one.
le crédit d'un compte|the credit side of an account|La vente s'inscrit au crédit du compte.|The sale is entered on the credit side of the account.
la tenue des comptes|bookkeeping, keeping the accounts|La tenue des comptes prend une heure par jour.|Bookkeeping takes an hour a day.
conserver|to keep, to retain|Il faut conserver ces documents pendant dix ans.|These documents must be kept for ten years.|ten years is the legal period for accounts in France
le livre de caisse|the cash book|Notez chaque sortie dans le livre de caisse.|Write down every sum paid out in the cash book.
le grand livre|the general ledger|Le grand livre regroupe tous les comptes.|The general ledger brings all the accounts together.
le plan comptable|the chart of accounts|Dans le plan comptable, les achats commencent par 60.|In the chart of accounts, purchases start with 60.|France has an official one: every charge begins with 6, every produit with 7
une pièce comptable|an accounting document, voucher|Classez les pièces comptables par date.|File the accounting documents by date.
un relevé|a statement|Comparez le relevé avec nos écritures.|Compare the statement with our entries.
un rapprochement|a reconciliation|Le rapprochement est juste, tout correspond.|The reconciliation is right, everything matches.|from proche: you bring two lists close together
la comptabilité en partie double|double-entry bookkeeping|En comptabilité en partie double, tout s'écrit deux fois.|In double-entry bookkeeping, everything is written twice.
la comptabilité analytique|cost accounting|La comptabilité analytique montre le coût de chaque produit.|Cost accounting shows the cost of each product.
le prix de revient|the cost price|Vendre sous le prix de revient, c'est perdre de l'argent.|Selling below cost price means losing money.
répartir les coûts|to split, to allocate costs|Comment répartir les coûts entre les trois ateliers ?|How should we allocate costs between the three workshops?
imputer à|to charge to, to allocate to|Imputez cette dépense au service informatique.|Charge this expense to the IT department.
une immobilisation|a fixed asset|Une machine achetée pour dix ans est une immobilisation.|A machine bought for ten years is a fixed asset.
amortir|to depreciate, to write off|On amortit le matériel informatique sur trois ans.|We depreciate computer equipment over three years.|in everyday French also: to get your money's worth out of something
un amortissement|depreciation|L'amortissement du camion se termine cette année.|The depreciation on the lorry ends this year.
une provision|a provision, money set aside|Nous avons fait une provision pour ce client en difficulté.|We've set money aside for this client in trouble.|les provisions (plural) are food supplies
hors taxes (HT)|before tax, excluding VAT|Saisissez toujours le montant hors taxes.|Always enter the amount excluding tax.|you see 50 € HT; the opposite is TTC
un audit|an audit|L'audit commence lundi, préparez les dossiers.|The audit starts on Monday, get the files ready.
auditer|to audit|Un cabinet extérieur va auditer nos comptes.|An outside firm is going to audit our accounts.
un commissaire aux comptes|a statutory auditor|Le commissaire aux comptes a tout validé sans réserve.|The statutory auditor approved everything without reservations.|the law requires one above a certain size; Québec: un vérificateur, un auditeur
certifier les comptes|to certify the accounts|Les comptes ont été certifiés la semaine dernière.|The accounts were certified last week.
une image fidèle|a true and fair view|Les comptes doivent donner une image fidèle de l'entreprise.|The accounts must give a true and fair view of the company.|the set formula in French accounting law
'''),
dict(t="Le bilan et les résultats", en="Balance sheet and results", w='''
le chiffre d'affaires|turnover, revenue|Notre chiffre d'affaires augmente un peu chaque année.|Our turnover goes up a little every year.|CA for short; it counts sales, not profit
un bénéfice|a profit|Cette année, nous faisons enfin un bénéfice.|This year we're finally making a profit.|false friend: a staff benefit is un avantage
une bonne année|a good year|C'est une bonne année pour toute l'équipe.|It's a good year for the whole team.
la valeur|value, worth|La valeur du bâtiment a doublé.|The building's value has doubled.
un budget|a budget|Nous n'avons plus de budget pour ce projet.|We have no budget left for this project.
couvrir les frais|to cover the costs|Le prix du billet couvre à peine les frais.|The ticket price barely covers the costs.
être dans le vert|to be in the black|Pour la première fois, nous sommes dans le vert.|For the first time, we're in the black.|French uses green where English uses black
rentable|profitable|Le restaurant est rentable depuis deux ans.|The restaurant has been profitable for two years.
la rentabilité|profitability|La rentabilité du site de Lyon nous inquiète.|The profitability of the Lyon site worries us.
une marge|a margin|Sur les boissons, la marge est confortable.|The margin on drinks is comfortable.
faire des économies|to save money, to make savings|On peut faire des économies sur l'électricité.|We can save money on electricity.
prévoir un budget|to set aside, to plan a budget|Il faut prévoir un budget pour la formation.|We need to plan a budget for training.
dépasser le budget|to go over budget|Les travaux ont dépassé le budget de 10 %.|The building work went 10% over budget.|French puts a space before %
dans le rouge|in the red|Le mois de janvier est toujours dans le rouge.|January is always in the red.
un bilan|a balance sheet|Le bilan montre ce que l'entreprise possède et doit.|The balance sheet shows what the company owns and owes.|faire le bilan also means to take stock of something
l'actif (m.)|assets (on the balance sheet)|Les machines figurent à l'actif.|The machines appear under assets.|always the left-hand side of a French balance sheet
le passif|liabilities (on the balance sheet)|Les dettes apparaissent au passif.|Debts appear under liabilities.
endetté|in debt|Le magasin est endetté depuis son ouverture.|The shop has been in debt since it opened.
une créance|a debt owed to you, a receivable|Cette créance date de six mois, relancez le client.|This receivable is six months old, chase the customer.|the opposite of une dette: someone owes you
les stocks (m. pl.)|stock, inventory|Trop de stocks, c'est de l'argent qui dort.|Too much stock is money lying idle.
un compte de résultat|a profit and loss account|Le compte de résultat tient sur une seule page.|The profit and loss account fits on a single page.|Québec: un état des résultats
la trésorerie|cash flow, cash in hand|Notre trésorerie est un peu juste ce mois-ci.|Our cash position is a bit tight this month.|from trésor, treasure
un problème de trésorerie|a cash flow problem|Les retards de paiement nous causent des problèmes de trésorerie.|Late payments are causing us cash flow problems.
un flux de trésorerie|a cash flow|Le tableau présente les flux de trésorerie par trimestre.|The table shows cash flows by quarter.|le cash-flow is heard too; flux is the French word
les recettes (f. pl.)|takings, receipts|Les recettes du week-end couvrent le loyer.|The weekend takings cover the rent.|une recette is also a cooking recipe
une entrée d'argent|money coming in|Nous attendons une grosse entrée d'argent en mai.|We're expecting a large sum in May.
une sortie d'argent|money going out|Le mois de décembre concentre les sorties d'argent.|December is when most money goes out.
un excédent|a surplus|L'excédent sera réinvesti l'année prochaine.|The surplus will be reinvested next year.
un déficit|a deficit|Le déficit vient surtout de la hausse des loyers.|The deficit comes mainly from the rise in rents.
déficitaire|in deficit, loss-making|La ligne de bus de nuit est déficitaire.|The night bus route is loss-making.|its opposite: bénéficiaire or excédentaire
une mauvaise surprise|a nasty surprise|La facture d'eau est une mauvaise surprise.|The water bill is a nasty surprise.
équilibrer le budget|to balance the budget|Sans cette vente, impossible d'équilibrer le budget.|Without this sale, balancing the budget is impossible.
atteindre l'équilibre|to break even|Le café devrait atteindre l'équilibre à l'automne.|The café should break even in the autumn.
un seuil de rentabilité|a break-even point|Nous avons calculé le seuil de rentabilité du magasin.|We've worked out the shop's break-even point.|un seuil is a threshold: you cross it
le bénéfice net|net profit|Le bénéfice net a doublé en trois ans.|Net profit has doubled in three years.|net: the t is pronounced
la marge brute|gross margin|La marge brute baisse quand les matières premières augmentent.|Gross margin falls when raw materials go up.
le résultat d'exploitation|operating profit, operating income|Le résultat d'exploitation progresse malgré la concurrence.|Operating profit is growing despite the competition.|exploitation is neutral here: running a business
les fonds propres (m. pl.)|equity, own funds|Avec si peu de fonds propres, l'entreprise reste fragile.|With so little equity, the company is still fragile.|also: les capitaux propres
le besoin en fonds de roulement|working capital requirement|Quand les clients tardent à payer, le besoin en fonds de roulement grimpe.|When customers are slow to pay, the working capital requirement climbs.|BFR for short
limiter les dégâts|to limit the damage|Les ventes de Noël ont limité les dégâts.|Christmas sales limited the damage.
un budget prévisionnel|a projected budget|Présentez-nous un budget prévisionnel pour deux ans.|Show us a projected budget for two years.
un poste de dépense|an expense item|L'énergie est devenue un gros poste de dépense.|Energy has become a big expense item.|un poste is also a job; une poste, a post office
une performance|a performance|Ce tableau compare les performances de chaque agence.|This table compares each branch's performance.
une année record|a record year|Avec ces commandes, c'est une année record.|With these orders, it's a record year.
un centre de coûts|a cost centre|Chaque service est un centre de coûts.|Each department is a cost centre.
performant|high-performing, efficient|L'usine de Nantes est la plus performante du groupe.|The Nantes plant is the group's best performer.
un rapport annuel|an annual report|Le rapport annuel sort au mois d'avril.|The annual report comes out in April.
dégager un bénéfice|to generate a profit|L'activité dégage un bénéfice dès la première année.|The business generates a profit from the first year.|more formal than faire un bénéfice
générer|to generate|Ce service génère la moitié de nos revenus.|This service generates half of our income.
réduire les coûts|to cut costs|Comment réduire les coûts sans perdre en qualité ?|How can we cut costs without losing quality?
serrer la vis|to tighten the purse strings|La direction serre la vis sur les déplacements.|Management is clamping down on travel spending.|literally: to tighten the screw; informal
financer|to finance, to fund|Ce contrat va financer la nouvelle machine.|This contract will finance the new machine.
un retour sur investissement|a return on investment|On attend un retour sur investissement en trois ans.|We expect a return on investment within three years.|ROI is said too, letter by letter
l'endettement (m.)|debt level, indebtedness|L'endettement du groupe recule enfin.|The group's debt level is finally falling.
une charge exceptionnelle|a one-off cost|Le déménagement est une charge exceptionnelle.|The move is a one-off cost.
la santé financière|financial health|La santé financière de ce fournisseur est solide.|This supplier's financial health is sound.
une perte sèche|a dead loss|Ces invendus sont une perte sèche.|These unsold goods are a dead loss.
accuser une perte|to post a loss|La filiale accuse une perte pour la deuxième fois.|The subsidiary has posted a loss for the second time.|press style; accuser here means to show
redresser la barre|to turn things around|La nouvelle équipe a redressé la barre en un an.|The new team turned things around within a year.|a boating image: la barre is the helm
à périmètre constant|like for like|À périmètre constant, les ventes restent stables.|Like for like, sales are stable.|used in company reports: without counting firms bought or sold
'''),
dict(t="Les impôts et les taxes", en="Taxes", w='''
un impôt|a tax|L'impôt sur le revenu augmente avec le salaire.|Income tax goes up with your salary.|the circumflex marks a lost s, as in to impose
une taxe|a tax, a duty|Il y a une taxe sur les emballages.|There's a tax on packaging.|une taxe is usually on a thing or a service; impôt is the general word
payer des impôts|to pay tax|Tout le monde paie des impôts, d'une façon ou d'une autre.|Everybody pays tax, one way or another.
la TVA|VAT, value added tax|La TVA est comprise dans le prix.|VAT is included in the price.|taxe sur la valeur ajoutée; Québec: la TPS and la TVQ
toutes taxes comprises (TTC)|tax included, including VAT|Le menu est à vingt euros toutes taxes comprises.|The menu is twenty euros, tax included.|in France prices in shops include tax; in Québec tax is added at the till
un taux de TVA|a VAT rate|Quel taux de TVA s'applique aux livres ?|Which VAT rate applies to books?
les impôts (m. pl.)|the tax office, the taxman|J'ai reçu une lettre des impôts.|I've had a letter from the tax office.|everyday name for the office as well as the money
une déclaration de revenus|an income tax return|J'ai rempli ma déclaration de revenus en ligne.|I filled in my tax return online.|people also say ma feuille d'impôts
déclarer|to declare|Vous devez déclarer tous vos revenus.|You must declare all your income.
un revenu|an income|Ses revenus changent d'un mois à l'autre.|Her income changes from one month to the next.
l'impôt sur le revenu (m.)|income tax|En France, l'impôt sur le revenu est retenu chaque mois.|In France, income tax is deducted every month.
l'impôt sur les sociétés (m.)|corporation tax|Une société en perte ne paie pas d'impôt sur les sociétés.|A company making a loss pays no corporation tax.|IS for short
imposable|taxable|Cette prime est-elle imposable ?|Is this bonus taxable?
un contribuable|a taxpayer|Les contribuables ont jusqu'à minuit pour déclarer.|Taxpayers have until midnight to file.|from contribuer: the one who contributes
l'administration fiscale (f.)|the tax authorities|L'administration fiscale a répondu en dix jours.|The tax authorities replied within ten days.|officially la DGFiP; Québec: Revenu Québec
un numéro fiscal|a tax reference number|Votre numéro fiscal contient treize chiffres.|Your tax number has thirteen digits.
un avis d'imposition|a tax assessment, tax notice|Le propriétaire demande votre dernier avis d'imposition.|The landlord is asking for your latest tax notice.|often asked for as proof of income; Québec: un avis de cotisation
une case|a box (on a form)|Quelle case est-ce que je dois cocher ?|Which box do I have to tick?
remplir un formulaire|to fill in a form|Aidez-moi à remplir ce formulaire, s'il vous plaît.|Help me fill in this form, please.
un centre des impôts|a tax office (the building)|Le centre des impôts ferme à seize heures.|The tax office closes at four.
taxer|to tax|Le gouvernement veut taxer les billets d'avion.|The government wants to tax plane tickets.
exonéré de|exempt from|Les petites associations sont souvent exonérées de TVA.|Small associations are often exempt from VAT.
une exonération|an exemption|Cette zone donne droit à une exonération pendant cinq ans.|This area entitles you to a five-year exemption.
une déduction|a deduction|Le comptable a oublié une déduction.|The accountant forgot a deduction.
déduire|to deduct|Vous pouvez déduire vos frais de transport.|You can deduct your travel costs.|goes like conduire: je déduis, j'ai déduit
déductible|deductible|Les dons sont en partie déductibles.|Donations are partly deductible.
un crédit d'impôt|a tax credit|La garde d'enfants donne droit à un crédit d'impôt.|Childcare entitles you to a tax credit.|paid to you even if you owe no tax
une réduction d'impôt|a tax reduction, tax relief|Ce don m'a donné une réduction d'impôt.|This donation gave me some tax relief.
un abattement|a tax allowance|L'abattement est calculé automatiquement.|The allowance is worked out automatically.
une niche fiscale|a tax break, a loophole|Le gouvernement veut supprimer plusieurs niches fiscales.|The government wants to abolish several tax breaks.|une niche is a kennel: a small sheltered place
un régime fiscal|a tax regime, tax status|Quel régime fiscal avez-vous choisi ?|Which tax status did you choose?
la taxe foncière|property tax (paid by owners)|La taxe foncière arrive à l'automne.|The property tax bill comes in the autumn.
une tranche d'imposition|a tax bracket|Avec cette augmentation, il change de tranche d'imposition.|With this rise, he moves into another tax bracket.|une tranche is also a slice, of bread for example
un barème|a scale, a tax scale|Le nouveau barème s'applique à partir de janvier.|The new scale applies from January.
un foyer fiscal|a household (for tax)|Un couple marié forme en général un seul foyer fiscal.|A married couple usually forms a single tax household.|un foyer is first a hearth, then a home
la fiscalité|taxation, the tax system|La fiscalité française n'est pas simple.|The French tax system isn't simple.
un fiscaliste / une fiscaliste|a tax specialist|Demandons l'avis d'une fiscaliste.|Let's ask a tax specialist for an opinion.
soumis à|subject to|Ces ventes sont soumises à la TVA.|These sales are subject to VAT.
redevable de|liable for|Le vendeur est redevable de cette taxe.|The seller is liable for this tax.
corriger sa déclaration|to correct one's tax return|Vous pouvez corriger votre déclaration en ligne.|You can correct your tax return online.
récupérer la TVA|to reclaim VAT|Nous récupérons la TVA sur nos achats.|We reclaim the VAT on our purchases.
reverser à|to pay over to, to pass on to|Le commerçant reverse la TVA à l'État.|The shopkeeper pays the VAT over to the State.
collecter|to collect|Les plateformes collectent la taxe de séjour.|The platforms collect the tourist tax.|la taxe de séjour is a small tax per hotel night
une taxe écologique|a green tax|Cette taxe écologique vise les gros pollueurs.|This green tax targets big polluters.
les recettes fiscales (f. pl.)|tax revenue|Les recettes fiscales baissent quand l'activité ralentit.|Tax revenue falls when business slows down.
alourdir|to increase (a burden), to weigh down|La réforme alourdit les taxes sur le carburant.|The reform increases fuel taxes.|from lourd, heavy
alléger|to lighten, to reduce|Le ministre promet d'alléger les impôts.|The minister is promising to reduce taxes.|from léger, light
une hausse d'impôts|a tax rise|Personne n'aime annoncer une hausse d'impôts.|Nobody likes announcing a tax rise.
une pénalité|a penalty|Un retard peut entraîner une pénalité.|Being late can lead to a penalty.
une majoration|a surcharge, an increase|Après cette date, une majoration s'ajoute à la somme.|After that date, a surcharge is added to the sum.
un contrôle fiscal|a tax inspection|L'entreprise a eu un contrôle fiscal en mars.|The company had a tax inspection in March.|false friend: un contrôle is a check
un inspecteur / une inspectrice des impôts|a tax inspector|L'inspectrice des impôts a demandé trois documents.|The tax inspector asked for three documents.
un redressement fiscal|a tax adjustment, back tax claim|Le redressement fiscal porte sur les deux dernières années.|The back tax claim covers the last two years.
frauder|to cheat, to commit fraud|Frauder coûte plus cher que payer.|Cheating costs more than paying.
la fraude fiscale|tax evasion, tax fraud|La fraude fiscale est un délit.|Tax evasion is a criminal offence.
l'optimisation fiscale (f.)|tax planning, tax avoidance|L'optimisation fiscale est légale, la fraude ne l'est pas.|Tax planning is legal, fraud isn't.
un paradis fiscal|a tax haven|Cette société est installée dans un paradis fiscal.|This company is based in a tax haven.|literally a «tax paradise»
contester un avis|to dispute a tax notice|Vous pouvez contester cet avis par courrier.|You can dispute this notice by letter.
l'assiette de l'impôt (f.)|the tax base|La réforme élargit l'assiette de l'impôt.|The reform widens the tax base.|une assiette is a plate: here, what the tax is served from
être en règle|to be in order, up to date|Rassurez-vous, vous êtes en règle.|Don't worry, your papers are in order.|said of papers, taxes and permits
'''),
dict(t="L'économie", en="The economy", w='''
l'économie (f.)|the economy, economics|L'économie du pays va mieux.|The country's economy is doing better.
la vie chère|the high cost of living|Les gens manifestent contre la vie chère.|People are protesting against the high cost of living.
le chômage|unemployment|Le chômage baisse dans la région.|Unemployment is falling in the region.|être au chômage: to be out of work
une crise|a crisis|Pendant la crise, beaucoup de magasins ont fermé.|During the crisis, many shops closed.
le bâtiment|construction, the building trade|Le bâtiment manque de maçons.|The building trade is short of bricklayers.|un bâtiment is a building; le bâtiment, the whole trade
l'industrie (f.)|industry, manufacturing|L'industrie cherche des techniciens.|Industry is looking for technicians.|only manufacturing; «the hotel industry» is le secteur hôtelier
le tourisme|tourism|Le tourisme fait vivre toute la côte.|Tourism supports the whole coast.
l'agriculture (f.)|farming, agriculture|L'agriculture emploie moins de monde qu'avant.|Farming employs fewer people than before.
les services (m. pl.)|services, the service sector|La plupart des emplois sont dans les services.|Most jobs are in services.
l'économie locale (f.)|the local economy|Acheter ici, c'est soutenir l'économie locale.|Buying here means supporting the local economy.
un chômeur / une chômeuse|an unemployed person|Les chômeurs sont nombreux dans cette vallée.|There are many unemployed people in this valley.
l'inflation (f.)|inflation|À cause de l'inflation, les courses coûtent plus cher.|Because of inflation, food shopping costs more.
la richesse|wealth|La richesse du pays vient surtout de ses ports.|The country's wealth comes mainly from its ports.
la consommation|consumption, consumer spending|La consommation repart avant les fêtes.|Consumer spending picks up before the holidays.
un producteur / une productrice|a producer|Les producteurs de lait demandent un meilleur prix.|Milk producers are asking for a better price.
consommer|to consume, to buy|Les ménages consomment moins de viande.|Households are buying less meat.|une consommation in a café is a drink
un ménage|a household|Un ménage sur quatre a réduit le chauffage.|One household in four has turned down the heating.|faire le ménage: to do the cleaning
le coût de la vie|the cost of living|Le coût de la vie est plus bas en province.|The cost of living is lower outside Paris.
la concurrence mondiale|global competition|La concurrence mondiale oblige à innover.|Global competition forces companies to innovate.
la pauvreté|poverty|La pauvreté recule, mais lentement.|Poverty is falling, but slowly.
produire|to produce|Nous produisons tout dans la région.|We produce everything in the region.
l'offre et la demande (f.)|supply and demand|Le prix dépend de l'offre et de la demande.|The price depends on supply and demand.|French says the supply first too: l'offre
s'enrichir|to grow rich|La ville s'est enrichie grâce au port.|The town grew rich thanks to its port.|from riche; the opposite is s'appauvrir
une économie de marché|a market economy|Le pays est passé à une économie de marché.|The country moved to a market economy.
l'énergie (f.)|energy|L'énergie pèse lourd dans nos charges.|Energy weighs heavily in our costs.
le PIB|GDP|Le PIB mesure la richesse produite en un an.|GDP measures the wealth produced in a year.|produit intérieur brut, said letter by letter
une hausse des prix|a rise in prices|La hausse des prix touche surtout l'alimentation.|The rise in prices mainly affects food.|the h blocks the liaison: la hausse
un ralentissement|a slowdown|On observe un ralentissement dans le bâtiment.|We're seeing a slowdown in construction.
une récession|a recession|Le pays évite la récession de justesse.|The country is narrowly avoiding recession.
une reprise|a recovery|La reprise se fait attendre.|The recovery is slow in coming.|from reprendre, to start again; also the takeover of a firm
relancer l'économie|to boost, to revive the economy|Le plan doit relancer l'économie locale.|The plan is meant to revive the local economy.
le plein emploi|full employment|La région est proche du plein emploi.|The region is close to full employment.
une puissance économique|an economic power|Cette petite île est devenue une puissance économique.|This small island has become an economic power.
la main-d'œuvre|labour, the workforce|La main-d'œuvre qualifiée devient rare.|Skilled labour is getting scarce.|the plural is mains-d'œuvre
un taux de chômage|an unemployment rate|Le taux de chômage varie beaucoup selon l'âge.|The unemployment rate varies a lot with age.
les dépenses publiques (f. pl.)|public spending|Les dépenses publiques financent aussi la recherche.|Public spending also funds research.
la dette publique|public debt, national debt|La dette publique inquiète les économistes.|Public debt worries economists.
une politique économique|an economic policy|La politique économique change après chaque élection.|Economic policy changes after every election.|une politique is a policy as well as politics
le secteur public|the public sector|Elle a quitté le secteur public pour une start-up.|She left the public sector for a start-up.
le secteur privé|the private sector|Le secteur privé recrute à nouveau.|The private sector is hiring again.
privatiser|to privatise|L'État a privatisé une partie des autoroutes.|The State has privatised some of the motorways.
nationaliser|to nationalise|Faut-il nationaliser cette usine ?|Should this plant be nationalised?
les pouvoirs publics (m. pl.)|the authorities, the government|Les pouvoirs publics soutiennent la filière bois.|The authorities are supporting the timber industry.|always plural in this sense
la surconsommation|overconsumption|La surconsommation épuise les ressources.|Overconsumption is using up resources.
le niveau de vie|the standard of living|Le niveau de vie progresse lentement.|The standard of living is rising slowly.
une inégalité|an inequality|Les inégalités se creusent entre les villes.|Inequalities between towns are widening.|se creuser: to get deeper, the usual verb here
un seuil de pauvreté|a poverty line|Certains salariés vivent sous le seuil de pauvreté.|Some employees live below the poverty line.
la désindustrialisation|deindustrialisation|La désindustrialisation a vidé certaines villes.|Deindustrialisation has emptied some towns.
la relocalisation|reshoring|La relocalisation crée des emplois près de chez nous.|Reshoring creates jobs close to home.
le développement durable|sustainable development|Le développement durable fait partie de notre stratégie.|Sustainable development is part of our strategy.|durable: that lasts
la transition énergétique|the energy transition|La transition énergétique demande de gros investissements.|The energy transition requires heavy investment.
une énergie renouvelable|a renewable energy|Le solaire est une énergie renouvelable.|Solar power is a renewable energy.
une empreinte carbone|a carbon footprint|Comment réduire notre empreinte carbone au bureau ?|How can we reduce our carbon footprint at the office?|carbone doesn't change in the plural
l'économie circulaire (f.)|the circular economy|Dans l'économie circulaire, les déchets redeviennent des ressources.|In the circular economy, waste becomes a resource again.
un circuit court|a short supply chain, local sourcing|La cantine achète en circuit court.|The canteen buys direct from local producers.
la conjoncture|the economic situation|La conjoncture n'est pas favorable aux petits commerces.|The economic situation doesn't favour small shops.|false friend: a conjecture is une conjecture
tourner au ralenti|to be running slowly, to idle|L'usine tourne au ralenti depuis juin.|The factory has been running slowly since June.
une bulle immobilière|a property bubble|Quand une bulle immobilière éclate, les chantiers s'arrêtent.|When a property bubble bursts, construction stops.
une baisse d'activité|a downturn in business|La baisse d'activité touche tous les sous-traitants.|The downturn is affecting all the subcontractors.
l'austérité (f.)|austerity|Les syndicats refusent une nouvelle cure d'austérité.|The unions reject another round of austerity.
'''),
dict(t="Le droit des affaires", en="Business law", w='''
une loi|a law|La loi protège les petites entreprises.|The law protects small companies.
un contrat commercial|a business contract|Le contrat commercial est prêt à signer.|The business contract is ready to sign.
un accord écrit|a written agreement|Il nous faut un accord écrit.|We need a written agreement.
une règle|a rule|Cette règle vaut pour tous les fournisseurs.|This rule applies to all suppliers.
avoir le droit de|to be allowed to, to have the right to|Vous n'avez pas le droit d'utiliser notre logo.|You're not allowed to use our logo.
un droit|a right|Un bon commerçant connaît ses droits.|A good shopkeeper knows their rights.|le droit is also law as a subject: étudier le droit
interdit|forbidden, prohibited|La copie de ce document est interdite.|Copying this document is prohibited.
obligatoire|compulsory, mandatory|La mention du prix est obligatoire.|Stating the price is compulsory.
valable|valid|Sans date, le document n'est pas valable.|Without a date, the document isn't valid.
un conseil juridique|legal advice, a piece of legal advice|Demandez un conseil juridique avant d'accepter.|Ask for legal advice before you accept.
un cabinet d'avocats|a law firm|Un cabinet d'avocats défend nos intérêts.|A law firm is defending our interests.
un juge|a judge|Le juge rendra sa décision en juin.|The judge will give a decision in June.|une juge for a woman
juridique|legal (about the law)|Le vocabulaire juridique est parfois difficile.|Legal vocabulary is sometimes difficult.|légal means «allowed by law»
légal|legal, lawful|Est-ce que cette pratique est légale ?|Is this practice legal?
illégal|illegal|Cette publicité est illégale en France.|This advertisement is illegal in France.
une preuve|proof, evidence|Un simple courriel peut servir de preuve.|A simple email can serve as evidence.
un article de loi|an article, a section of a law|Quel article de loi s'applique ici ?|Which section of the law applies here?
parapher|to initial (a page)|Paraphez chaque page et signez la dernière.|Initial every page and sign the last one.|you write your initials: un paraphe
en deux exemplaires|in duplicate, in two copies|Le contrat est signé en deux exemplaires.|The contract is signed in duplicate.
lu et approuvé|read and approved|Écrivez «lu et approuvé» avant votre signature.|Write “read and approved” before your signature.|a habit in France; it is no longer required by law
une annexe|an appendix|Les tarifs se trouvent en annexe.|The price lists are in the appendix.
une modification|a change, an amendment|Toute modification doit être écrite et signée.|Any change must be made in writing and signed.
les deux parties (f. pl.)|both parties|Les deux parties ont signé hier soir.|Both parties signed last night.|une partie: a side in a contract; un parti: a political party
garantir|to guarantee|Le vendeur garantit la machine pendant deux ans.|The seller guarantees the machine for two years.
un engagement|a commitment|C'est un engagement écrit, pas une simple promesse.|It's a written commitment, not just a promise.|false friend: a marriage engagement is des fiançailles
respecter un contrat|to abide by a contract|Ils n'ont pas respecté le contrat.|They didn't abide by the contract.
entrer en vigueur|to come into force|L'accord entre en vigueur le 1er mars.|The agreement comes into force on 1 March.
la durée du contrat|the term of the contract|La durée du contrat est de deux ans.|The term of the contract is two years.
résilier|to terminate, to cancel (a contract)|Nous voulons résilier ce contrat avant l'été.|We want to terminate this contract before the summer.|résilier ends a contract; annuler makes it as if it had never existed
une résiliation|a termination, cancellation|La résiliation se fait par lettre recommandée.|Termination is done by registered letter.
un délai de rétractation|a cooling-off period|Pour un achat en ligne, le délai de rétractation est de quatorze jours.|For an online purchase, the cooling-off period is fourteen days.|se rétracter: to change your mind, to withdraw
reconduire|to renew, to extend|Le contrat est reconduit chaque année.|The contract is renewed every year.|par tacite reconduction: renewed automatically if nobody says no
la protection des données|data protection|La protection des données concerne aussi les petites boutiques.|Data protection matters for small shops too.|the EU law, GDPR, is le RGPD in French
les mentions légales (f. pl.)|legal notice, legal information|Les mentions légales manquent sur votre site.|The legal notice is missing from your website.
la confidentialité|confidentiality|La confidentialité de ces chiffres est essentielle.|The confidentiality of these figures is essential.
un accord de confidentialité|a non-disclosure agreement, NDA|Signez cet accord de confidentialité avant la visite.|Sign this non-disclosure agreement before the visit.
un consentement|consent|Votre consentement est nécessaire pour utiliser la photo.|Your consent is needed to use the photo.
engager sa responsabilité|to become liable|En signant, vous engagez votre responsabilité.|By signing, you become liable.
se mettre en conformité|to become compliant|Nous avons six mois pour nous mettre en conformité.|We have six months to become compliant.
plagier|to plagiarise, to copy|Un concurrent a plagié notre catalogue.|A competitor has copied our catalogue.
la réglementation|regulations, rules|La réglementation change d'un pays à l'autre.|Regulations change from one country to another.|singular in French, for the whole set of rules
condamner à|to order to, to sentence to|Le tribunal les a condamnés à payer.|The court ordered them to pay.|the m is silent, as in automne
la responsabilité|liability, responsibility|Notre responsabilité est limitée par le contrat.|Our liability is limited by the contract.
la propriété intellectuelle|intellectual property|La propriété intellectuelle protège vos idées une fois réalisées.|Intellectual property protects your ideas once they take shape.
un brevet|a patent|Elle a déposé un brevet pour son moteur.|She filed a patent for her engine.|le brevet is also the school exam French pupils take at about 15
une marque déposée|a registered trademark|C'est une marque déposée, vous ne pouvez pas l'utiliser.|It's a registered trademark, you can't use it.
les droits d'auteur (m. pl.)|copyright, royalties|Les photos sont protégées par des droits d'auteur.|The photos are protected by copyright.
un commissaire de justice|a bailiff, court officer|Un commissaire de justice a constaté les dégâts.|A court officer recorded the damage.|the name since 2022; many people still say un huissier
une amende|a fine|L'entreprise risque une grosse amende.|The company risks a heavy fine.|not the nut: an almond is une amande
une infraction|an offence, a breach|Vendre sans autorisation est une infraction.|Selling without a permit is an offence.
un litige|a dispute|Le litige porte sur la qualité du bois.|The dispute is about the quality of the wood.
un règlement à l'amiable|an out-of-court settlement|Nous préférons un règlement à l'amiable.|We prefer an out-of-court settlement.|same family as ami: settled as friends
une médiation|mediation|La médiation a permis d'éviter le procès.|Mediation made it possible to avoid a trial.
un cas de force majeure|an event beyond one's control|Une inondation peut être un cas de force majeure.|A flood can be an event beyond one's control.|English lawyers use the French words too
porter plainte contre|to file a complaint against|Le client menace de porter plainte contre nous.|The customer is threatening to file a complaint against us.
un procès|a trial, a lawsuit|Un procès coûte cher et dure longtemps.|A lawsuit is expensive and takes a long time.|false friend: a process is un processus
un tribunal de commerce|a commercial court|L'affaire passe demain devant le tribunal de commerce.|The case comes before the commercial court tomorrow.|its judges are business people elected by others
faire appel|to appeal|La société a perdu, mais elle va faire appel.|The company lost, but it's going to appeal.
des dommages et intérêts (m. pl.)|damages, compensation|Ils réclament des dommages et intérêts.|They're claiming damages.|also dommages-intérêts
la corruption|bribery, corruption|La corruption est punie de prison.|Bribery is punishable by prison.
'''),
dict(t="Créer et financer son entreprise", en="Starting and funding a business", w='''
créer une entreprise|to start a business|Je voudrais créer une entreprise de traduction.|I'd like to start a translation business.
un rêve|a dream|Ouvrir une librairie, c'était son rêve.|Opening a bookshop was her dream.
un entrepreneur / une entrepreneuse|an entrepreneur|Cette jeune entrepreneuse vend des vélos en bois.|This young entrepreneur sells wooden bikes.|entrepreneure is heard too, above all in Québec
être à son compte|to be self-employed|Je suis à mon compte depuis deux ans.|I've been self-employed for two years.
se mettre à son compte|to set up on one's own|Elle a quitté son poste pour se mettre à son compte.|She left her job to set up on her own.
se lancer|to take the plunge, to get started|J'ai hésité longtemps, puis je me suis lancé.|I hesitated for a long time, then I took the plunge.
une start-up|a start-up|La start-up occupe deux pièces au-dessus d'une boulangerie.|The start-up has two rooms above a bakery.|une jeune pousse is the official French word
un projet d'entreprise|a business project|Parlez-nous de votre projet d'entreprise.|Tell us about your business project.
un premier client|a first customer|Notre premier client nous a fait confiance tout de suite.|Our first customer trusted us right away.
tester une idée|to test an idea|Testez votre idée auprès de vos voisins.|Test your idea on your neighbours.
oser|to dare|Il faut oser demander de l'aide.|You have to dare to ask for help.|no preposition: oser faire
un local|premises|Nous cherchons un local près de la gare.|We're looking for premises near the station.|one place: un local; several: des locaux
ouvrir un commerce|to open a shop, a business|Ils ont ouvert un commerce de fleurs.|They've opened a flower shop.
un associé / une associée|a business partner|Mon associée s'occupe de la partie technique.|My partner looks after the technical side.|a partner who owns part of the firm; a love partner is un / une partenaire
un emplacement|a location, a site|L'emplacement est parfait, juste en face du marché.|The location is perfect, right opposite the market.
un nom commercial|a trade name|Le nom commercial doit être facile à retenir.|The trade name must be easy to remember.
partir de zéro|to start from scratch|Nous sommes partis de zéro, sans aucun client.|We started from scratch, without a single customer.
un plan d'affaires|a business plan|Son plan d'affaires tient en dix pages.|Her business plan fits in ten pages.|in France most people say un business plan; Québec: un plan d'affaires
un financement|funding, financing|Nous avons trouvé un financement en trois mois.|We found funding in three months.
un investisseur / une investisseuse|an investor|Une investisseuse nous rend visite jeudi.|An investor is visiting us on Thursday.
un créateur / une créatrice d'entreprise|a business founder|Les créateurs d'entreprise travaillent souvent le week-end.|Business founders often work at weekends.
mettre de l'argent dans|to put money into|Ses parents ont mis de l'argent dans le projet.|Her parents put money into the project.
un coup de pouce|a helping hand|Cette aide nous a donné un coup de pouce.|This support gave us a helping hand.|literally a push with the thumb
embaucher son premier salarié|to take on one's first employee|Nous allons embaucher notre premier salarié.|We're going to take on our first employee.
un dossier de subvention|a grant application|Le dossier de subvention compte vingt pages.|The grant application is twenty pages long.
une subvention|a grant, a subsidy|La région nous a accordé une subvention.|The region has awarded us a grant.|money you don't pay back
demander une aide|to apply for support, for aid|Vous pouvez demander une aide à la création.|You can apply for start-up support.
un concours|a competition|Notre projet a gagné un concours régional.|Our project won a regional competition.|also the competitive exam to become a civil servant
une micro-entreprise|a micro-business (simplified status)|Une micro-entreprise est simple à créer et à gérer.|A micro-business is simple to set up and run.|the simplified French status; people still say auto-entrepreneur
un travailleur indépendant / une travailleuse indépendante|a self-employed worker|Beaucoup de travailleurs indépendants louent un bureau partagé.|Many self-employed workers rent a shared office.|Québec: un travailleur autonome
une forme juridique|a legal form, legal structure|Quelle forme juridique choisir quand on est deux ?|Which legal structure should you choose when there are two of you?
une SARL|a limited liability company|Ils ont transformé leur boutique en SARL.|They turned their shop into a limited company.|société à responsabilité limitée; often a family business
une SAS|a simplified joint-stock company|La SAS laisse beaucoup de liberté aux associés.|An SAS leaves the partners a lot of freedom.|société par actions simplifiée; the usual choice of start-ups
les statuts (m. pl.)|articles of association|Les associés ont signé les statuts ce matin.|The partners signed the articles of association this morning.|plural; un statut is a status
le capital social|share capital|Le capital social peut être très modeste.|The share capital can be very modest.|social here comes from société, company
un apport en nature|a contribution in kind|Son camion est un apport en nature.|His lorry is a contribution in kind.
immatriculer|to register (a company, a car)|Notre société est immatriculée à Bordeaux.|Our company is registered in Bordeaux.
un extrait Kbis|a company registration certificate|Le propriétaire demande un extrait Kbis récent.|The landlord is asking for a recent registration certificate.|France: the company's identity card, said ka-bis
les démarches (f. pl.)|formalities, steps to take|Toutes les démarches se font en ligne.|All the formalities are done online.
une autorisation|a permit, an authorisation|Il faut une autorisation pour installer une terrasse.|You need a permit to put tables outside.
un bail commercial|a commercial lease|Le bail commercial dure en général neuf ans.|A commercial lease generally runs for nine years.|the plural is des baux
un mentor / une mentore|a mentor|Ma mentore me pose les bonnes questions.|My mentor asks me the right questions.
un fonds de commerce|a business (goodwill and equipment)|Elle a racheté le fonds de commerce d'un fleuriste.|She bought a florist's business.|un fonds keeps its s in the singular; the walls are not included
un repreneur / une repreneuse|a buyer (of a business)|L'hôtel cherche un repreneur.|The hotel is looking for a buyer.|from reprendre: the one who takes over
un espace de coworking|a coworking space|On travaille dans un espace de coworking.|We work in a coworking space.|Québec: un espace de cotravail
une pépinière d'entreprises|a business nursery, start-up centre|La pépinière d'entreprises loue des bureaux à bas prix.|The start-up centre rents out cheap offices.|une pépinière is first a nursery for young trees
accompagner|to support, to guide|Un ancien chef d'entreprise nous accompagne.|A former company head is guiding us.|literally to go along with someone; the usual word for business mentoring
un incubateur|an incubator|L'incubateur de l'école accepte dix projets par an.|The school's incubator takes ten projects a year.
un pacte d'associés|a partners' agreement|Le pacte d'associés prévoit le départ d'un fondateur.|The partners' agreement covers a founder leaving.
un fondateur / une fondatrice|a founder|La fondatrice est toujours à la tête de la société.|The founder is still at the head of the company.
lever des fonds|to raise funds|Ils ont levé des fonds pour s'installer en Espagne.|They raised funds to set up in Spain.
une levée de fonds|a fundraising round|La levée de fonds a pris presque un an.|The fundraising round took almost a year.
le financement participatif|crowdfunding|Grâce au financement participatif, le jeu est sorti.|Thanks to crowdfunding, the game came out.|Québec: le sociofinancement
le capital-risque|venture capital|Le capital-risque cherche des projets qui grandissent vite.|Venture capital looks for projects that grow fast.
une valorisation|a valuation|La valorisation de cette start-up semble exagérée.|This start-up's valuation seems excessive.
se développer|to grow, to expand|L'entreprise se développe sans brûler les étapes.|The company is growing without rushing things.
céder son entreprise|to sell, to hand over one's company|Elle cède son entreprise à deux salariés.|She's handing her company over to two employees.|formal: céder is the legal word for vendre here
racheter|to buy out, to take over|Un groupe allemand a racheté la marque.|A German group has bought the brand.|also: to buy again
déposer le bilan|to file for bankruptcy|L'atelier a dû déposer le bilan en mars.|The workshop had to file for bankruptcy in March.|literally: to hand in the balance sheet (to the court)
'''),
]
