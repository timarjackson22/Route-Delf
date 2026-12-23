"""Route DELF: business deck 1 — the company, jobs and roles, the office, IT, the phone and video calls, emails and letters.
One card per line: French|English|example|its English|note (optional). Rules: CONTENT_BRIEFS.md, section 10. Check: python3 -B tools/fr/check_biz.py 1"""
B = [
dict(t="L'entreprise et ses services", en="The company and its departments", w='''
une entreprise|a company, a business|Je travaille dans une petite entreprise familiale.|I work in a small family business.|The general word for any business, whatever its size.
un travail|work, a job|Mon travail me plaît beaucoup.|I like my job very much.|Irregular plural: des travaux, which often means building works.
une équipe|a team|Notre équipe compte huit personnes.|There are eight people in our team.
un service|a department|Dans quel service travaillez-vous ?|Which department do you work in?|False friend: un département is mainly an administrative area of France.
une société|a company, a firm|Cette société fabrique des meubles de cuisine.|This company makes kitchen furniture.|Also means «society»; in business it is a company.
travailler pour|to work for|Elle travaille pour une compagnie aérienne.|She works for an airline.
une usine|a factory|L'usine tourne jour et nuit.|The factory runs day and night.|Machines «turn» in French (tourner); in English they run.
un siège social|a head office|Le siège social se trouve à Lyon.|The head office is in Lyon.|Un siège is a seat: the place where the company «sits».
un atelier|a workshop|Les pièces sont assemblées dans l'atelier.|The parts are assembled in the workshop.|Also used for a hands-on training session.
une agence|a branch, an agency|Nous avons une agence dans chaque grande ville.|We have a branch in every big city.
un secteur|a sector, an industry|Le secteur du tourisme embauche en été.|The tourism industry takes on staff in summer.
un fournisseur|a supplier|Notre fournisseur de papier a changé d'adresse.|Our paper supplier has changed address.|From fournir, «to supply».
un partenaire|a partner|Nous cherchons un partenaire en Belgique.|We are looking for a partner in Belgium.|A co-owner of the business is un associé, not un partenaire.
une activité|a line of business, an activity|Quelle est l'activité principale de votre société ?|What is your company's main line of business?
le service comptable|the accounts department|Envoyez vos notes de frais au service comptable.|Send your expense claims to the accounts department.|Everyday short form: la compta.
le service informatique|the IT department|Appelez le service informatique si l'écran reste noir.|Call the IT department if the screen stays black.
le service juridique|the legal department|Le service juridique relit tous les contrats.|The legal department checks all the contracts.
le service commercial|the sales department|Le service commercial est au premier étage.|The sales department is on the first floor.|First floor in France = one floor up (US: second floor).
le service des achats|the purchasing department|Le service des achats compare plusieurs devis.|The purchasing department is comparing several quotes.
la direction|management|La direction a annoncé une bonne nouvelle.|Management has announced some good news.|One word for the people who run the company and for the act of running it.
le personnel|staff|Tout le personnel est invité à la fête.|All the staff are invited to the party.|Singular in French, so the verb is singular too.
une filiale|a subsidiary|La filiale espagnole a ouvert deux magasins.|The Spanish subsidiary has opened two shops.|From Latin filius, «son»: the daughter of a parent company.
une maison mère|a parent company|La maison mère contrôle toutes les filiales.|The parent company controls all the subsidiaries.
un groupe|a group (of companies)|Le groupe possède plusieurs marques de vêtements.|The group owns several clothing brands.
une succursale|a branch|La banque ferme sa succursale du centre-ville.|The bank is closing its town-centre branch.|A branch is part of the company; une filiale is a separate legal company.
une PME|an SME, a small or medium-sized business|Elle dirige une PME de quarante salariés.|She runs a small company with forty employees.|Petite et moyenne entreprise: fewer than 250 employees.
un site|a site, a location|Le site de Nantes accueille les nouveaux collègues.|The Nantes site is welcoming the new colleagues.
un chantier|a building site|Le casque est obligatoire sur le chantier.|Hard hats must be worn on the building site.|Also any big job in progress.
diriger|to run, to manage|Il dirige l'entreprise depuis la retraite de son père.|He has been running the company since his father retired.
gérer|to manage, to handle|Qui gère les commandes pendant l'été ?|Who handles the orders during the summer?
s'occuper de|to deal with, to look after|Notre service s'occupe des grands comptes.|Our department looks after the key accounts.
fabriquer|to make, to manufacture|Nous fabriquons nos produits en France.|We make our products in France.
un établissement|an establishment, a business (the premises)|L'établissement reçoit du public toute la journée.|The establishment is open to the public all day.|One company can have several: a shop, an office, a factory.
une zone industrielle|an industrial estate, an industrial park|Prenez la sortie vers la zone industrielle.|Take the exit for the industrial estate.
une association|a non-profit organisation|Cette association distribue des repas gratuits.|This non-profit organisation hands out free meals.|In France, often called une association loi 1901, after the law that created them.
familial|family (adjective), family-run|C'est une affaire familiale depuis trois générations.|It has been a family business for three generations.|Masculine plural: familiaux.
public|public, state-owned|Il a quitté le secteur public pour le privé.|He left the public sector for the private sector.|Feminine: publique.
employer|to employ|Ce chantier naval emploie beaucoup d'habitants de la région.|This shipyard employs a lot of local people.
une multinationale|a multinational|Elle a commencé sa carrière dans une multinationale.|She began her career in a multinational.
une collaboration|a collaboration, working together|Merci pour ces dix ans de collaboration.|Thank you for these ten years of working together.
un prestataire de services|a service provider|Un prestataire de services assure le nettoyage des bureaux.|A service provider takes care of the office cleaning.
un sous-traitant|a subcontractor|Le sous-traitant n'a pas respecté les consignes.|The subcontractor didn't follow the instructions.
sous-traiter|to subcontract, to outsource|Nous préférons sous-traiter la maintenance.|We prefer to outsource maintenance.
s'associer avec|to join forces with|Deux laboratoires se sont associés avec notre université.|Two laboratories have joined forces with our university.
s'implanter|to set up, to establish itself|Le groupe veut s'implanter au Canada.|The group wants to set up in Canada.
s'agrandir|to expand|L'atelier est trop petit : nous devons nous agrandir.|The workshop is too small: we have to expand.
une implantation|a site, a presence somewhere|Notre implantation à Dakar date de l'an dernier.|Our Dakar site dates from last year.
un savoir-faire|know-how, expertise|Le savoir-faire des artisans se transmet lentement.|Craftspeople's know-how is passed on slowly.|Literally «knowing how to do». The plural doesn't change: des savoir-faire.
la production|production|La production s'arrête deux semaines en août.|Production stops for two weeks in August.
un organigramme|an organisation chart|Son nom n'apparaît pas encore sur l'organigramme.|Her name isn't on the organisation chart yet.
la culture d'entreprise|company culture|Le tutoiement fait partie de la culture d'entreprise.|Calling each other «tu» is part of the company culture.
une coopérative|a cooperative|Les agriculteurs vendent leur lait à la coopérative.|The farmers sell their milk to the cooperative.
la recherche et développement|research and development|La recherche et développement prépare les produits de demain.|Research and development is preparing tomorrow's products.|Shortened to R&D, said «R et D».
un pôle|a division, a centre of expertise|Le pôle santé rassemble trois équipes.|The health division brings together three teams.|Literally a «pole»: people and skills gather around it.
interne|internal, in-house|Consultez l'annuaire interne pour trouver son poste.|Look in the internal directory to find his extension.
externaliser|to outsource|La société a externalisé son service de paie.|The company has outsourced its payroll department.
délocaliser|to move abroad, to offshore|La direction promet de ne pas délocaliser l'usine.|Management promises not to move the factory abroad.
une raison sociale|a registered company name|Indiquez la raison sociale exacte sur le formulaire.|Give the exact registered company name on the form.|Nothing to do with reasons: here raison keeps an old sense, «firm».
la responsabilité sociétale|corporate social responsibility|La responsabilité sociétale figure parmi nos priorités.|Corporate social responsibility is one of our priorities.|Usually seen as RSE: responsabilité sociétale des entreprises.
'''),
dict(t="Les métiers et les fonctions", en="Jobs and roles", w='''
un métier|a trade, a profession|Quel métier faites-vous ?|What do you do for a living?|Un métier is what you are trained to do; un emploi is the paid post.
un collègue / une collègue|a colleague|Je déjeune souvent avec mes collègues.|I often have lunch with my colleagues.
un chef / une cheffe|a boss, a head|Ma cheffe est en déplacement aujourd'hui.|My boss is away on business today.|False friend: a restaurant cook is un cuisinier; le chef is the person in charge.
un directeur / une directrice|a director, a manager|La directrice vous attend dans son bureau.|The director is waiting for you in her office.
un responsable / une responsable|a manager, a person in charge|Je voudrais parler au responsable du magasin.|I'd like to speak to the shop manager.|Also an adjective: responsable de, «responsible for».
un patron / une patronne|a boss, an owner|Le patron connaît tout le monde par son prénom.|The boss knows everyone by their first name.|Informal. False friend: a patron of the arts is un mécène.
un secrétaire / une secrétaire|a secretary|La secrétaire a noté votre rendez-vous.|The secretary has written down your appointment.
un comptable / une comptable|an accountant|Le comptable vérifie chaque reçu.|The accountant checks every receipt.
un ingénieur / une ingénieure|an engineer|Cette ingénieure conçoit des ponts.|This engineer designs bridges.
un vendeur / une vendeuse|a shop assistant, a salesperson|Le vendeur m'a bien conseillé.|The shop assistant gave me good advice.
un technicien / une technicienne|a technician|Le technicien passera réparer la machine demain.|The technician will come and repair the machine tomorrow.
un employé / une employée|an employee|Chaque employé porte un badge.|Every employee wears a badge.
un cadre / une cadre|an executive, a manager|Les cadres ont suivi une formation à Paris.|The managers attended a training course in Paris.|A legal status in France, not just a role. Un cadre is also a picture frame.
un assistant / une assistante|an assistant|Mon assistante organise tous mes déplacements.|My assistant organises all my trips.
être responsable de|to be in charge of|Je suis responsable de la qualité.|I'm in charge of quality.
travailler comme|to work as|Elle travaille comme traductrice depuis cinq ans.|She has been working as a translator for five years.|No article before the job: comme traductrice.
un commercial / une commerciale|a sales rep|Nos commerciaux passent leur vie sur la route.|Our sales reps spend their lives on the road.|Masculine plural: des commerciaux. A TV commercial is une publicité.
un informaticien / une informaticienne|a computer specialist, an IT specialist|L'informaticien a sauvé tous mes fichiers.|The IT specialist saved all my files.
un développeur / une développeuse|a developer|Deux développeurs travaillent sur la nouvelle application.|Two developers are working on the new app.
un avocat / une avocate|a lawyer|Notre avocat a relu le contrat hier.|Our lawyer read through the contract yesterday.|Same word as avocado.
un ouvrier / une ouvrière|a factory worker, a manual worker|Les ouvriers commencent à six heures.|The workers start at six.
un chef d'entreprise / une cheffe d'entreprise|a company head, a business owner|Les chefs d'entreprise se réunissent ce soir à la mairie.|The business owners are meeting this evening at the town hall.
un gérant / une gérante|a manager (shop, small company)|La gérante ouvre la boutique à dix heures.|The manager opens the shop at ten.
un PDG / une PDG|a CEO, a chairman and chief executive|Le PDG a salué toute l'équipe.|The CEO greeted the whole team.|Short for président-directeur général, présidente-directrice générale.
un poste|a position, a post|J'occupe ce poste depuis janvier.|I have held this position since January.|Le poste is a job; la poste is the post office.
une fonction|a role, a function|Elle a pris ses fonctions lundi dernier.|She took up her role last Monday.
un supérieur hiérarchique|a line manager|Parlez-en d'abord à votre supérieur hiérarchique.|Speak to your line manager about it first.|Informally, people say mon chef or mon N+1 (one level up).
un consultant / une consultante|a consultant|Le consultant interroge chaque chef de service.|The consultant is interviewing every head of department.
un chef de projet / une cheffe de projet|a project manager|La cheffe de projet suit le chantier de près.|The project manager is following the work closely.|You also see la chef de projet for a woman.
un chef de service / une cheffe de service|a head of department|Le chef de service valide les congés.|The head of department approves leave.
un interprète / une interprète|an interpreter|L'interprète traduit en direct dans la cabine.|The interpreter is translating live in the booth.|Speech: interprète. Writing: traducteur, traductrice.
un graphiste / une graphiste|a graphic designer|Le graphiste propose trois versions du logo.|The graphic designer is suggesting three versions of the logo.
un rédacteur / une rédactrice|a writer, a copywriter|Une rédactrice prépare les textes du site.|A copywriter is preparing the text for the website.
un juriste / une juriste|a legal adviser, an in-house lawyer|Notre juriste déconseille de signer ce document.|Our legal adviser recommends not signing this document.|Un juriste knows the law; un avocat can also plead in court.
un acheteur / une acheteuse|a buyer|L'acheteuse visite les ateliers des fabricants.|The buyer visits the manufacturers' workshops.
un livreur / une livreuse|a delivery driver, a courier|Le livreur a laissé un colis pour vous.|The courier left a parcel for you.
un agent d'entretien / une agente d'entretien|a cleaner|L'agent d'entretien passe tous les soirs.|The cleaner comes every evening.
un agent de sécurité / une agente de sécurité|a security guard|L'agent de sécurité ferme le bâtiment à vingt heures.|The security guard locks the building at eight in the evening.
un hôte d'accueil / une hôtesse d'accueil|a receptionist|L'hôtesse d'accueil vous donnera un badge.|The receptionist will give you a badge.|In a hotel, un réceptionniste is more usual.
travailler sous la direction de|to work under|J'ai travaillé sous la direction d'une chercheuse brillante.|I worked under a brilliant researcher.
encadrer|to supervise, to manage (people)|Il encadre une dizaine de techniciens.|He supervises about ten technicians.|From cadre, «frame»: you give a team its frame.
superviser|to oversee|Elle supervise les travaux dans les trois ateliers.|She oversees the work in the three workshops.
rendre compte à|to report to, to answer to|Vous rendrez compte directement à la directrice.|You will report directly to the director.
déléguer|to delegate|Un bon chef sait déléguer.|A good boss knows how to delegate.
confier une tâche à|to give someone a task|On m'a confié une tâche assez délicate.|I have been given a rather delicate task.|False friend: confier is to entrust; to confide in someone is se confier à.
remplacer|to stand in for, to replace|Qui remplace Marc pendant son absence ?|Who is standing in for Marc while he's away?
un adjoint / une adjointe|a deputy|Voyez les détails avec mon adjointe.|Go over the details with my deputy.
polyvalent|versatile, multi-skilled|Nous avons besoin d'une personne polyvalente.|We need someone versatile.|In Québec, une polyvalente is also a secondary school.
qualifié|qualified, skilled|Les soudeurs qualifiés sont rares dans la région.|Skilled welders are rare in the area.
indépendant|self-employed, freelance|Ma sœur est graphiste indépendante.|My sister is a freelance graphic designer.|Québec: un / une pigiste. In France that word is mostly for journalists.
un artisan / une artisane|a craftsperson, a self-employed tradesperson|Cet artisan restaure des meubles anciens.|This craftsman restores antique furniture.|Plumbers, bakers and electricians with their own business are artisans too.
un fonctionnaire / une fonctionnaire|a civil servant|Mon voisin est fonctionnaire au ministère de la Culture.|My neighbour is a civil servant at the Ministry of Culture.
la hiérarchie|management, the hierarchy|Il faut prévenir la hiérarchie sans attendre.|Management must be told without delay.
un subalterne / une subalterne|a subordinate|Elle traite ses subalternes avec respect.|She treats her subordinates with respect.|A slightly cold word: un collaborateur is the polite choice.
un collaborateur / une collaboratrice|a member of staff, a colleague|Je vous présente ma nouvelle collaboratrice.|Let me introduce my new colleague.|Managers often use it to avoid saying employé.
un directeur général / une directrice générale|a managing director, a chief executive|La directrice générale répondra elle-même à la presse.|The managing director will answer the press herself.|Often shortened to DG.
un directeur financier / une directrice financière|a finance director, a CFO|Le directeur financier surveille chaque dépense.|The finance director keeps an eye on every expense.|DAF = directeur administratif et financier.
un bras droit|a right-hand man, a right-hand woman|Elle est devenue le bras droit du président.|She has become the president's right-hand woman.|Literally «right arm»; always masculine, even for a woman.
un porte-parole / une porte-parole|a spokesperson|La porte-parole du groupe a refusé de commenter.|The group's spokesperson declined to comment.|Literally «carry-word»; the plural doesn't change.
'''),
dict(t="Au bureau : lieux et matériel", en="At the office: places and equipment", w='''
un bureau|an office, a desk|Votre bureau est au bout du couloir.|Your office is at the end of the corridor.|Both the room and the table; plural bureaux.
une salle de réunion|a meeting room|La salle de réunion est libre à onze heures.|The meeting room is free at eleven.
une imprimante|a printer|L'imprimante du couloir ne marche plus.|The printer in the corridor has stopped working.
imprimer|to print|Peux-tu imprimer ce rapport en couleur ?|Can you print this report in colour?
un stylo|a pen|Quelqu'un a pris mon stylo rouge.|Someone has taken my red pen.
un dossier|a file, a folder|Le dossier Martin est sur votre table.|The Martin file is on your table.|Both the cardboard folder and the case itself.
l'accueil (m.)|reception|Présentez-vous à l'accueil avant neuf heures.|Report to reception before nine.|From accueillir, «to welcome».
un ascenseur|a lift, an elevator|L'ascenseur est en panne, prenez l'escalier.|The lift is out of order, take the stairs.
un étage|a floor, a storey|Nous occupons tout le troisième étage.|We occupy the whole third floor.|Ground floor: le rez-de-chaussée. Le premier étage is one floor up.
une photocopie|a photocopy|Il me faut une photocopie de votre passeport.|I need a photocopy of your passport.
une photocopieuse|a photocopier|La photocopieuse est bloquée depuis ce matin.|The photocopier has been jammed since this morning.|Un photocopieur is just as common.
une chaise|a chair|Il manque deux chaises dans la salle.|We're two chairs short in the room.
un fauteuil de bureau|an office chair|Mon fauteuil de bureau est réglable en hauteur.|My office chair is height-adjustable.
une armoire|a cupboard, a cabinet|Les fournitures sont dans la grande armoire.|The supplies are in the big cupboard.
un tiroir|a drawer|La clé est dans le tiroir du haut.|The key is in the top drawer.|From tirer, «to pull».
ranger|to tidy, to put away|Pensez à ranger vos affaires avant de partir.|Remember to tidy away your things before leaving.|False friend: a range of products is une gamme.
une clé|a key|Je vous confie la clé du local.|I'm trusting you with the key to the storeroom.|Also spelt clef; said the same way.
un badge|a badge, an access card|Passez votre badge devant le lecteur.|Hold your badge in front of the reader.
une machine à café|a coffee machine|On discute beaucoup autour de la machine à café.|People talk a lot around the coffee machine.
une salle de pause|a break room|Ton gâteau est dans la salle de pause.|Your cake is in the break room.
une cantine|a canteen, a staff restaurant|La cantine sert un plat végétarien chaque jour.|The canteen serves a vegetarian dish every day.|Many firms say le restaurant d'entreprise. Québec: une cafétéria.
le matériel|equipment|Tout le matériel est neuf dans cette salle.|All the equipment in this room is new.|False friend: material you make things from is un matériau or une matière.
les fournitures de bureau (f. pl.)|office supplies|Je dois commander des fournitures de bureau.|I have to order some office supplies.
une feuille de papier|a sheet of paper|Écrivez votre nom sur une feuille de papier.|Write your name on a sheet of paper.
un carnet|a notebook|Elle note toutes ses idées dans un carnet.|She writes down all her ideas in a notebook.
un crayon|a pencil|Remplissez d'abord le plan au crayon.|Fill in the plan in pencil first.|False friend: a child's wax crayon is un crayon de cire.
un surligneur|a highlighter|Passez les chiffres importants au surligneur jaune.|Go over the important figures in yellow highlighter.|Many people say un stabilo, from a brand name.
une agrafeuse|a stapler|Je ne trouve plus l'agrafeuse.|I can't find the stapler any more.
un trombone|a paper clip|Attachez le reçu avec un trombone.|Attach the receipt with a paper clip.|Also the instrument: the clip is bent like one.
un classeur|a ring binder|Chaque année a son classeur bleu.|Each year has its own blue binder.
classer|to file, to sort|Nous classons les contrats par date.|We file the contracts by date.
une étiquette|a label|Collez une étiquette sur chaque boîte.|Stick a label on each box.
les ciseaux (m. pl.)|scissors|Où sont passés les bons ciseaux ?|Where have the good scissors gone?|Always plural for scissors; un ciseau is a chisel.
le ruban adhésif|sticky tape, adhesive tape|Fermez le carton avec du ruban adhésif.|Close the box with some adhesive tape.|France also says du scotch, a brand name.
un tableau blanc|a whiteboard|N'effacez pas le tableau blanc, s'il vous plaît.|Please don't wipe the whiteboard.
un feutre|a marker, a felt-tip pen|Ce feutre n'écrit plus, il est sec.|This marker has stopped writing, it's dry.|Named after its tip: le feutre is felt.
une poubelle|a bin, a trash can|Videz la poubelle sous l'évier, merci.|Please empty the bin under the sink.|After Eugène Poubelle, who made Paris use bins in the 1880s.
un bac de recyclage|a recycling bin|Les vieux journaux vont dans le bac de recyclage.|Old newspapers go in the recycling bin.
une cartouche d'encre|an ink cartridge|Il ne reste qu'une cartouche d'encre noire.|There is only one black ink cartridge left.
être en panne|to be out of order|Le chauffage est encore en panne.|The heating has broken down again.
recto verso|double-sided, on both sides|Imprimez les documents recto verso, s'il vous plaît.|Print the documents double-sided, please.|Recto is the front of a page, verso the back.
agrafer|to staple|Il ne faut pas agrafer ces formulaires.|These forms must not be stapled.
un agenda|a diary, a planner|J'ai noté la date dans mon agenda.|I've put the date in my diary.|False friend: the agenda of a meeting is l'ordre du jour.
une table ronde|a round table|La table ronde convient mieux aux petits groupes.|The round table suits small groups better.|Also a panel discussion, as in English.
un bureau partagé|a shared office|Je travaille dans un bureau partagé avec deux graphistes.|I work in a shared office with two graphic designers.
un open space|an open-plan office|L'open space est trop bruyant pour téléphoner.|The open-plan office is too noisy for phone calls.|English words, but not an English term. In French: un bureau paysager.
une cloison|a partition|On entend tout à travers cette cloison.|You can hear everything through this partition.
un poste de travail|a workstation|Laissez votre poste de travail propre le soir.|Leave your workstation clean in the evening.
aménager|to fit out, to arrange|Un architecte a aménagé nos nouveaux locaux.|An architect fitted out our new premises.
les locaux (m. pl.)|premises|Nos locaux donnent sur un petit jardin.|Our premises look out onto a small garden.|Singular un local: one room or space, often for storage.
un déménagement|a move (to new premises)|Le déménagement aura lieu pendant le week-end.|The move will take place over the weekend.|Québec: pendant la fin de semaine.
une broyeuse|a shredder|Les documents confidentiels passent à la broyeuse.|Confidential documents go through the shredder.|Also called un destructeur de documents.
un bourrage papier|a paper jam|L'écran signale un bourrage papier.|The screen is reporting a paper jam.
relier|to bind (a document)|Faites relier le mémoire avant de l'envoyer.|Have the dissertation bound before sending it.
un casier|a locker, a pigeonhole|J'ai déposé les clés dans votre casier.|I've left the keys in your pigeonhole.
une rallonge|an extension lead|Le câble est trop court, il faut une rallonge.|The cable is too short, we need an extension lead.|From rallonger, «to make longer».
une prise|a socket, an outlet|Il n'y a aucune prise près de la fenêtre.|There's no socket near the window.
ergonomique|ergonomic|Un siège ergonomique soulage vraiment le dos.|An ergonomic seat really eases your back.
archiver|to archive|Nous archivons ces dossiers au sous-sol.|We archive these files in the basement.
'''),
dict(t="L'informatique au travail", en="IT at work", w='''
un ordinateur|a computer|Mon ordinateur met longtemps à démarrer.|My computer takes a long time to start up.
un fichier|a file (on a computer)|Je n'arrive pas à ouvrir ce fichier.|I can't open this file.|On paper, a file is un dossier; on screen, un dossier is a folder.
un mot de passe|a password|J'ai oublié mon mot de passe.|I've forgotten my password.|Literally «word of passage».
un écran|a screen|Je travaille avec deux écrans.|I work with two screens.
enregistrer|to save|Enregistrez le document avant de fermer la fenêtre.|Save the document before closing the window.|To save a life is sauver; to save a file, enregistrer or sauvegarder.
un logiciel|a piece of software|Ce logiciel est très simple à utiliser.|This software is very easy to use.|Countable, unlike «software»: un logiciel, des logiciels.
une souris|a mouse|La pile de ma souris est vide.|My mouse battery is flat.|Same form in the plural: des souris.
un clavier|a keyboard|J'ai renversé du café sur mon clavier.|I spilt coffee on my keyboard.|French keyboards are AZERTY; Québec uses QWERTY with accents.
un ordinateur portable|a laptop|Elle emporte son ordinateur portable partout.|She takes her laptop everywhere.|Short form: un portable, which can also mean a mobile phone.
télécharger|to download|Vous pouvez télécharger le formulaire sur notre site.|You can download the form from our website.|To upload is mettre en ligne; Québec: téléverser.
se connecter à|to log in to, to connect to|Je n'arrive pas à me connecter au réseau.|I can't connect to the network.
cliquer sur|to click on|Cliquez sur le bouton vert pour confirmer.|Click on the green button to confirm.
un compte|an account|Votre compte sera actif dans une heure.|Your account will be active in an hour.
un identifiant|a username, a login|Tapez votre identifiant en minuscules.|Type your username in lower case.
une application|an app|L'application affiche les horaires de chaque équipe.|The app shows every team's timetable.|Informal: une appli.
un lien|a link|Le lien que tu m'as envoyé ne marche pas.|The link you sent me doesn't work.
un moteur de recherche|a search engine|Tapez le nom du produit dans le moteur de recherche.|Type the product name into the search engine.
supprimer|to delete|J'ai supprimé la mauvaise version par erreur.|I deleted the wrong version by mistake.
copier-coller|to copy and paste|Tu peux copier-coller ce paragraphe.|You can copy and paste this paragraph.|Also a noun: faire un copier-coller.
une clé USB|a USB stick|Les photos du salon sont sur la clé USB.|The photos of the trade fair are on the USB stick.
un tableur|a spreadsheet program|Ouvrez la liste dans un tableur.|Open the list in a spreadsheet program.|The program is un tableur; the document is une feuille de calcul.
une feuille de calcul|a spreadsheet|Cette feuille de calcul contient une erreur.|This spreadsheet contains a mistake.
un dossier partagé|a shared folder|Déposez vos photos dans le dossier partagé.|Put your photos in the shared folder.
un réseau|a network|Le réseau est très lent cet après-midi.|The network is very slow this afternoon.
une mise à jour|an update|La mise à jour dure une dizaine de minutes.|The update takes about ten minutes.
mettre à jour|to update|Il faut mettre à jour la liste des clients.|The customer list needs updating.|Literally «to put to the day».
une sauvegarde|a backup|Heureusement, nous avions une sauvegarde de la veille.|Luckily, we had a backup from the day before.
un bug|a bug|Le bug apparaît seulement sur les téléphones.|The bug only appears on phones.|Official French form: un bogue, usual in Québec.
planter|to crash|Le programme a planté au milieu du transfert.|The program crashed in the middle of the transfer.|Informal; literally «to plant».
redémarrer|to restart, to reboot|Essayez de redémarrer votre ordinateur.|Try restarting your computer.
installer|to install|N'installez rien sans l'accord du service informatique.|Don't install anything without the IT department's agreement.
les données (f. pl.)|data|Les données des clients sont confidentielles.|Customer data is confidential.|Plural in French; from donner, «things given».
une base de données|a database|Toutes nos adresses sont dans une base de données.|All our addresses are in a database.
numérique|digital|Nous préparons une version numérique du catalogue.|We are preparing a digital version of the catalogue.|Digital is heard too, but in French it is first about fingers: une empreinte digitale.
en ligne|online|La formation est disponible en ligne.|The training course is available online.
un serveur|a server|Le serveur sera arrêté cette nuit.|The server will be down tonight.|Also a waiter: both «serve».
le nuage|the cloud|Tous nos plans sont stockés dans le nuage.|All our plans are stored in the cloud.|France mostly says le cloud; le nuage is the official word, usual in Québec.
stocker|to store|Où stockez-vous les anciennes versions ?|Where do you store the old versions?
numériser|to scan, to digitise|Pourriez-vous numériser cette facture ?|Could you scan this invoice?|Scanner is common too, in speech.
une panne informatique|a computer failure|Une panne informatique a bloqué les caisses.|A computer failure brought the tills to a standstill.
l'assistance technique (f.)|technical support|L'assistance technique répond aussi le samedi matin.|Technical support also answers on Saturday mornings.
la cybersécurité|cybersecurity|La cybersécurité concerne chaque utilisateur.|Cybersecurity is every user's concern.
un virus|a virus|Un virus s'est propagé dans tout le bâtiment.|A virus spread through the whole building.|The final s is pronounced.
un pare-feu|a firewall|Le pare-feu bloque ce site.|The firewall is blocking this site.|Literally «guards against fire», like parapluie for rain.
un pirate informatique|a hacker|Des pirates informatiques ont volé des adresses.|Hackers have stolen some addresses.
se faire pirater|to get hacked|Mon collègue s'est fait pirater son compte.|My colleague had his account hacked.
un rançongiciel|ransomware|Un rançongiciel a paralysé l'hôpital voisin.|Ransomware paralysed the nearby hospital.|Rançon + logiciel: the official word for ransomware.
l'hameçonnage (m.)|phishing|Ce faux message est une tentative d'hameçonnage.|This fake message is a phishing attempt.|From hameçon, «fish hook». Many people say le phishing.
la double authentification|two-factor authentication|Activez la double authentification dès aujourd'hui.|Turn on two-factor authentication today.
chiffrer|to encrypt|Le disque est chiffré par sécurité.|The disk is encrypted for security.|Crypter is common, but specialists prefer chiffrer.
les données personnelles (f. pl.)|personal data|La loi protège les données personnelles des salariés.|The law protects employees' personal data.|The EU rules, GDPR in English, are le RGPD in French.
les droits d'accès (m. pl.)|access rights|Demandez vos droits d'accès à votre responsable.|Ask your manager for your access rights.
l'intelligence artificielle (f.)|artificial intelligence|L'intelligence artificielle résume ces longs rapports.|Artificial intelligence summarises these long reports.|Shortened to IA: letters in the opposite order to AI.
un agent conversationnel|a chatbot|Un agent conversationnel répond aux questions simples.|A chatbot answers the simple questions.|In everyday speech, people say un chatbot.
une requête|a prompt, a query|Reformulez votre requête avec plus de détails.|Rephrase your prompt with more detail.|People also say un prompt when talking to an AI tool.
automatiser|to automate|Nous voulons automatiser les tâches répétitives.|We want to automate repetitive tasks.
un algorithme|an algorithm|L'algorithme classe les demandes par urgence.|The algorithm sorts the requests by urgency.|Spelt with i, not y: algorithme.
la saisie de données|data entry|La saisie de données demande beaucoup d'attention.|Data entry requires a lot of attention.|From saisir, «to seize», and here «to key in».
la numérisation|digitisation, scanning|La numérisation des archives prendra deux ans.|Digitising the archives will take two years.
'''),
dict(t="Le téléphone et la visioconférence", en="Phone and video calls", w='''
Allô ?|Hello? (on the phone)|Allô ? Vous m'entendez ?|Hello? Can you hear me?|In France, only on the phone. In Québec, also a friendly «hi» face to face.
un appel|a call|J'ai reçu trois appels ce matin.|I had three calls this morning.
appeler|to call|Je vous appelle au sujet de votre annonce.|I'm calling about your advert.|One l or two: nous appelons, but j'appelle.
C'est de la part de qui ?|Who's calling, please?|Un instant. C'est de la part de qui ?|One moment. Who's calling, please?
Ne quittez pas.|Hold the line, please.|Ne quittez pas, je cherche son numéro.|Hold the line, I'm looking for her number.|Literally «don't leave».
Je vous le passe.|I'll put you through to him.|Monsieur Roy est là, je vous le passe.|Mr Roy is here, I'll put you through to him.|For a woman: je vous la passe.
un numéro de téléphone|a phone number|Quel est votre numéro de téléphone ?|What's your phone number?|France reads numbers in pairs: zéro six, douze, trente…
rappeler|to call back|Pouvez-vous rappeler vers seize heures ?|Can you call back around four?|Also «to remind»: rappeler quelque chose à quelqu'un.
laisser un message|to leave a message|Voulez-vous laisser un message ?|Would you like to leave a message?
Qui est à l'appareil ?|Who's speaking?|Excusez-moi, qui est à l'appareil ?|Excuse me, who's speaking?|Un appareil is a device: here, the phone.
C'est moi-même.|Speaking.|Madame Petit ? Oui, c'est moi-même.|Mrs Petit? Yes, speaking.
Je voudrais parler à…|I'd like to speak to…|Bonjour, je voudrais parler à Madame Lemaire.|Hello, I'd like to speak to Mrs Lemaire.
Il est en ligne.|He's on another call.|Il est en ligne, voulez-vous patienter ?|He's on another call, would you like to hold?
C'est occupé.|It's engaged, it's busy.|J'essaie depuis une heure, mais c'est occupé.|I've been trying for an hour, but it's engaged.
Vous vous êtes trompé de numéro.|You've got the wrong number.|Non, désolé, vous vous êtes trompé de numéro.|No, sorry, you've got the wrong number.|To a woman, write trompée; it sounds the same.
raccrocher|to hang up|Ne raccrochez pas, j'ai encore une question.|Don't hang up, I have one more question.|From croc, «hook»: the receiver used to go back on its hook.
décrocher|to pick up, to answer the phone|Personne ne décroche au service des achats.|Nobody is picking up in the purchasing department.
un téléphone portable|a mobile phone, a cell phone|Éteignez votre téléphone portable, s'il vous plaît.|Please switch off your mobile phone.|Québec: un cellulaire.
un texto|a text message|Envoyez-moi un texto quand vous arrivez.|Send me a text when you arrive.|Also un SMS.
une messagerie vocale|voicemail|Je tombe toujours sur sa messagerie vocale.|I always get her voicemail.|Tomber sur, «to fall on»: to reach by chance.
Vous pouvez répéter ?|Could you say that again?|Pardon, vous pouvez répéter plus lentement ?|Sorry, could you say that again more slowly?
Ça a coupé.|We got cut off.|Excusez-moi, ça a coupé pendant votre réponse.|Sorry, we got cut off during your answer.
Je vous entends mal.|I can't hear you very well.|Je vous entends mal, il y a de l'écho.|I can't hear you very well, there's an echo.
épeler|to spell|Pourriez-vous épeler votre nom de famille ?|Could you spell your surname?|Two l's when the ending is silent: j'épelle.
un indicatif|a dialling code|L'indicatif de la Belgique est le 32.|The dialling code for Belgium is 32.
composer un numéro|to dial a number|Composez le numéro, puis appuyez sur la touche étoile.|Dial the number, then press the star key.
une visioconférence|a video conference, a video call|La visioconférence commence dans cinq minutes.|The video call starts in five minutes.|Everyday short form: une visio.
Votre micro est coupé.|You're on mute.|On ne vous entend pas, votre micro est coupé.|We can't hear you, you're on mute.|Un micro is short for microphone.
activer son micro|to unmute oneself|Activez votre micro avant de parler.|Unmute yourself before speaking.
partager son écran|to share one's screen|Je vais partager mon écran pour vous montrer le plan.|I'll share my screen to show you the plan.
une caméra|a camera, a webcam|Ma caméra ne fonctionne pas aujourd'hui.|My camera isn't working today.|False friend: une caméra films; a photo camera is un appareil photo.
un casque|a headset|Avec un casque, on vous entendra mieux.|With a headset, we'll hear you better.|Also a helmet: both cover the head.
Vous me voyez ?|Can you see me?|La caméra est allumée. Vous me voyez ?|The camera is on. Can you see me?
L'image est figée.|The picture has frozen.|Attendez, Paul, l'image est figée.|Wait, Paul, the picture has frozen.
la connexion|the connection|La connexion est mauvaise dans ce train.|The connection is bad on this train.|Spelt with x in French.
une salle d'attente virtuelle|a virtual waiting room|Deux invités patientent dans la salle d'attente virtuelle.|Two guests are waiting in the virtual waiting room.
rejoindre un appel|to join a call|Je rejoins l'appel dans deux minutes.|I'll join the call in two minutes.
un correspondant / une correspondante|the person on the line, a caller|Votre correspondant n'est pas disponible pour le moment.|The person you are calling is not available at the moment.|You hear this in recorded messages. Also a penfriend.
patienter|to hold, to wait|Merci de patienter quelques instants.|Please hold for a few moments.
joindre|to reach, to get hold of|Où peut-on vous joindre cet après-midi ?|Where can we reach you this afternoon?|False friend: to join a group is rejoindre.
joignable|reachable, available|Je suis joignable sur mon portable jusqu'à midi.|I can be reached on my mobile until noon.
mettre en attente|to put on hold|Je vous mets en attente une petite minute.|I'll put you on hold for just a minute.
transférer un appel|to transfer a call|Je transfère votre appel au service technique.|I'm transferring your call to the technical department.
un standard|a switchboard|Le standard ferme à dix-huit heures.|The switchboard closes at six.|The operator is un / une standardiste.
une ligne directe|a direct line|Voici ma ligne directe, en cas de besoin.|Here is my direct line, in case you need it.
le haut-parleur|the loudspeaker|Je vous mets sur haut-parleur, Julie est avec moi.|I'm putting you on speaker, Julie is with me.
prendre un message|to take a message|Il est absent. Puis-je prendre un message ?|He's out. Can I take a message?|Puis-je is formal; est-ce que je peux is neutral.
Je lui transmettrai.|I'll pass it on to him, I'll pass it on to her.|C'est noté, je lui transmettrai dès son retour.|I've got that, I'll pass it on as soon as he's back.|In full: je le lui transmettrai. Lui is both «to him» and «to her».
À qui ai-je l'honneur ?|May I ask who's speaking?|Bonjour Madame, à qui ai-je l'honneur ?|Good morning, Madam, may I ask who's speaking?|Very formal, sometimes ironic: C'est de la part de qui ? is safer.
Je vous rappelle tout de suite.|I'll call you right back.|Ma batterie est faible, je vous rappelle tout de suite.|My battery is low, I'll call you right back.
un appel manqué|a missed call|J'ai deux appels manqués de votre numéro.|I have two missed calls from your number.
le démarchage téléphonique|cold calling, telemarketing|Le démarchage téléphonique agace tout le monde.|Cold calling annoys everybody.
un numéro vert|a freephone number, a toll-free number|Notre numéro vert est ouvert six jours sur sept.|Our freephone number is open six days a week.|Québec: un numéro sans frais.
un serveur vocal|an automated phone system|Le serveur vocal propose quatre choix.|The automated phone system offers four options.
un arrière-plan|a background|J'ai choisi un arrière-plan flou.|I chose a blurred background.
couper la caméra|to turn off the camera|Je coupe la caméra, ma connexion est trop faible.|I'm turning off the camera, my connection is too weak.
un décalage|a time lag, a delay|Il y a un léger décalage entre l'image et la voix.|There's a slight lag between the picture and the voice.|Le décalage horaire is the time difference, or jet lag.
être injoignable|to be unreachable|Elle reste injoignable depuis mardi.|She has been unreachable since Tuesday.
Je vous remercie de votre appel.|Thank you for calling.|Je vous remercie de votre appel, bonne journée.|Thank you for calling, have a good day.|Remercier takes de or pour; de is a little more formal.
'''),
dict(t="Les courriels et le courrier", en="Emails and letters", w='''
un courriel|an email|J'ai bien reçu votre courriel.|I have received your email.|Courrier + électronique. Usual in Québec and official in France, where un mail is common.
envoyer|to send|Je t'envoie les photos ce soir.|I'll send you the photos this evening.
répondre à|to reply to, to answer|Elle répond toujours à ses clients le jour même.|She always replies to her customers the same day.|The à matters: répondre à un courriel.
une pièce jointe|an attachment|Vous avez oublié la pièce jointe.|You forgot the attachment.|From joindre, «to attach». Abbreviated PJ.
une adresse électronique|an email address|Notez bien ma nouvelle adresse électronique.|Please note my new email address.|Read aloud: @ is arobase, . is point, - is tiret.
Bonjour Madame,|Dear Madam, Hello,|Bonjour Madame, votre commande est prête.|Dear Madam, your order is ready.|The safe opening for an email to someone you don't know.
Madame, Monsieur,|Dear Sir or Madam,|Madame, Monsieur, je vous écris au sujet de l'annonce.|Dear Sir or Madam, I am writing about the advert.|For a formal letter when you don't know the reader's name; no Cher.
Cordialement,|Kind regards,|Cordialement, Sophie Lambert, service commercial.|Kind regards, Sophie Lambert, sales department.|The standard ending of a work email.
Merci d'avance.|Thank you in advance.|Pourriez-vous vérifier la date ? Merci d'avance.|Could you check the date? Thank you in advance.
l'objet (m.)|the subject line|Précisez toujours l'objet de votre message.|Always state the subject of your message.|False friend: le sujet is the topic, but the email field is Objet.
une lettre|a letter|Cette lettre est arrivée hier matin.|This letter arrived yesterday morning.
le courrier|post, mail|Le courrier arrive vers dix heures.|The post arrives around ten.|False friend: a courier is un coursier.
une boîte de réception|an inbox|Ma boîte de réception déborde après les vacances.|My inbox is overflowing after the holidays.
Je vous écris au sujet de…|I am writing about…|Je vous écris au sujet de notre rendez-vous de jeudi.|I am writing about our appointment on Thursday.
Vous trouverez ci-joint…|Please find attached…|Vous trouverez ci-joint le plan du bâtiment.|Please find attached the plan of the building.|Usually unchanged before the noun; after it, it agrees: la liste ci-jointe.
Pourriez-vous m'envoyer… ?|Could you send me…?|Pourriez-vous m'envoyer la dernière version ?|Could you send me the latest version?|The conditional makes the request polite.
Je vous remercie de votre réponse.|Thank you for your reply.|Je vous remercie de votre réponse rapide.|Thank you for your quick reply.
transférer|to forward|Je vous transfère le message de Claire.|I'm forwarding Claire's message to you.
joindre un fichier|to attach a file|Je n'arrive pas à joindre un fichier aussi lourd.|I can't attach such a large file.|Files are «heavy» in French: lourd, not grand.
un destinataire / une destinataire|a recipient|Vérifiez le nom du destinataire avant l'envoi.|Check the recipient's name before sending.
un expéditeur / une expéditrice|a sender|Je ne connais pas l'expéditeur de ce message.|I don't know who sent this message.
mettre en copie|to copy in, to cc|Mettez-moi en copie, s'il vous plaît.|Copy me in, please.
en copie cachée|in blind copy, bcc|J'ai mis tous les invités en copie cachée.|I put all the guests in bcc.|The email field says Cci: copie carbone invisible.
une enveloppe|an envelope|L'adresse sur l'enveloppe est illisible.|The address on the envelope is illegible.|Two p's in French, one in English.
un timbre|a stamp|Il manque un timbre sur cette carte.|There's a stamp missing on this card.
poster|to post, to mail|J'ai posté le contrat ce midi.|I posted the contract at lunchtime.|Québec also says maller, from English.
une signature|a signature|Ajoutez votre fonction dans votre signature.|Add your job title to your signature.
Bien à vous,|Best wishes, Yours,|À lundi donc. Bien à vous, Hélène Morin.|See you on Monday, then. Best wishes, Hélène Morin.|Warmer than Cordialement; for people you already know.
Bien cordialement,|Best regards,|Bien cordialement, toute l'équipe du musée.|Best regards from the whole museum team.
Cher Monsieur,|Dear Mr…,|Cher Monsieur, votre visite nous a fait plaisir.|Dear Mr Blanc, we were delighted by your visit.|Only if you know him. The surname is left out in French.
Suite à notre conversation,|Following our conversation,|Suite à notre conversation, voici les trois adresses.|Following our conversation, here are the three addresses.|Careful writers prefer à la suite de, but suite à is everywhere.
N'hésitez pas à me contacter.|Don't hesitate to contact me.|N'hésitez pas à me contacter pour toute question.|Don't hesitate to contact me with any questions.
Dans l'attente de votre réponse,|I look forward to your reply.|Dans l'attente de votre réponse, je vous souhaite une bonne journée.|I look forward to your reply and wish you a good day.
un accusé de réception|an acknowledgement of receipt|Je n'ai jamais eu d'accusé de réception.|I never got an acknowledgement of receipt.
une lettre recommandée|a registered letter|Envoyez votre demande par lettre recommandée.|Send your request by registered letter.|Proof of posting; ask for avec accusé de réception to prove delivery.
un modèle|a template|Servez-vous de ce modèle pour vos réponses.|Use this template for your replies.
un brouillon|a draft|Le message est resté dans mes brouillons.|The message stayed in my drafts.
un courrier indésirable|junk mail, spam|Votre réponse était dans mon courrier indésirable.|Your reply was in my junk mail.|People also say un spam. Québec: un pourriel (poubelle + courriel).
une liste de diffusion|a mailing list|Je voudrais quitter cette liste de diffusion.|I'd like to leave this mailing list.
une réponse automatique|an automatic reply|J'ai reçu une réponse automatique : elle rentre le 20 août.|I got an automatic reply: she's back on 20 August.
Je suis absent du bureau.|I am out of the office.|Je suis absent du bureau jusqu'à lundi.|I am out of the office until Monday.|A woman writes absente.
urgent|urgent|C'est urgent : le train part à midi.|It's urgent: the train leaves at noon.
relancer|to send a reminder to, to chase up|Je me permets de vous relancer au sujet du devis.|I'm just following up about the quote.|Je me permets de… softens the reminder.
Sauf erreur de ma part,|Unless I'm mistaken,|Sauf erreur de ma part, le document n'est pas signé.|Unless I'm mistaken, the document isn't signed.
Je vous prie de m'excuser.|Please accept my apologies.|Je vous prie de m'excuser pour ce retard.|Please accept my apologies for this delay.
Je vous confirme que…|I can confirm that…|Je vous confirme que la salle est réservée.|I can confirm that the room is booked.
Je vous informe que…|I am writing to inform you that…|Je vous informe que nos bureaux seront fermés vendredi.|I am writing to inform you that our offices will be closed on Friday.
Merci de bien vouloir…|Please…|Merci de bien vouloir remplir ce questionnaire.|Please complete this questionnaire.|A polite instruction: the reader is expected to do it.
Je vous serais reconnaissant de…|I would be grateful if you would…|Je vous serais reconnaissant de me répondre avant mardi.|I would be grateful if you would reply before Tuesday.|A woman writes reconnaissante.
rédiger|to write, to draft|Il rédige ses courriers avec beaucoup de soin.|He drafts his letters with great care.
un en-tête|a letterhead, a header|Utilisez le papier à en-tête de la société.|Use the company's headed paper.|Masculine, although tête is feminine.
un coursier / une coursière|a courier, a messenger|Un coursier apportera les originaux avant midi.|A courier will bring the originals before noon.|From une course, «an errand».
un pli|a sealed envelope, a letter|Un pli urgent vous attend à l'accueil.|There's an urgent letter waiting for you at reception.|Formal; also a fold: a letter was once folded paper.
une formule de politesse|a polite closing formula|La formule de politesse dépend du destinataire.|The polite closing depends on who you are writing to.
Veuillez agréer mes salutations distinguées.|Yours faithfully, Yours sincerely|Veuillez agréer, Madame, mes salutations distinguées.|Yours sincerely.|For formal letters. Repeat the title you opened with: Madame, Monsieur…
en pièce jointe|attached|Le programme complet est en pièce jointe.|The full programme is attached.
sous pli séparé|under separate cover|Les clés vous parviendront sous pli séparé.|The keys will reach you under separate cover.|Very formal, for paper post.
un post-scriptum|a postscript, a PS|Elle ajoute toujours un post-scriptum à la main.|She always adds a handwritten postscript.|Latin for «written after»; shortened to P.-S. in French.
un ton courtois|a courteous tone|Gardez un ton courtois, même dans une réclamation.|Keep a courteous tone, even in a complaint.
'''),
]
