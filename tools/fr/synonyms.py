"""Route DELF: synonyms and antonyms. SA: [word, English, level, adj / verb / noun / adv / prep, "synonym|synonym", "antonym|antonym"] (either may be "").
Written below one line per word: word | English | kind | synonyms, … | antonyms, …   (commonest first, at most five). CONTENT_BRIEFS.md, section 6."""
_T = {}
_T["a1"] = """
grand | big, tall | adj | immense, énorme, haut | petit, minuscule
petit | small, short | adj | minuscule | grand, énorme, immense
beau | beautiful, handsome | adj | joli, magnifique, superbe | laid, moche
joli | pretty | adj | beau, mignon | laid, moche
bon | good | adj | excellent, délicieux | mauvais
mauvais | bad | adj | médiocre | bon, excellent
content | happy, pleased | adj | heureux, joyeux, satisfait | triste, mécontent
triste | sad | adj | malheureux | content, heureux, joyeux, gai
facile | easy | adj | simple | difficile, compliqué, dur
difficile | difficult | adj | dur, compliqué | facile, simple
nouveau | new | adj | récent, neuf | vieux, ancien
vieux | old | adj | âgé, ancien | jeune, nouveau, neuf
jeune | young | adj | | vieux, âgé
chaud | hot | adj | brûlant | froid, glacé
froid | cold | adj | glacé | chaud, brûlant
cher | expensive | adj | coûteux | bon marché, gratuit
gentil | kind, nice | adj | aimable, sympathique | méchant, désagréable
sympathique | friendly, nice | adj | agréable, gentil, aimable | antipathique, désagréable
rapide | fast | adj | | lent
lent | slow | adj | | rapide
long | long | adj | | court, bref
court | short | adj | bref | long
fort | strong | adj | puissant, solide | faible
faible | weak | adj | fragile | fort, puissant
plein | full | adj | rempli | vide
vide | empty | adj | | plein, rempli
propre | clean | adj | | sale
sale | dirty | adj | | propre
ouvert | open | adj | | fermé
fermé | closed | adj | clos | ouvert
possible | possible | adj | | impossible
fatigué | tired | adj | épuisé | reposé, en forme
malade | ill | adj | souffrant | en bonne santé
riche | rich | adj | | pauvre
pauvre | poor | adj | | riche
calme | quiet, calm | adj | tranquille | bruyant, agité
intéressant | interesting | adj | passionnant | ennuyeux
célèbre | famous | adj | connu | inconnu
gros | big, fat | adj | énorme | mince, maigre
commencer | to begin | verb | débuter | finir, terminer, arrêter
finir | to finish | verb | terminer, achever | commencer, débuter
aimer | to like, to love | verb | adorer | détester, haïr
détester | to hate | verb | haïr | aimer, adorer
entrer | to go in | verb | | sortir
sortir | to go out | verb | | entrer, rentrer
arriver | to arrive | verb | | partir
partir | to leave | verb | s'en aller | arriver, rester
monter | to go up | verb | | descendre
descendre | to go down | verb | | monter
ouvrir | to open | verb | | fermer
fermer | to close | verb | | ouvrir
acheter | to buy | verb | | vendre
donner | to give | verb | offrir | prendre, recevoir
demander | to ask | verb | | répondre
parler | to speak | verb | discuter, bavarder | se taire
habiter | to live (somewhere) | verb | vivre, loger |
travailler | to work | verb | | se reposer
regarder | to look at | verb | observer |
se lever | to get up | verb | | se coucher, s'asseoir
la maison | house | noun | l'habitation, le logement |
le travail | work, job | noun | l'emploi, le boulot | le repos, les loisirs
le début | beginning | noun | le commencement | la fin
le matin | morning | noun | la matinée | le soir
le jour | day | noun | la journée | la nuit
le magasin | shop | noun | la boutique |
le copain | friend, mate | noun | l'ami, le camarade | l'ennemi
la question | question | noun | | la réponse
beaucoup | a lot | adv | énormément | peu
bien | well | adv | | mal
toujours | always | adv | tout le temps | jamais
souvent | often | adv | fréquemment | rarement
devant | in front of | prep | | derrière
avec | with | prep | en compagnie de | sans
sur | on | prep | | sous
avant | before | prep | | après
"""
_T["a2"] = """
agréable | pleasant | adj | plaisant | désagréable, pénible
délicieux | delicious | adj | excellent, savoureux | mauvais, dégoûtant
drôle | funny | adj | amusant, comique | triste, sérieux
sérieux | serious | adj | grave, appliqué | drôle, léger
dangereux | dangerous | adj | risqué | sûr, inoffensif
sûr | sure, safe | adj | certain, convaincu | incertain, dangereux
tranquille | quiet, peaceful | adj | calme, paisible | bruyant, agité, inquiet
bruyant | noisy | adj | | silencieux, calme
silencieux | silent | adj | muet | bruyant, bavard
bavard | talkative | adj | | silencieux, discret
timide | shy | adj | réservé | sûr de soi, audacieux
courageux | brave | adj | brave | lâche, peureux
paresseux | lazy | adj | fainéant | travailleur, courageux
travailleur | hard-working | adj | | paresseux, fainéant
poli | polite | adj | bien élevé, courtois | impoli, grossier
généreux | generous | adj | | avare, égoïste
égoïste | selfish | adj | | généreux
nerveux | nervous | adj | stressé, tendu | calme, détendu
stressé | stressed | adj | tendu, nerveux | détendu, calme
inquiet | worried | adj | anxieux | rassuré, tranquille
fier | proud | adj | | honteux
en colère | angry | adj | fâché, furieux | calme
fâché | angry, annoyed | adj | en colère, furieux | réconcilié, content
étrange | strange | adj | bizarre, curieux | normal, ordinaire
normal | normal | adj | habituel, ordinaire | anormal, bizarre
différent | different | adj | | pareil, identique, semblable
pareil | the same, alike | adj | identique, semblable | différent
lourd | heavy | adj | | léger
léger | light | adj | | lourd
large | wide | adj | | étroit
étroit | narrow | adj | | large
haut | high | adj | élevé | bas
profond | deep | adj | | superficiel
sec | dry | adj | | humide, mouillé
mouillé | wet | adj | trempé | sec
doux | soft, mild | adj | | dur, rugueux
épicé | spicy | adj | relevé, piquant | doux, fade
frais | fresh, cool | adj | | tiède, rassis
moderne | modern | adj | contemporain | ancien, démodé
à la mode | in fashion | adj | branché, tendance | démodé
utile | useful | adj | pratique | inutile
pratique | practical, handy | adj | commode, utile | peu pratique
important | important | adj | essentiel | secondaire
nécessaire | necessary | adj | indispensable, obligatoire | inutile, superflu
gratuit | free of charge | adj | | payant
libre | free, available | adj | disponible | occupé, pris
occupé | busy, taken | adj | pris | libre, disponible
prudent | careful | adj | | imprudent
rare | rare | adj | exceptionnel | fréquent, courant
seul | alone | adj | | accompagné
public | public | adj | | privé
dernier | last | adj | | premier
essayer | to try | verb | tenter |
réussir | to succeed | verb | | échouer, rater
rater | to fail, to miss | verb | échouer à, manquer | réussir
oublier | to forget | verb | | se souvenir de, se rappeler
se souvenir | to remember | verb | se rappeler | oublier
perdre | to lose | verb | égarer | trouver, retrouver, gagner
trouver | to find | verb | découvrir | perdre
gagner | to win, to earn | verb | remporter | perdre
chercher | to look for | verb | rechercher | trouver
emprunter | to borrow | verb | | prêter, rendre
prêter | to lend | verb | | emprunter
rendre | to give back | verb | | garder
garder | to keep | verb | conserver | jeter, rendre
jeter | to throw away | verb | se débarrasser de | garder, conserver
accepter | to accept | verb | dire oui à | refuser
refuser | to refuse | verb | dire non à, rejeter | accepter
permettre | to allow | verb | autoriser | interdire, défendre
interdire | to forbid | verb | défendre | permettre, autoriser
aider | to help | verb | donner un coup de main à | gêner
choisir | to choose | verb | sélectionner | hésiter
changer | to change | verb | modifier | garder
réparer | to repair | verb | | casser, abîmer
casser | to break | verb | briser | réparer
allumer | to switch on, to light | verb | | éteindre
éteindre | to switch off, to put out | verb | | allumer
se dépêcher | to hurry | verb | se presser | prendre son temps
se disputer | to quarrel | verb | | se réconcilier, s'entendre
rire | to laugh | verb | rigoler | pleurer
pleurer | to cry | verb | | rire
s'amuser | to have fun | verb | se distraire | s'ennuyer
s'habiller | to get dressed | verb | se vêtir | se déshabiller
augmenter | to increase | verb | monter | diminuer, baisser
diminuer | to decrease | verb | baisser, réduire | augmenter
le voyage | trip, journey | noun | le séjour, l'excursion |
les vacances | holidays | noun | les congés | le travail
le départ | departure | noun | | l'arrivée
le problème | problem | noun | l'ennui, la difficulté | la solution
la vérité | truth | noun | | le mensonge
le bruit | noise | noun | | le silence
le cadeau | present | noun | le présent |
l'avantage | advantage | noun | le point fort | l'inconvénient
la qualité | good point, quality | noun | | le défaut
le bonheur | happiness | noun | la joie | le malheur, la tristesse
le succès | success | noun | la réussite, le triomphe | l'échec
l'entrée | entrance | noun | | la sortie
vite | quickly | adv | rapidement | lentement, doucement
lentement | slowly | adv | doucement | vite, rapidement
tôt | early | adv | de bonne heure | tard
loin | far | adv | | près
partout | everywhere | adv | | nulle part
presque | almost | adv | pratiquement, à peu près | tout à fait
heureusement | fortunately | adv | par chance | malheureusement
pendant | during | prep | durant |
près de | near | prep | à côté de, proche de | loin de
"""
_T["b1"] = """
ennuyeux | boring | adj | lassant, monotone | passionnant, captivant, amusant
passionnant | fascinating | adj | captivant, palpitant | ennuyeux
étonnant | surprising | adj | surprenant, inattendu | banal, prévisible
étonné | surprised | adj | surpris | indifférent
déçu | disappointed | adj | | satisfait, ravi
ravi | delighted | adj | enchanté, très heureux | déçu, désolé
bouleversé | deeply moved, shattered | adj | ému, secoué | indifférent
honnête | honest | adj | intègre, loyal | malhonnête
franc | frank | adj | sincère, direct | hypocrite
sincère | sincere | adj | franc, honnête | hypocrite, menteur
têtu | stubborn | adj | obstiné, entêté | souple, docile
sévère | strict, severe | adj | strict, dur | indulgent
patient | patient | adj | | impatient
bizarre | odd | adj | étrange, curieux, insolite | normal, ordinaire
efficace | effective, efficient | adj | performant | inefficace
inutile | useless | adj | superflu, vain | utile, nécessaire
obligatoire | compulsory | adj | imposé | facultatif
facultatif | optional | adj | optionnel | obligatoire
légal | legal | adj | permis, autorisé | illégal
juste | fair, right | adj | équitable, exact | injuste, faux
faux | wrong, false | adj | inexact, erroné | vrai, exact, juste
évident | obvious | adj | clair, manifeste | douteux
clair | clear | adj | net, limpide | obscur, confus
précis | precise | adj | exact | vague, imprécis
vague | vague | adj | flou, imprécis | précis, clair
principal | main | adj | essentiel, central | secondaire
entier | whole | adj | complet | partiel
fragile | fragile | adj | délicat, cassant | solide, résistant
solide | solid, sturdy | adj | résistant, robuste | fragile
urgent | urgent | adj | pressé, pressant |
quotidien | daily | adj | de tous les jours | exceptionnel
actuel | present, current | adj | présent, d'aujourd'hui | passé, futur
gênant | awkward, annoying | adj | embarrassant |
isolé | isolated | adj | à l'écart, retiré | entouré, central
bénévole | voluntary, unpaid | adj | | rémunéré, payé
croire | to believe | verb | penser | douter de
expliquer | to explain | verb | éclaircir | embrouiller
comprendre | to understand | verb | saisir |
améliorer | to improve | verb | perfectionner | détériorer, dégrader
détruire | to destroy | verb | démolir, ravager | construire, bâtir
construire | to build | verb | bâtir, édifier | détruire, démolir
protéger | to protect | verb | défendre, préserver | menacer, attaquer
défendre | to defend; to forbid | verb | protéger, soutenir | attaquer
attaquer | to attack | verb | agresser | défendre, protéger
polluer | to pollute | verb | contaminer | dépolluer, assainir
économiser | to save (money, energy) | verb | épargner | gaspiller, dépenser
gaspiller | to waste | verb | | économiser
partager | to share | verb | répartir | garder pour soi
empêcher | to prevent | verb | gêner | permettre, faciliter
obliger | to force | verb | forcer, contraindre | dispenser
éviter | to avoid | verb | échapper à, fuir | rechercher, affronter
convaincre | to convince | verb | persuader | dissuader
encourager | to encourage | verb | soutenir, motiver | décourager
critiquer | to criticise | verb | blâmer | féliciter, louer
féliciter | to congratulate | verb | complimenter | critiquer
se plaindre | to complain | verb | râler | se réjouir
regretter | to regret, to be sorry | verb | être désolé de | se réjouir de
s'inquiéter | to worry | verb | se faire du souci | se rassurer
rassurer | to reassure | verb | calmer, apaiser | inquiéter
avouer | to confess | verb | admettre, reconnaître | nier
nier | to deny | verb | démentir | avouer, reconnaître
mentir | to lie | verb | | dire la vérité
cacher | to hide | verb | dissimuler | montrer, révéler
montrer | to show | verb | présenter, indiquer | cacher
obtenir | to get, to obtain | verb | se procurer | perdre
produire | to produce | verb | fabriquer | consommer
embaucher | to hire | verb | engager, recruter | licencier, renvoyer
licencier | to lay off | verb | renvoyer | embaucher, recruter
remplacer | to replace | verb | changer |
ajouter | to add | verb | | enlever, retirer
enlever | to take off, to remove | verb | ôter, retirer | mettre, ajouter
rassembler | to gather | verb | réunir, regrouper | disperser, séparer
séparer | to separate | verb | diviser | réunir, unir
continuer | to carry on | verb | poursuivre | arrêter, cesser
annuler | to cancel | verb | supprimer | confirmer, maintenir
se moquer de | to make fun of | verb | rire de, ridiculiser | respecter
respecter | to respect | verb | | mépriser
la peur | fear | noun | la crainte, l'angoisse | le courage
la colère | anger | noun | la fureur, la rage | le calme
la joie | joy | noun | le bonheur, l'allégresse | la tristesse, le chagrin
le courage | courage | noun | la bravoure | la lâcheté, la peur
l'amitié | friendship | noun | la camaraderie | la haine, l'hostilité
le conseil | piece of advice | noun | la recommandation |
le but | aim, goal | noun | l'objectif |
la cause | cause | noun | la raison, l'origine | la conséquence, l'effet
la conséquence | consequence | noun | l'effet, le résultat | la cause
la guerre | war | noun | le conflit | la paix
le progrès | progress | noun | l'amélioration, l'avancée | le recul
le danger | danger | noun | le risque, la menace | la sécurité
le choix | choice | noun | la sélection |
l'opinion | opinion | noun | l'avis, le point de vue |
la dispute | quarrel | noun | la querelle | la réconciliation, l'entente
le chômage | unemployment | noun | | l'emploi
la richesse | wealth | noun | la fortune | la pauvreté
la liberté | freedom | noun | l'indépendance | l'esclavage
le salaire | wage, salary | noun | la paie, la rémunération |
la jeunesse | youth | noun | | la vieillesse
la ville | town, city | noun | la cité, l'agglomération | la campagne
le souvenir | memory | noun | | l'oubli
rarement | rarely | adv | peu souvent | souvent, fréquemment
environ | about, roughly | adv | à peu près, approximativement | exactement
soudain | suddenly | adv | tout à coup, brusquement | peu à peu, progressivement
finalement | in the end | adv | en fin de compte | d'abord
actuellement | at present | adv | en ce moment, aujourd'hui | autrefois
autrefois | in the past | adv | jadis, dans le passé | aujourd'hui, de nos jours
surtout | above all | adv | principalement, avant tout | accessoirement
exprès | on purpose | adv | volontairement | par accident, sans le vouloir
grâce à | thanks to | prep | à l'aide de | malgré, à cause de
malgré | in spite of | prep | en dépit de | grâce à
contre | against | prep | | pour
"""
_T["b2"] = """
bénéfique | beneficial | adj | favorable, salutaire | nuisible, néfaste
nuisible | harmful | adj | néfaste, nocif | bénéfique, inoffensif
durable | lasting, sustainable | adj | permanent, stable | éphémère, passager
provisoire | temporary | adj | temporaire, passager | définitif, permanent
définitif | final | adj | irrévocable | provisoire, temporaire
considérable | considerable | adj | important, immense | négligeable, insignifiant
négligeable | negligible | adj | insignifiant, minime | considérable, important
indispensable | essential | adj | essentiel, nécessaire | superflu, inutile
crucial | crucial | adj | décisif, déterminant | secondaire, accessoire
croissant | growing | adj | grandissant | décroissant
abondant | plentiful | adj | copieux | rare, insuffisant
insuffisant | insufficient | adj | | suffisant
convaincant | convincing | adj | persuasif | peu convaincant
contradictoire | contradictory | adj | incompatible | cohérent, concordant
cohérent | coherent | adj | logique | incohérent, contradictoire
partial | biased | adj | subjectif | impartial, objectif, neutre
objectif | objective | adj | impartial, neutre | subjectif, partial
réticent | reluctant | adj | hésitant, réservé | enthousiaste, favorable
méfiant | distrustful | adj | soupçonneux | confiant
tolérant | tolerant | adj | ouvert, compréhensif | intolérant
exigeant | demanding | adj | | accommodant, facile à contenter
audacieux | bold | adj | hardi, téméraire | timide, craintif
innovant | innovative | adj | novateur, inventif | traditionnel, conservateur
favorable | in favour, favourable | adj | propice, positif | défavorable, hostile
hostile | hostile | adj | opposé | favorable, amical
flagrant | blatant | adj | évident, criant | discret
affirmer | to assert | verb | soutenir, assurer | nier, démentir
contester | to dispute | verb | remettre en cause, réfuter | admettre, approuver
approuver | to approve of | verb | être d'accord avec | désapprouver, condamner
souligner | to stress | verb | insister sur, mettre en avant | minimiser
évoquer | to mention | verb | mentionner, aborder | taire
entraîner | to lead to | verb | provoquer, causer | empêcher
favoriser | to further | verb | encourager, faciliter | freiner, défavoriser
freiner | to slow down | verb | ralentir | accélérer, favoriser
réduire | to reduce | verb | diminuer, limiter | augmenter, accroître
accroître | to increase | verb | augmenter, développer | réduire, diminuer
renforcer | to strengthen | verb | consolider | affaiblir
affaiblir | to weaken | verb | fragiliser | renforcer
exiger | to demand | verb | réclamer, imposer | renoncer à
renoncer | to give up | verb | abandonner | persévérer, s'obstiner
résoudre | to solve | verb | régler | compliquer
aggraver | to make worse | verb | empirer, envenimer | améliorer, atténuer
atténuer | to lessen | verb | adoucir, modérer | aggraver, accentuer
négliger | to neglect | verb | délaisser | soigner, s'occuper de
dénoncer | to denounce | verb | condamner | défendre
interroger | to question | verb | questionner | répondre à
s'adapter | to adapt | verb | s'habituer, s'ajuster | résister
s'opposer | to be against | verb | résister | soutenir, consentir
se méfier | to distrust | verb | se défier | faire confiance, se fier
susciter | to arouse | verb | provoquer, éveiller | étouffer
subir | to undergo, to suffer | verb | endurer, supporter | infliger
l'essor | rapid growth | noun | le développement, l'expansion | le déclin
le déclin | decline | noun | la baisse, la décadence | l'essor, le progrès
la hausse | rise | noun | l'augmentation | la baisse, la diminution
la baisse | fall, drop | noun | la diminution, la chute | la hausse
la croissance | growth | noun | l'augmentation, le développement | la récession
la pénurie | shortage | noun | le manque | l'abondance, l'excès
l'abondance | abundance | noun | la profusion | la pénurie, le manque
l'atout | asset | noun | l'avantage, le point fort | le handicap, l'inconvénient
le défi | challenge | noun | le challenge |
l'égalité | equality | noun | la parité | l'inégalité
le préjugé | prejudice | noun | l'idée reçue, le parti pris |
la contrainte | constraint | noun | l'obligation | la liberté
le comportement | behaviour | noun | la conduite, l'attitude |
la confiance | trust | noun | | la méfiance
le bien-être | well-being | noun | le confort | le malaise, le mal-être
la souplesse | flexibility | noun | la flexibilité | la rigidité
la démarche | approach, step | noun | l'approche, la méthode |
la polémique | controversy | noun | la controverse | le consensus
le soutien | support | noun | l'appui, l'aide | l'opposition
davantage | more | adv | plus | moins
désormais | from now on | adv | dorénavant, à partir de maintenant | jusqu'à présent
néanmoins | nevertheless | adv | toutefois, cependant, pourtant |
auparavant | beforehand | adv | avant | après, ensuite
progressivement | gradually | adv | peu à peu, petit à petit | brusquement, soudain
volontiers | gladly | adv | avec plaisir | à contrecœur
notamment | in particular | adv | en particulier, entre autres |
concernant | concerning | prep | au sujet de, à propos de |
selon | according to | prep | d'après | contrairement à
parmi | among | prep | au milieu de |
"""
_T["c1"] = """
ambigu | ambiguous | adj | équivoque | univoque, clair
exhaustif | exhaustive | adj | complet | partiel, lacunaire
inéluctable | unavoidable | adj | inévitable, fatal | évitable
probant | conclusive | adj | concluant, convaincant | discutable
pertinent | relevant | adj | approprié, judicieux | hors de propos
judicieux | sensible, wise | adj | sensé, pertinent | maladroit, absurde
éphémère | short-lived | adj | passager, fugace | durable, éternel
pérenne | lasting | adj | durable, permanent | éphémère, provisoire
dérisoire | derisory, paltry | adj | insignifiant, ridicule | considérable
récurrent | recurring | adj | répétitif | exceptionnel, isolé
latent | latent | adj | caché, sous-jacent | manifeste, apparent
manifeste | obvious | adj | évident, flagrant | latent, caché
austère | austere | adj | sévère, dépouillé | luxueux, gai
candide | naive, guileless | adj | naïf, ingénu | rusé, retors
lucide | clear-sighted | adj | clairvoyant, perspicace | aveugle
prolixe | long-winded | adj | bavard, verbeux | concis, laconique
concis | concise | adj | bref, succinct | prolixe, verbeux
hétérogène | heterogeneous | adj | disparate, varié | homogène
obsolète | obsolete | adj | dépassé, périmé | actuel, moderne
désuet | old-fashioned | adj | suranné, démodé | moderne, à la mode
pragmatique | pragmatic | adj | réaliste, concret | idéaliste, dogmatique
véhément | vehement | adj | passionné, fougueux | mesuré, modéré
fallacieux | misleading | adj | trompeur, spécieux | véridique, honnête
corroborer | to corroborate | verb | confirmer, étayer | infirmer, contredire
infirmer | to invalidate | verb | démentir, réfuter | confirmer, corroborer
étayer | to back up | verb | appuyer, soutenir | affaiblir
réfuter | to refute | verb | contredire, démentir | prouver, confirmer
préconiser | to recommend | verb | recommander, prôner | déconseiller
occulter | to conceal, to overlook | verb | cacher, passer sous silence | révéler, dévoiler
dévoiler | to unveil | verb | révéler, divulguer | cacher, dissimuler
pallier | to make up for | verb | compenser, remédier à |
entraver | to hinder | verb | gêner, freiner | faciliter, favoriser
enrayer | to check, to stop | verb | stopper, juguler | propager
engendrer | to generate | verb | produire, provoquer |
exacerber | to intensify | verb | aggraver, attiser | apaiser, calmer
apaiser | to soothe | verb | calmer, adoucir | exciter, exacerber
abroger | to repeal | verb | annuler, abolir | promulguer
abolir | to abolish | verb | supprimer, abroger | instaurer, rétablir
instaurer | to establish | verb | établir, instituer | abolir, supprimer
s'avérer | to prove to be | verb | se révéler, se montrer |
s'insurger | to protest strongly | verb | se révolter, se rebeller | se soumettre
tergiverser | to dither | verb | hésiter, atermoyer | trancher, se décider
dénigrer | to disparage | verb | rabaisser, déprécier | louer, vanter
vanter | to praise | verb | louer, faire l'éloge de | dénigrer, déprécier
l'écueil | pitfall | noun | l'obstacle, le piège |
le clivage | divide | noun | la division, la fracture | l'union
l'essence | essence | noun | la nature, la substance |
le paradoxe | paradox | noun | la contradiction |
la connivence | tacit agreement | noun | la complicité | la discorde
l'éloge | praise | noun | la louange, le compliment | la critique, le blâme
la rigueur | rigour | noun | la précision, l'exactitude | le laxisme, l'approximation
le discernement | judgement, insight | noun | la lucidité, la perspicacité | l'aveuglement
l'apogée | peak | noun | le sommet, le zénith | le déclin
la prémisse | premise | noun | l'hypothèse | la conclusion
le dénouement | outcome | noun | l'issue, la conclusion | le début
jadis | long ago | adv | autrefois | aujourd'hui, de nos jours
sciemment | knowingly | adv | délibérément, volontairement | involontairement
d'emblée | right away | adv | aussitôt, immédiatement | peu à peu
hormis | except for | prep | sauf, excepté | y compris
moyennant | in return for | prep | en échange de, contre | sans
"""
def _rows():
    for lv, t in _T.items():
        for line in t.strip().split("\n"):
            w, en, pos, syn, ant = [x.strip() for x in (line + " ").split("|")]
            yield [w, en, lv, pos] + ["|".join(x.strip() for x in z.split(",") if x.strip()) for z in (syn, ant)]
SA = list(_rows())
