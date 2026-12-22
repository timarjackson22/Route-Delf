"""DALF C1: two complete practice papers, all texts our own. Format: CONTENT_BRIEFS.md, section 1.
Check: python3 -B tools/fr/check_papers.py c1"""

# ───────────────────────── PAPER 1 ─────────────────────────
P1_L1 = dict(
    t="Exercice 1",
    ins="Vous allez entendre deux fois un entretien radiophonique. Lisez d'abord les questions, puis choisissez la bonne réponse.",
    en="You will hear a radio interview twice. Read the questions first, then choose the right answer.",
    audio=[
        "Vous écoutez l'émission « Contrechamp ». Durée de l'entretien : environ sept minutes.",
        ["Journaliste", "Bonsoir et bienvenue dans « Contrechamp ». Mon invitée est géographe, mais une géographe un peu particulière, puisqu'elle travaille moins avec des cartes qu'avec des microphones. Solène Marchetti, vous étudiez depuis une quinzaine d'années ce qu'on appelle le paysage sonore. Alors, soyons directs : la ville fait-elle trop de bruit ?"],
        ["Invitée", "Je vais vous décevoir d'entrée de jeu, parce que je crois que la question est mal posée. « Trop de bruit », ça suppose qu'il existerait une bonne quantité, une sorte de dose prescrite. Or, quand on interroge les habitants, ils ne parlent presque jamais de quantité. Ils parlent de ce qu'ils entendent, de qui fait ce bruit, et surtout de la possibilité qu'ils ont, ou non, d'y échapper. Une cour d'école à dix heures, c'est objectivement assourdissant ; et pourtant, bien des riverains vous diront que ça leur manque pendant les vacances."],
        ["Journaliste", "Vous ne niez tout de même pas que le bruit rende malade ?"],
        ["Invitée", "Ah non, surtout pas, et je me méfie beaucoup de ceux qui se servent de mon travail pour le laisser entendre. Que l'exposition prolongée au trafic perturbe le sommeil et fatigue le cœur, les médecins l'ont solidement établi, je n'ai rien à y ajouter. Ce que je dis, c'est que le décibel est un excellent instrument pour le médecin et un instrument très pauvre pour l'urbaniste. Il mesure une pression. Il ne vous dit pas si vous entendez une fontaine ou une climatisation. À niveau égal, l'une vous repose, l'autre vous exaspère."],
        ["Journaliste", "Concrètement, comment travaillez-vous ?"],
        ["Invitée", "On marche. On part à six ou sept, des habitants, en général des gens qui ne se connaissent pas, et pendant une heure on se tait. C'est la consigne, la seule. Ensuite, on s'assoit et on raconte. Et ce qui me frappe, c'est que les gens commencent toujours par s'excuser : « Oh, moi, je n'ai rien entendu de spécial. » Puis il y en a un qui parle du rideau de fer du boulanger, une autre du bus qui s'abaisse à l'arrêt, avec ce soupir, vous savez… et là, ça ne s'arrête plus. On s'aperçoit que chacun avait en tête une carte sonore très précise de son quartier, mais qu'on ne la lui avait jamais demandée."],
        ["Journaliste", "Il y a trois ans, la ville de Port-Lannec vous a appelée à propos d'une place dont les riverains ne supportaient plus les terrasses."],
        ["Invitée", "Oui, la place des Tanneurs. La mairie s'attendait, je crois, à ce que je lui dise de combien de décibels il fallait baisser, et à partir de quelle heure. L'arrêté était pour ainsi dire déjà rédigé ! Et en écoutant les habitants, on a découvert que les conversations des terrasses, finalement, ils s'y étaient faits. Ce qui les réveillait, c'était autre chose : à une heure du matin, les chaises métalliques qu'on empile et qu'on traîne sur les pavés. Un bruit bref, irrégulier, impossible à anticiper. On a mis des patins en caoutchouc sous les chaises, et les cafetiers ont accepté de ne plus les empiler. Ça a coûté trois fois rien."],
        ["Journaliste", "Affaire classée, donc ?"],
        ["Invitée", "J'aimerais pouvoir vous dire oui. Les plaintes ont nettement diminué, c'est vrai, et la mairie en a fait une belle brochure. Mais ce que la brochure ne raconte pas, c'est que deux des familles qui se plaignaient le plus avaient déménagé entre-temps. Alors, quelle part revient aux patins, quelle part aux déménagements ? Honnêtement, je n'en sais rien. Et je préfère le dire, parce que depuis, on m'appelle de partout pour « la solution des patins », comme s'il y avait une recette."],
        ["Journaliste", "Entre les casques antibruit et les applications, chacun peut désormais se fabriquer son propre silence. C'est une bonne nouvelle, à vos yeux ?"],
        ["Invitée", "C'est une nouvelle ambiguë. Je serais mal placée pour faire la leçon : j'ai pris le train ce matin avec un casque sur les oreilles. Individuellement, c'est un soulagement formidable. Mais regardez ce que ça déplace. Tant que le bruit nous gêne ensemble, c'est un problème politique : on signe une pétition, on va voir le maire. Dès lors que chacun achète son silence, ça devient une question d'équipement personnel. Et ceux qui ne peuvent pas se l'offrir, ou qui travaillent dehors, n'ont plus grand monde à côté de qui protester."],
        ["Journaliste", "Le silence serait donc le nouveau produit de luxe ?"],
        ["Invitée", "Il l'a toujours été un peu : les beaux quartiers se sont rarement construits le long des voies ferrées. Ce qui est nouveau, c'est qu'on le vende en tant que tel : séjours silencieux, restaurants silencieux… Dans une même agglomération, vous allez trouver une école collée à une voie rapide et, à vingt minutes de là, un hôtel qui facture le calme à la nuit. Là, oui, je me mets en colère."],
        ["Journaliste", "Et la voiture électrique, qu'on nous présente comme le remède ?"],
        ["Invitée", "Elle va aider, mais moins qu'on ne l'imagine. À faible vitesse, la différence est réelle. Mais dès qu'on roule un peu vite, ce que vous entendez, c'est surtout le pneu sur la chaussée, et le pneu, lui, n'est pas devenu électrique. Donc, dans les petites rues du centre, bravo ; pour l'école au bord de la voie rapide, ça ne changera pas grand-chose. Moi, ce qui m'intéresse davantage, c'est ce qu'on va réentendre. Quand un fond sonore se retire, des choses apparaissent : des pas, des oiseaux, mais aussi les disputes du voisin. Il faudra s'y préparer, et ça, personne n'en parle."],
        ["Journaliste", "On vous a reproché de faire de la poésie là où il faudrait des normes."],
        ["Invitée", "Oui, un ingénieur me l'a dit en réunion publique, et la salle a beaucoup ri ; moi aussi, d'ailleurs. Mais je ne suis pas contre les normes. Au contraire, je voudrais qu'on les fasse respecter, ce qui nous changerait. Je dis simplement que la norme interdit le pire ; elle ne sait pas produire le mieux. Personne n'est jamais tombé amoureux d'un quartier parce qu'il était conforme."],
        ["Journaliste", "Un dernier mot : si un élu nous écoute, par quoi doit-il commencer ?"],
        ["Invitée", "Par se taire ! Non, je plaisante… à moitié. Qu'il fasse à pied, sans téléphone, le trajet d'un enfant qui va à l'école, puis celui d'une infirmière qui rentre à six heures du matin. Pas avec moi, pas avec un cabinet d'experts : avec eux. Après, et seulement après, qu'il commande une étude. Parce que si l'étude vient d'abord, elle répondra très bien à une question que personne ne s'était posée."],
    ],
    q=[
        dict(q="Pourquoi l'invitée juge-t-elle mal posée la première question du journaliste ?", o=["Elle réduit à une affaire de quantité une gêne qui dépend d'abord d'autres facteurs.", "Elle laisse croire que les villes sont plus bruyantes aujourd'hui qu'autrefois.", "Elle néglige les différences considérables qui existent d'une ville à l'autre."], a=0),
        dict(q="L'exemple de la cour d'école sert à montrer…", o=["que les riverains finissent par ne plus percevoir un bruit quotidien.", "que les bruits les plus forts sont aussi les moins bien acceptés.", "qu'un bruit intense peut être associé à quelque chose d'agréable."], a=2),
        dict(q="Quelle est la position de l'invitée sur les effets du bruit sur la santé ?", o=["Elle les tient pour probables, mais encore insuffisamment démontrés.", "Elle les reconnaît sans réserve et refuse qu'on l'enrôle pour les minimiser.", "Elle regrette que les médecins n'aient pas tenu compte de ses propres travaux."], a=1),
        dict(q="Que reproche-t-elle au décibel ?", o=["De ne rien dire de la nature de ce que l'on entend.", "De donner des mesures trop variables d'un appareil à l'autre.", "D'être un outil que les médecins eux-mêmes interprètent mal."], a=0),
        dict(q="Que révèlent les récits des participants après la marche ?", o=["Leur difficulté à décrire avec précision des sons ordinaires.", "Leur étonnement devant le bruit que produit leur quartier.", "Un savoir qu'ils possédaient sans en avoir conscience."], a=2),
        dict(q="Au moment où elle a fait appel à l'invitée, la mairie de Port-Lannec…", o=["hésitait entre plusieurs mesures de nature très différente.", "avait déjà une idée arrêtée de la réponse à apporter.", "cherchait surtout à protéger l'activité des cafetiers."], a=1),
        dict(q="Pourquoi le bruit des chaises était-il si mal supporté ?", o=["Parce qu'il s'ajoutait à celui des conversations.", "Parce que les cafetiers refusaient d'en parler.", "Parce qu'il était soudain et imprévisible."], a=2),
        dict(q="Quand elle évoque la brochure de la mairie, l'invitée veut surtout…", o=["mettre en garde contre une conclusion trop hâtive.", "se féliciter de voir son travail enfin reconnu.", "dénoncer des chiffres que la mairie aurait inventés."], a=0),
        dict(q="Selon elle, quel est le risque des casques antibruit ?", o=["Ils isolent les voyageurs et appauvrissent les échanges quotidiens.", "Ils transforment un combat commun en un problème que chacun règle seul.", "Ils habituent l'oreille à un silence que la ville ne peut pas offrir."], a=1),
        dict(q="Qu'est-ce qui provoque la colère de l'invitée ?", o=["Que les quartiers aisés aient toujours été construits à l'écart du bruit.", "Que les hôtels promettent un calme qu'ils sont incapables de garantir.", "Que le calme soit un argument commercial quand des enfants en sont privés."], a=2),
        dict(q="Que pense-t-elle de la voiture électrique ?", o=["Ses effets seront limités, et ses conséquences indirectes sont négligées.", "Elle sera surtout utile là où la circulation est la plus rapide.", "Elle rendra la ville si calme que les habitants s'en plaindront."], a=0),
        dict(q="Que conseille-t-elle en définitive aux élus ?", o=["De renoncer aux études, qui n'apprennent rien aux habitants.", "De partager l'expérience des usagers avant de consulter des spécialistes.", "D'organiser des marches silencieuses sous la conduite d'un géographe."], a=1),
    ])

P1_L2 = dict(
    t="Exercice 2",
    ins="Vous allez entendre une seule fois deux documents radiophoniques courts. Pour chaque document, répondez aux trois questions.",
    en="You will hear two short radio items once only. For each one, answer the three questions.",
    audio=[
        "Document 1.",
        ["Chroniqueuse", "La scène se passe lundi matin. Un cadre de cinquante-sept ans arrive dans sa nouvelle entreprise ; à neuf heures cinq, une jeune collègue lui lance : « Ici, tout le monde se tutoie ! » Tout le monde, c'est-à-dire, désormais, lui aussi. Notez bien la tournure : ce n'est pas une proposition, c'est un règlement qui sourit. Je n'ai rien contre le « tu ». J'en use, j'en abuse même. Mais on nous le vend comme la fin de la hiérarchie, et là, permettez-moi de tousser. Car le jour des entretiens annuels, c'est toujours la même personne qui décide de votre augmentation, et il est même un peu plus difficile de la contredire quand elle vous a appelé par votre prénom toute l'année. Le « vous », lui, avait un mérite : il disait franchement la distance, et donc il permettait, un beau jour, de la réduire. À deux. D'un commun accord. C'était un petit événement. Un « tu » obligatoire n'est plus un cadeau, c'est un badge. Alors, faut-il revenir en arrière ? Certainement pas. Qu'on nous laisse simplement choisir : il me semble que, dans une entreprise vraiment décontractée, on devrait avoir le droit d'être un peu raide."],
        "Document 2.",
        ["Reporter", "À une heure de piste de Ziguinchor, dans le sud du Sénégal, le bâtiment ne paie pas de mine : des murs de terre, un toit de tôle, une porte fermée par deux cadenas. Deux, parce que les clés sont confiées à deux femmes de familles différentes. À l'intérieur, des dizaines de bocaux : du riz, du mil, du niébé, des variétés locales que plus aucun marchand ne vend. La règle tient en une phrase : qui emprunte un bol de semences en rend deux après la récolte. On pourrait croire à un musée. Les fondatrices s'en défendent vivement : une graine qu'on ne sème pas, disent-elles, est une graine qui meurt, et chaque variété doit donc retourner en terre régulièrement. Elles ne rejettent pas pour autant les semences améliorées, plus productives les bonnes années. Simplement, quand la pluie tarde ou que l'eau salée remonte dans les rizières, ce sont souvent les vieilles variétés qui tiennent. Le plus difficile n'est d'ailleurs pas de conserver les graines, mais ce qui va avec : quand semer, dans quel sol, avec quoi les cuisiner. Alors, depuis l'an dernier, à côté de chaque bocal, il y a aussi un enregistrement."],
    ],
    q=[
        dict(q="Document 1. Que souligne la chroniqueuse par la formule « un règlement qui sourit » ?", o=["La bonne humeur sincère qui règne dans l'entreprise.", "L'absurdité de règles que personne n'applique.", "La contrainte que dissimule un ton amical."], a=2),
        dict(q="Document 1. Selon elle, le tutoiement généralisé…", o=["masque les rapports de pouvoir sans les supprimer.", "facilite la négociation avec les supérieurs.", "humilie avant tout les salariés les plus âgés."], a=0),
        dict(q="Document 1. Que souhaite-t-elle en conclusion ?", o=["Le retour du « vous » dans la vie professionnelle.", "La liberté pour chacun de garder ses distances.", "Une règle claire, identique pour tous les services."], a=1),
        dict(q="Document 2. Pourquoi les fondatrices refusent-elles l'idée de musée ?", o=["Parce que les graines ne survivent que si l'on s'en sert.", "Parce que le bâtiment ne peut pas accueillir de visiteurs.", "Parce que les variétés conservées n'ont rien de rare."], a=0),
        dict(q="Document 2. Quelle est leur attitude envers les semences améliorées ?", o=["Elles les combattent comme une menace pour la région.", "Elles leur reconnaissent des qualités, mais aussi des limites.", "Elles les croisent avec les variétés anciennes pour les renforcer."], a=1),
        dict(q="Document 2. À quoi servent les enregistrements ?", o=["À contrôler les emprunts et les restitutions.", "À faire connaître le projet hors du village.", "À préserver le savoir-faire lié aux graines."], a=2),
    ])

P1_R = dict(
    t="Exercice unique",
    ins="Lisez l'article, puis répondez aux questions en choisissant la bonne réponse.",
    en="Read the article, then answer the questions by choosing the right answer.",
    texts=[dict(h="Le grenier sans fond", b="""À la mort de ma grand-tante Odile, nous avons trouvé dans son armoire une boîte à chaussures. Elle contenait quarante et une photographies. C'était tout ce qu'une vie de quatre-vingt-neuf ans avait jugé bon de laisser en images : un mariage, trois enfants sur une plage, un chien, un homme que personne n'a su identifier et qui revient pourtant quatre fois. Nous avons passé l'après-midi autour de cette boîte. Le soir venu, j'ai consulté, par curiosité, le compteur de mon téléphone. Il affichait trente et un mille deux cents images. J'aurais dû me sentir riche. J'ai plutôt éprouvé la gêne de celui qui, invité à montrer sa bibliothèque, ouvrirait la porte d'un entrepôt.

Car enfin, que faisons-nous de tout cela ? Rien, le plus souvent. Nous photographions le plat, le reçu, le panneau du parking ; nous gardons les messages, les brouillons, les captures d'écran dont nous avons oublié le motif. Et nous appelons « mémoire » cet empilement, trompés par un mot que l'informatique a emprunté à l'esprit humain sans jamais le lui rendre. Une mémoire, pourtant, ne se contente pas de stocker : elle choisit, déforme, relie, laisse tomber. Le téléphone, lui, n'a pas de souvenirs. Il a des fichiers.

On m'objectera que la plainte n'est pas neuve. Je le concède volontiers. Dès l'Antiquité, des philosophes soupçonnaient l'écriture d'affaiblir la mémoire de ceux qui s'y fieraient ; l'imprimerie, plus tard, fit craindre une inondation de livres que nul n'aurait le temps de lire. Chaque époque a son déluge, et chaque époque y a survécu. Il serait donc commode de hausser les épaules et de ranger notre inquiétude au rayon des vieilles peurs. Ce serait pourtant manquer ce que la situation présente a de singulier.

Ce qui a changé, en effet, ce n'est pas tant la quantité que le sens de la pente. Pendant des millénaires, l'oubli a été gratuit et la conservation coûteuse. Pour qu'une chose dure, il fallait la copier, la relier, la mettre à l'abri de l'eau, des souris et des héritiers. Tout ce qui parvenait jusqu'à nous avait été voulu par quelqu'un, ou sauvé par un heureux hasard. Aujourd'hui, la pente s'est inversée : garder ne demande plus aucun geste, c'est effacer qui réclame du temps, de l'attention et parfois du courage. Qui n'a pas renoncé, au bout de vingt minutes, à trier les photos d'une seule semaine de vacances ? L'oubli est devenu un travail, et comme tous les travaux ingrats, nous le remettons à demain.

Ceux dont c'est le métier le savent mieux que personne. On imagine volontiers l'archiviste en gardien jaloux qui ne jetterait jamais rien. C'est tout le contraire. Une bonne partie de sa tâche consiste à éliminer, selon des règles, au terme de longues discussions, en laissant une trace de ce qui a été détruit et des raisons de l'avoir fait. « Un fonds où l'on a tout gardé est un fonds où l'on ne trouvera rien », m'a dit un jour l'une d'elles, en ajoutant avec malice que ses visiteurs les plus reconnaissants étaient ceux auxquels elle avait épargné neuf cartons sur dix. Le tri n'est pas l'ennemi de la mémoire ; il en est la condition. Encore faut-il qu'il soit assumé : celui qui élimine doit pouvoir dire pourquoi, et accepter qu'on lui donne tort dans cinquante ans. C'est cette responsabilité, je crois, bien plus que le manque de temps, qui nous fait reculer devant notre propre corbeille.

Faute de trier nous-mêmes, nous laissons trier à notre place. Chaque matin, mon téléphone me propose, sans que je lui aie rien demandé, « un souvenir ». La sélection est accompagnée d'une musique tendre et tombe parfois juste. Elle m'a aussi offert, entre deux couchers de soleil, le visage d'un ami avec lequel je suis brouillé, puis la chambre d'hôpital de mon père. La machine ne commet pas là une maladresse ; elle fait exactement ce pour quoi on l'a conçue, c'est-à-dire me retenir quelques instants devant l'écran. Que l'émotion soit douce ou cruelle lui est parfaitement égal. J'ai longtemps cru que je lui avais confié mes souvenirs ; je crains de lui avoir plutôt confié le soin de décider quand je dois en avoir.

L'affaire se complique lorsqu'on quitte l'intime pour la vie publique. Une sottise écrite à seize ans pouvait jadis compter sur la distraction générale ; elle ressurgit désormais à trente, intacte, sans son contexte ni le ton sur lequel elle fut dite. Le droit a commencé d'y répondre, en Europe notamment, en permettant à chacun de demander, sous certaines conditions, que des informations dépassées ne soient plus associées à son nom. Je m'en réjouis. Mais je me garderai d'en faire un étendard, car l'oubli n'est pas toujours innocent. Il arrive qu'il arrange les puissants davantage que les étourdis, et bien des victimes ne demandent rien d'autre que ceci : qu'on n'efface pas. La question n'est donc pas de savoir s'il faut oublier, mais qui tient la gomme.

Restent les historiens, ou du moins l'argument qu'on brandit en leur nom. Songez, me dit-on, à la chance de ceux qui nous étudieront ! Des vies ordinaires, dont le passé n'a presque rien gardé, leur parviendront enfin dans tous leurs détails. L'argument est généreux, et je lui ai longtemps été sensible. Il suppose néanmoins que ces milliards de fichiers leur parviennent. Or rien n'est moins sûr. Le papier de ma grand-tante a traversé le siècle au fond d'une armoire, sans mot de passe ni mise à jour. Combien d'entre nous sauraient ouvrir aujourd'hui les disquettes de leurs études ? Un format disparaît, une entreprise ferme, un abonnement n'est plus réglé, et des pans entiers de nos vies s'éteignent sans bruit. Tel est le paradoxe où nous sommes installés : nous n'effaçons rien, et nous ne sommes pas certains de transmettre quoi que ce soit.

Ajoutons, pour les esprits pratiques, que ce grenier sans fond a bel et bien un plancher. Nous parlons de « nuage », et le mot est si léger que l'on en oublierait les hangars, les câbles, les machines qu'il faut refroidir jour et nuit pour que demeurent accessibles nos captures d'écran et nos photos floues. Je ne voudrais pas exagérer l'argument : mes trente et un mille images pèsent sans doute moins, à elles seules, que certains de mes trajets en voiture, et je me méfie des vertus qui ne coûtent rien à ceux qui les prêchent. Il n'empêche : une société qui se dit soucieuse de sobriété pourrait se demander pourquoi l'effacement est le seul geste d'économie auquel personne ne l'invite.

Je ne plaide pas pour le retour à la boîte à chaussures. J'aime recevoir, à l'autre bout du monde, la photo d'un nouveau-né vieux de dix minutes, et je n'ai aucune envie de rendre ce plaisir. Je ne crois pas davantage aux grands nettoyages de printemps, dont on sort épuisé et vaguement coupable. Je propose plus modeste : un rite. Chez nous, depuis deux ans, le dernier dimanche de décembre, chacun apporte douze images de l'année, pas une de plus, imprimées, et dit pourquoi il a retenu celles-là. On proteste, on négocie, on triche un peu. Mon fils, la première fois, a soutenu qu'il était impossible de résumer une année en douze photos. Il avait raison, bien sûr. C'est précisément pour cela que nous parlons jusqu'à minuit.

Quant à l'inconnu des quatre photographies, nous ne saurons sans doute jamais qui il était. Un cousin a proposé de soumettre son visage à un logiciel de reconnaissance, et nous avons, un peu à notre propre surprise, refusé. Odile avait gardé cet homme ; elle n'avait pas écrit son nom au dos. Il nous a semblé que ces deux décisions se valaient, et qu'elles nous étaient adressées l'une et l'autre.""")],
    q=[
        dict(q="Quel effet produit sur l'auteur la comparaison entre la boîte et son téléphone ?", o=["Une certaine honte devant une abondance sans ordre.", "Une légitime fierté devant l'étendue de ses souvenirs.", "Un regret de n'avoir pas photographié sa grand-tante."], a=0),
        dict(q="Que reproche l'auteur au mot « mémoire » appliqué aux appareils ?", o=["D'être devenu trop technique pour le grand public.", "De faire passer un simple stockage pour une activité de l'esprit.", "De laisser croire que les machines finiront par penser."], a=1),
        dict(q="Quel rôle joue le troisième paragraphe dans l'argumentation ?", o=["Il apporte la preuve historique que le danger actuel est imaginaire.", "Il illustre par des exemples anciens la thèse qui vient d'être énoncée.", "Il admet une objection avant d'annoncer pourquoi elle ne suffit pas."], a=2),
        dict(q="Que signifie l'expression « le sens de la pente » ?", o=["Ce qui se produit de soi-même quand on ne fait rien.", "Le déclin progressif des capacités de mémorisation.", "La vitesse à laquelle les techniques se succèdent."], a=0),
        dict(q="Selon l'auteur, ce que le passé nous a légué…", o=["représente fidèlement la vie quotidienne de nos ancêtres.", "a été préservé par une intention ou par la chance.", "a surtout souffert de la négligence des héritiers."], a=1),
        dict(q="Pourquoi l'auteur évoque-t-il le travail de l'archiviste ?", o=["Pour rendre hommage à une profession menacée par le numérique.", "Pour regretter que des documents précieux aient été détruits.", "Pour montrer que conserver suppose nécessairement d'éliminer."], a=2),
        dict(q="Pourquoi certains visiteurs sont-ils reconnaissants envers l'archiviste ?", o=["Elle leur a évité de se perdre dans une masse inutile.", "Elle leur a laissé consulter des cartons confidentiels.", "Elle a sauvé leurs papiers de famille de la destruction."], a=0),
        dict(q="Aux yeux de l'auteur, quand le téléphone affiche une image douloureuse, il…", o=["trahit un défaut que les concepteurs devraient corriger.", "obéit à son but, qui est de capter l'attention.", "cherche à provoquer la tristesse plutôt que la joie."], a=1),
        dict(q="Quelle crainte résume la fin du sixième paragraphe ?", o=["Celle de voir ses souvenirs intimes vendus à des inconnus.", "Celle de ne plus pouvoir se souvenir sans l'aide d'un écran.", "Celle d'avoir abandonné à un appareil la maîtrise de son passé."], a=2),
        dict(q="Quelle est la position de l'auteur sur le droit à l'effacement ?", o=["Il l'approuve, tout en refusant d'y voir une valeur absolue.", "Il le rejette, parce qu'il protège surtout les puissants.", "Il l'estime inutile, puisque les réseaux gardent tout."], a=0),
        dict(q="Que veut dire l'auteur par « qui tient la gomme » ?", o=["Il faudrait confier l'effacement à des techniciens compétents.", "L'essentiel est de savoir qui a le pouvoir de décider de l'oubli.", "Chacun est responsable des traces qu'il a lui-même laissées."], a=1),
        dict(q="Que répond l'auteur à l'argument tiré des futurs historiens ?", o=["Les vies ordinaires n'auront que peu d'intérêt pour eux.", "Ils disposeront de trop de documents pour les étudier tous.", "La survie de nos archives numériques n'a rien de garanti."], a=2),
        dict(q="En quoi consiste le « paradoxe » du huitième paragraphe ?", o=["Tout garder n'assure pas que quelque chose subsistera.", "Plus on photographie sa vie, moins on la vit pleinement.", "Les objets fragiles ont plus de valeur que les objets solides."], a=0),
        dict(q="Pourquoi le fils a-t-il « raison », selon l'auteur ?", o=["Le nombre de photos autorisé devrait en effet être augmenté.", "La limite est absurde, mais c'est elle qui fait naître le récit.", "Les images imprimées restent inférieures à celles de l'écran."], a=1),
        dict(q="Que révèle le refus d'identifier l'inconnu ?", o=["La crainte d'apprendre un secret de famille embarrassant.", "Une méfiance de principe envers toutes les technologies.", "Le respect d'un silence perçu comme un choix de la défunte."], a=2),
    ])

P1_SRC = """**Document 1 : Rendre l'île à ceux qui l'habitent**
(tribune d'une élue locale, presse régionale)

Au mois d'août, il faut quarante minutes à notre infirmière pour traverser un bourg qui compte trois rues. Les visiteurs n'y sont pour rien, individuellement : ils sont polis, ils ramassent leurs papiers, ils disent bonjour. Mais ils sont, certains jours, dix fois plus nombreux que nous. Voilà ce que ne comprennent pas ceux qui nous parlent d'accueil et de générosité, généralement depuis des villes où ils ferment leur porte à clé.

J'ai donc proposé au conseil municipal un plafond quotidien : au-delà d'un certain nombre de passagers, plus aucun bateau n'accosterait. On m'a aussitôt traitée d'égoïste. Je voudrais répondre calmement. Une île n'est pas un décor, c'est un organisme. L'eau douce y vient d'une nappe étroite que l'on épuise dès juillet ; les sentiers, élargis par des milliers de semelles, se transforment en ravines aux premières pluies ; les oiseaux ont déserté deux des trois falaises où ils nichaient. Aucune de ces réalités n'est négociable, et aucune campagne d'affichage invitant au « tourisme responsable » n'y a jamais rien changé. Nous en avons financé quatre.

Il y a plus grave, parce que moins visible. Quand une maison se loue en une semaine ce qu'un jeune couple paierait en deux mois, le jeune couple s'en va. Notre école a perdu une classe ; la seconde est menacée. La boulangerie ouvre d'avril à octobre. Nous sommes en train de devenir un lieu que l'on visite parce qu'il est authentique et qui ne l'est plus parce qu'on le visite. Que viendront voir les touristes le jour où il ne restera, derrière les volets fraîchement repeints, que d'autres touristes ?

J'entends l'argument économique. Le tourisme fait vivre une famille sur deux, et je serais folle de vouloir le chasser. Je crois au contraire que je le protège. Un site dégradé n'attire plus personne, et il se dégrade bien avant que les recettes ne baissent, si bien qu'on s'en aperçoit toujours trop tard. Limiter, ce n'est pas interdire : c'est étaler, faire revenir en mai ceux qui se bousculent en août, et leur offrir autre chose qu'une file d'attente.

On me dit enfin que la mer et la lande appartiennent à tout le monde. Certes. Mais ce qui est à tous n'est à la merci de personne. Un musée limite le nombre d'entrées, un théâtre refuse des spectateurs, et nul ne crie à la confiscation. Pourquoi faudrait-il qu'un paysage, parce qu'il n'a ni murs ni guichet, soit le seul patrimoine que l'on ait le droit d'user jusqu'à la corde ?

**Document 2 : Des quotas, mais pour qui ?**
(analyse d'un économiste du tourisme, revue mensuelle)

L'idée séduit de plus en plus de communes : fixer un nombre maximal de visiteurs et n'en admettre aucun de plus. Elle a pour elle la clarté du chiffre. Elle a contre elle, me semble-t-il, tout ce que le chiffre dissimule.

Commençons par ce que l'on sait. Dans la plupart des lieux réputés « saturés », la foule se concentre sur quelques rues, quelques semaines, et souvent quelques heures. À deux kilomètres du belvédère que tout le monde photographie, le promeneur est seul. Le problème est donc moins celui du nombre que celui de la répartition, et un plafond global traite un embouteillage en réduisant le nombre de conducteurs du pays. Des navettes cadencées, des horaires d'ouverture élargis, une signalisation qui propose d'autres itinéraires produisent des résultats moins spectaculaires, mais plus durables.

Vient ensuite la question qui fâche : comment choisir ? Si l'on réserve par internet, on favorise ceux qui planifient leurs vacances six mois à l'avance, donc rarement ceux dont l'emploi du temps est décidé par un employeur. Si l'on fait payer, on trie par le portefeuille, et l'on transforme un bien commun en privilège. La famille modeste de la ville voisine, qui venait pique-niquer le dimanche sur un coup de tête, sera la première exclue, alors qu'elle n'a jamais été la cause du problème. Il est tout de même étrange qu'au nom de la défense des lieux on en écarte d'abord ceux qui en vivent le plus près.

Soyons justes : les habitants ne sont pas des enfants gâtés. Les loyers qui s'envolent, les commerces qui ferment l'hiver, les services publics calculés pour la population de janvier sont des maux bien réels. Mais un quota de visiteurs à la journée n'y remédie en rien. Ce n'est pas l'excursionniste qui fait monter le prix des maisons, c'est la transformation des logements en hébergements de courte durée. C'est là qu'il faut agir, par l'impôt, par le règlement, par la construction, ce qui demande, il est vrai, davantage de courage politique que l'installation d'une barrière.

Il existe des cas où la limitation s'impose : une grotte ornée que le souffle humain altère, une réserve où niche une espèce rare. Encore faut-il que la mesure soit fondée sur des observations vérifiables, revue régulièrement et assortie de places gratuites pour les gens du pays. À défaut, le quota devient ce qu'il est déjà en certains endroits : un argument publicitaire. Car rien n'attire davantage, chacun le sait, qu'un lieu où l'on n'est pas sûr d'entrer."""

P1_W = [
    dict(
        t="Exercice 1 : Synthèse",
        ins="Faites la synthèse des deux documents, en 220 à 240 mots, avec vos propres mots et sans donner votre avis.",
        en="Write a synthesis of the two documents in 220–240 words, in your own words and without giving your opinion.",
        task="Vous travaillez pour une association de communes littorales. Pour la lettre d'information destinée à ses élus, vous rédigez une synthèse des deux documents. Dégagez les idées essentielles, organisez-les selon un plan qui vous est propre et présentez-les sous la forme d'un texte unique et cohérent. N'ajoutez aucune information, aucun commentaire personnel, et ne recopiez pas de phrases des documents.",
        type="synthèse", reg="neutral", words=[220,240], source=P1_SRC,
        points=[
            dict(es="Annoncer le thème commun et la question que posent les deux documents", en="State the shared theme and the question both documents raise", kw=["frequentation"]),
            dict(es="Rapprocher les constats partagés (nature, logement, vie locale)", en="Bring together what both observe (nature, housing, local life)", kw=["logement", "commerces"]),
            dict(es="Opposer les deux jugements sur le quota", en="Contrast the two views of a cap", kw=["plafond", "quota", "contingent"]),
            dict(es="Rendre compte de la question de l'équité", en="Report the question of fairness", kw=["equit", "modeste", "injust"]),
            dict(es="Présenter les conditions et les solutions de rechange", en="Present the conditions and the alternatives", kw=["condition", "etaler", "etalement"]),
        ],
        model="""Comment concilier l'attrait des sites touristiques et leur survie ? Une élue insulaire et un économiste s'interrogent tous deux sur l'opportunité d'en plafonner la fréquentation.

Leurs diagnostics se recoupent largement. L'un et l'autre constatent que l'afflux saisonnier désorganise la vie locale : les logements deviennent inabordables, les commerces baissent le rideau hors saison et les services se révèlent inadaptés. L'élue y ajoute des atteintes au milieu naturel, qu'il s'agisse de l'eau, des sols ou de la faune.

Les analyses divergent en revanche quant aux causes. La première incrimine le nombre même des visiteurs, que les appels à la responsabilité n'ont pas fait fléchir. Le second met plutôt en cause leur concentration dans l'espace et dans le temps, et attribue la crise immobilière aux locations de courte durée, non aux excursionnistes.

Il en découle deux conceptions de l'équité. Pour l'une, tout patrimoine fragile suppose un accès réglé, comme c'est l'usage dans les lieux culturels ; pour l'autre, la réservation ou le péage pénaliserait d'abord les voisins aux revenus modestes.

Le désaccord n'est cependant pas total. Tous deux jugent souhaitable de mieux étaler les venues, et l'économiste lui-même admet un contingentement, à condition qu'il repose sur des données sérieuses, qu'il soit réexaminé et qu'il ménage les riverains. Restent à ses yeux prioritaires l'aménagement des transports et une politique du logement plus ferme."""),
    dict(
        t="Exercice 2 : Essai argumenté",
        ins="Rédigez un texte argumenté de 250 à 320 mots, structuré et convaincant.",
        en="Write a structured, convincing argued text of 250–320 words.",
        task="Un magazine de voyage francophone ouvre ses pages à ses lecteurs sur la question : « Faut-il renoncer à visiter les lieux que l'on aime ? » Vous écrivez un article dans lequel vous prenez clairement position. Vous pouvez vous inspirer des documents de l'exercice 1, mais sans les reprendre : appuyez-vous sur votre réflexion et sur vos propres exemples. Votre but est de faire réfléchir des voyageurs convaincus de bien faire.",
        type="article argumenté", reg="neutral", words=[250, 320],
        points=[
            dict(es="Entrer dans le sujet par une accroche et formuler la question", en="Open with a hook and frame the question", kw=["question", "faut il"]),
            dict(es="Annoncer clairement votre position", en="State your position clearly", kw=["renonc", "je crois", "a mes yeux"]),
            dict(es="Développer au moins deux arguments illustrés d'exemples", en="Develop at least two arguments with examples", kw=["exemple", "d'abord", "ainsi"]),
            dict(es="Prendre en compte une objection et y répondre", en="Deal with an objection and answer it", kw=["objecter", "certes", "dira"]),
            dict(es="Conclure en élargissant ou par une proposition", en="Conclude with a broader view or a proposal", kw=["propose", "peut etre", "revenir"]),
        ],
        model="""**Aimer moins, ou aimer mieux ?**

Nous avons tous un lieu dont nous parlons à voix basse, de peur que d'autres ne le découvrent. Cette petite jalousie contient déjà toute la question : nous savons que notre présence, multipliée par mille, abîme ce qui nous attire. Faut-il pour autant rester chez soi ? Je ne le crois pas ; mais il faut renoncer à une certaine manière de partir.

D'abord, l'abstention des plus scrupuleux ne sauve rien. Si seuls restent à la maison ceux qui respectent les sentiers, les lieux seront livrés à ceux qui les piétinent. On ne protège en outre que ce à quoi l'on tient : combien de rivières ont été défendues par des pêcheurs, de quartiers par des promeneurs ? Privé de visiteurs, un paysage perd aussi des témoins.

Ce qui use les lieux, c'est surtout notre façon de les consommer. Trois villes en quatre jours, la même photographie prise du même parapet, puis le départ : nous ne visitons pas, nous vérifions. J'ai passé l'an dernier dix jours dans une vallée du Jura que nul ne m'enviait. J'y ai appris le nom des vaches du voisin et celui des vents. Aucun monument ne m'a manqué.

Certes, on m'objectera que ce luxe suppose du temps, et que celui qui n'a qu'une semaine veut voir l'essentiel. L'argument est sérieux. Il plaide cependant pour des voyages moins nombreux, non pour des voyages plus pressés : une semaine suffit pour un village, jamais pour un continent.

Je propose donc une règle simple : avant de réserver, se demander ce que l'on ferait là-bas si l'on n'avait pas d'appareil photo. Si la réponse tarde à venir, peut-être vaut-il mieux laisser la place. Et si elle vient aussitôt, partons sans honte, hors saison de préférence, avec l'intention de revenir plutôt que celle de tout voir."""),
]

P1_CARD = """**Document 1 : « J'ai posé ma cravate pour un rabot »**

Ils étaient juristes, contrôleurs de gestion, chargés de communication ; les voilà boulangers, ébénistes ou maraîchers. La presse raffole de ces portraits, toujours bâtis sur le même modèle : l'ennui du bureau, le déclic, la reprise d'études, puis la lumière du matin sur l'atelier. Je suis moi-même passé d'une compagnie d'assurances à une menuiserie, et je ne regrette rien. Mon travail a désormais un début, une fin et une odeur. Quand un client passe la main sur une table, je sais à quoi j'ai servi, ce que dix années de tableaux ne m'avaient jamais appris.

Mais je voudrais corriger l'image. On ne raconte ni le dos douloureux à quarante-cinq ans, ni les factures impayées, ni les soirs de comptabilité, car le bureau que j'avais quitté m'a suivi jusque dans l'atelier. On oublie surtout de préciser que j'avais des économies et une compagne salariée. Mes apprentis, eux, n'ont pas choisi ce métier contre un autre : ils y sont entrés à quinze ans, et aucun journaliste n'est jamais venu leur demander s'ils avaient trouvé un sens à leur vie.

L'un d'eux m'a posé un jour une question qui m'est restée : « Pourquoi vous, on vous félicite, et moi, on me plaint ? » Je n'ai pas su quoi répondre. Nous faisons pourtant les mêmes assemblages, avec les mêmes outils, et les siens sont souvent plus justes que les miens. La différence n'est pas dans nos mains, elle est dans ce que l'on sait de nous. Moi, j'aurais pu faire autre chose ; de lui, on suppose le contraire. Tant qu'il en sera ainsi, je me méfierai des beaux articles sur le retour au concret, y compris de ceux où figure ma photo.

**Document 2 : Le beau geste et la mauvaise orientation**

Notre société parle des métiers manuels avec des trémolos dans la voix, puis change de ton dès qu'il s'agit de ses propres enfants. Dans les réunions de parents, l'enseignement professionnel demeure ce que l'on conseille aux élèves des autres. On y oriente encore trop souvent par l'échec, comme si l'habileté était un lot de consolation, alors même que les entreprises du bâtiment, du soin ou de la réparation peinent à recruter.

La mode de la reconversion ne change rien à cette hiérarchie ; elle pourrait même la conforter. Quand un cadre devient fromager, on salue son audace, donc, implicitement, tout ce à quoi il a renoncé. La vraie reconnaissance serait moins romantique : des salaires corrects, des ateliers bien équipés, des passerelles permettant de reprendre des études à tout âge, dans les deux sens. Elle supposerait aussi de cesser d'opposer la main et la tête. Il suffit d'avoir observé un électricien chercher une panne pour savoir que l'intelligence ne s'arrête pas au poignet.

Reste une difficulté dont on parle peu : le discours officiel arrive trop tard. À quinze ans, un élève a déjà entendu des centaines de fois qu'il devait bien travailler « pour ne pas finir » dans tel ou tel métier. Aucune campagne de communication, aucune journée portes ouvertes ne pèse bien lourd en face de ces petites phrases. C'est donc dès l'école primaire que tout se joue, dans les gestes que l'on enseigne, ceux que l'on note et ceux que l'on ignore. Un pays qui manque de plombiers et qui forme ses enfants à les plaindre n'a pas un problème de recrutement : il a un problème de cohérence. Et ce problème, aucun reportage attendri sur un avocat devenu apiculteur ne suffira à le résoudre."""

P1_S = [
    dict(
        t="Exercice 1 : Exposé",
        ins="À partir des deux documents, préparez un exposé structuré sur le thème proposé, puis présentez-le.",
        en="Using the two documents, prepare a structured talk on the theme, then give it.",
        task="Thème : « Les métiers manuels sont-ils vraiment revalorisés ? » Vous présentez une réflexion ordonnée, avec une introduction et une conclusion, en vous servant des documents comme d'une base. Mettez en évidence quelques points importants et ajoutez vos propres idées et exemples : il ne s'agit ni d'un résumé ni d'un compte rendu des textes.",
        prep=60, speak=9, words=[480, 640], card=P1_CARD,
        points=[
            dict(es="Introduire le sujet, poser une problématique et annoncer le plan", en="Introduce the topic, set the central question and announce the plan", kw=["plan", "je montrerai", "dans un premier temps"]),
            dict(es="Montrer ce qui change dans l'image de ces métiers", en="Show what is changing in the image of these jobs", kw=["reconversion", "image"]),
            dict(es="Expliquer les limites de ce changement", en="Explain the limits of this change", kw=["limite", "orientation", "hierarchie"]),
            dict(es="Apporter des exemples personnels, hors des documents", en="Bring in examples of your own, not from the documents", kw=["exemple", "suisse", "quebec"]),
            dict(es="Proposer des pistes concrètes", en="Suggest concrete measures", kw=["salaire", "passerelle", "propos"]),
            dict(es="Conclure en répondant à la question", en="Conclude by answering the question", kw=["pour conclure", "en conclusion"]),
        ],
        model="""Mesdames, Messieurs, il y a quelques mois, un ami ingénieur m'a annoncé qu'il devenait boulanger. Toute la table l'a félicité. Le lendemain, la fille d'un collègue a déclaré qu'elle voulait entrer en apprentissage de boulangerie à quinze ans ; on lui a demandé si elle avait des difficultés en mathématiques. C'est le même métier, mais ce n'est pas le même regard. Je voudrais donc poser la question suivante : assiste-t-on à une véritable revalorisation des métiers manuels, ou seulement à une mode qui profite à quelques-uns ? Dans un premier temps, je montrerai ce qui a changé ; j'examinerai ensuite les limites de ce changement ; enfin, je proposerai quelques pistes.

Il serait injuste de nier l'évolution de l'image de ces métiers. Les récits de reconversion se multiplient, et ils expriment un besoin réel : voir le résultat de son travail. L'auteur du premier document le dit joliment quand il parle d'une tâche qui a un début et une fin. J'ajouterais deux raisons qui ne figurent pas dans les textes. La première est écologique : nous redécouvrons qu'un objet se répare, et donc que nous avons besoin de gens capables de le réparer. La seconde est technique : beaucoup de tâches de bureau s'automatisent, alors qu'aucun logiciel ne débouche un évier.

Cependant, cette admiration a ses limites. D'abord, elle est sélective. On célèbre l'ébéniste et le fromager, rarement le couvreur ou l'agent d'entretien. Autrement dit, on aime les métiers manuels quand ils ressemblent à un art. Ensuite, elle dépend du point de départ. Celui qui choisit l'atelier après de longues études dispose souvent d'un filet de sécurité ; celui qu'on y envoie parce que ses notes sont mauvaises n'a rien choisi du tout. Le deuxième document va jusqu'à suggérer que la reconversion conforte la hiérarchie. Je nuancerais : elle la révèle plutôt qu'elle ne la crée. La vraie cause est à chercher du côté de l'orientation scolaire, qui sépare très tôt ceux qui pensent et ceux qui font.

Est-ce une fatalité ? Certainement pas. Prenons l'exemple de la Suisse, où l'apprentissage concerne une grande partie des jeunes et n'empêche nullement d'accéder plus tard à une haute école. La voie y est respectée parce qu'elle reste ouverte. Cela me conduit à trois propositions. Premièrement, des salaires et des conditions de travail dignes, car l'estime ne soulage pas un dos abîmé. Deuxièmement, des passerelles dans les deux sens, à tout âge. Troisièmement, une idée plus simple : que tous les élèves, y compris les meilleurs, passent quelques heures par semaine dans un atelier. On respecte mieux un geste quand on l'a soi-même raté. J'en parle en connaissance de cause : j'ai essayé une fois de poser du carrelage, et je n'ai plus jamais trouvé la facture d'un carreleur excessive. J'ajoute que cette mesure aurait un autre mérite, celui de combattre les petites phrases que les enfants entendent à la maison et qui, comme le rappelle le second document, pèsent davantage que les campagnes officielles.

Pour conclure, je dirais que les métiers manuels sont aujourd'hui mieux racontés, mais pas encore mieux traités. La revalorisation sera réelle le jour où l'annonce de la jeune fille provoquera les mêmes félicitations que celle de l'ingénieur. Je vous remercie de votre attention et je suis prêt à répondre à vos questions."""),
    dict(
        t="Exercice 2 : Débat",
        ins="Après votre exposé, répondez aux questions de l'examinateur, défendez votre point de vue et nuancez-le si nécessaire.",
        en="After your talk, answer the examiner's questions, defend your view and qualify it where necessary.",
        task="Vous discutez avec l'examinateur des idées de votre exposé. Développez chaque réponse, réagissez aux objections et donnez des exemples.",
        prep=0, speak=15, words=[220, 340],
        ask=[
            "Vous parlez de revalorisation, mais n'est-ce pas d'abord une affaire de salaire ? Le reste n'est-il pas de la littérature ?",
            "Obliger tous les élèves à passer par un atelier, n'est-ce pas leur faire perdre un temps précieux ?",
            "Ne craignez-vous pas que les reconvertis, mieux armés, prennent la place de ceux qui ont appris le métier jeunes ?",
            "Peut-on encore distinguer nettement un métier manuel d'un métier intellectuel ?",
            "Et vous, encourageriez-vous votre propre enfant à quitter la voie générale à quinze ans ?",
        ],
        points=[
            dict(es="Répondre directement à la question, puis développer", en="Answer the question directly, then develop", kw=["oui", "non"]),
            dict(es="Concéder une part de vérité à l'objection", en="Grant what is true in the objection", kw=["vous avez raison", "je vous l'accorde", "je reconnais"]),
            dict(es="Maintenir ou nuancer votre position", en="Maintain or qualify your position", kw=["toutefois", "cependant", "pour autant", "en revanche"]),
            dict(es="Illustrer par un exemple", en="Illustrate with an example", kw=["exemple", "infirmi", "chirurgien"]),
        ],
        model="""Sur le salaire, vous avez raison, du moins en partie : on ne paie pas son loyer avec de la considération. Toutefois, l'argent ne suffit pas. Certains métiers du bâtiment sont assez bien payés et peinent malgré tout à attirer, parce que les familles y voient encore un échec. Les deux leviers doivent donc agir ensemble.

Quant à l'atelier pour tous, je ne crois pas que ce soit du temps perdu. Personne ne demande à un élève de devenir musicien pour justifier ses cours de musique. Apprendre à mesurer, à recommencer, à respecter une matière qui résiste, cela sert aussi à un futur médecin.

Oui, le risque que vous évoquez existe : une personne qui a des économies et un carnet d'adresses s'installe plus facilement. Je ne voudrais pas pour autant dresser les uns contre les autres. On pourrait, par exemple, encourager les reconvertis à former des apprentis, ou aider en priorité les jeunes à reprendre les entreprises dont les patrons partent à la retraite.

La distinction entre la main et la tête me paraît en effet de plus en plus fragile. Un chirurgien travaille de ses mains ; un mécanicien passe une partie de sa journée devant un écran de diagnostic. Si l'on conserve ces mots, c'est surtout par habitude, et peut-être par commodité sociale.

Votre dernière question est la plus difficile, et je vais essayer d'être honnête. Je reconnais que j'aurais un moment d'hésitation, ce qui prouve que je partage les préjugés que je dénonce. Mais si mon enfant avait un vrai désir, je l'encouragerais, à une condition : m'assurer que cette voie lui permette de changer d'avis à vingt ans."""),
]

PAPER1 = dict(theme="Ville, mémoire et voyages", auditiva=[P1_L1, P1_L2], lectura=[P1_R], escritura=P1_W, oral=P1_S)


# ───────────────────────── PAPER 2 ─────────────────────────
P2_L1 = dict(
    t="Exercice 1",
    ins="Vous allez entendre deux fois un extrait de conférence. Lisez d'abord les questions, puis choisissez la bonne réponse.",
    en="You will hear part of a lecture twice. Read the questions first, then choose the right answer.",
    audio=[
        "Vous écoutez un extrait d'une conférence donnée à l'université populaire de Namur, en Belgique. Durée : environ sept minutes.",
        ["Présentatrice", "Nous accueillons ce soir Baptiste Delcourt, sociologue, qui a passé quatre ans de sa vie dans des files d'attente. Volontairement, précise-t-il. Je lui laisse la parole."],
        ["Conférencier", "Merci. Merci à vous d'être venus, et pardon pour ces dix minutes de retard : les organisateurs vous ont dit que c'était un problème technique. En réalité, je leur avais demandé de vous faire patienter. Ne partez pas ! Je voulais simplement que nous ayons, vous et moi, une expérience commune, toute fraîche. Vous avez regardé votre montre, puis votre téléphone, puis vos voisins, dans cet ordre, je l'ai noté. Et au bout de six ou sept minutes, vous avez commencé à parler entre vous. De quoi ? De l'attente. Voilà, le cours est presque fini."],
        ["Conférencier", "Première idée, donc. On décrit l'attente comme un temps vide, un temps entre parenthèses. Je pense que c'est faux. L'attente est un temps plein, saturé même, mais plein d'une seule chose : la question de savoir quand elle va finir. J'ai interrogé des gens dans des gares, des préfectures, des services d'urgence. Quand je leur demandais ensuite d'estimer la durée de leur attente, ils se trompaient, bien sûr. Seulement, ils ne se trompaient pas au hasard. Ceux à qui personne n'avait rien expliqué exagéraient toujours. Ceux à qui l'on avait dit : « Nous avons un cas grave, comptez une heure », restaient très proches de la réalité, et souvent, d'ailleurs, ils n'étaient même pas fâchés."],
        ["Conférencier", "Ce qui nous pèse, ce n'est donc pas tellement la durée. C'est l'incertitude, et derrière l'incertitude, le soupçon. Le soupçon qu'on nous a oubliés. Le soupçon qu'un autre est passé devant. Observez une file : elle supporte admirablement la lenteur, elle ne supporte pas l'injustice. Une dame qui double pour demander « juste un renseignement » provoque plus de colère qu'un guichet fermé. Pourquoi ? Parce que la file est peut-être la dernière institution où le ministre et l'étudiant sont censés avoir exactement le même droit : celui du premier arrivé. On n'y demande ni votre nom, ni vos diplômes, ni vos relations. On vous demande seulement : « C'est vous, le dernier ? » Et, pour une fois, on est presque fier de répondre oui."],
        ["Conférencier", "J'ai dit « censés ». Car vous avez remarqué comme moi que cette égalité s'effrite. Il existe des files prioritaires, des abonnements rapides, des bracelets qui permettent de passer devant tout le monde dans les parcs d'attractions. Comprenons-nous bien : que l'on fasse passer d'abord une femme enceinte ou un blessé, c'est l'honneur d'une société, et je n'ai jamais entendu personne protester. Mais là, il ne s'agit plus de besoin, il s'agit de prix. Et je vais vous raconter une petite scène. Dans un parc, un garçon de huit ans voit une famille le dépasser et demande à son père : « Pourquoi eux ? » Le père répond : « Parce qu'ils ont payé. » Et l'enfant dit : « Mais nous aussi, on a payé. » Je n'ai rien trouvé de mieux dans toute la littérature sociologique."],
        ["Conférencier", "Deuxième idée : l'attente est un pouvoir. Celui qui fait attendre dit, sans ouvrir la bouche, que son temps vaut plus que le vôtre. Les rois le savaient. L'administration l'a su longtemps, même si, je tiens à le dire, les agents que j'ai rencontrés n'y prenaient aucun plaisir : ils étaient deux là où il en aurait fallu cinq, et ils prenaient en pleine figure une colère dont ils n'étaient pas responsables. L'une d'elles m'a dit : « À midi, je mange dos à la fenêtre, pour ne pas voir la file. » Quand on fait attendre les pauvres, il y a rarement un méchant derrière la vitre. Il y a un budget. C'est moins romanesque, et c'est beaucoup plus difficile à combattre."],
        ["Conférencier", "Alors on me dit : tout cela, c'est le monde d'hier. Aujourd'hui, on prend rendez-vous en ligne, la file a disparu ! Non. Elle n'a pas disparu, elle est devenue invisible. J'ai rencontré des personnes qui se connectaient chaque nuit à minuit pour décrocher un créneau. Elles faisaient la queue, exactement comme avant, sauf qu'elles la faisaient seules, dans leur cuisine, et qu'elles étaient persuadées d'être les seules à ne pas y arriver. Dans la vraie file, au moins, on voit les autres. On râle ensemble. On garde la place de quelqu'un. Quelquefois même on s'organise. Je ne regrette pas le froid ni les trottoirs, croyez-moi. Mais je constate qu'en supprimant la file, on a aussi supprimé les témoins."],
        ["Conférencier", "Troisième et dernière idée, et là je m'avance sur un terrain où mes collègues me regardent de travers. Je crois que nous avons aussi désappris à attendre, au bon sens du terme. Attendre une lettre, attendre une saison, attendre qu'une idée mûrisse. J'ai mis quatre ans à écrire un livre que mon éditeur voulait en dix-huit mois, et l'essentiel, je l'ai compris la dernière année. Notez que je ne dis pas : « Soyez patients », c'est ce que disent toujours ceux qui passent devant. La patience n'est une vertu que si on l'a choisie. Imposée, elle s'appelle autrement, elle s'appelle résignation."],
        ["Conférencier", "Je termine. On m'a demandé, dans un ministère, comment supprimer l'attente. J'ai répondu que je ne savais pas, et que ce n'était peut-être pas souhaitable. En revanche, je sais comment la rendre digne : dire la vérité sur la durée, donner la raison, offrir une chaise, et garantir que personne n'achètera votre place. Ça tient sur une demi-page. On m'a remercié très chaleureusement, et on m'a dit qu'on me rappellerait. C'était il y a deux ans. Je dois dire que, professionnellement, je suis aux anges : j'attends."],
    ],
    q=[
        dict(q="Pourquoi la conférence a-t-elle commencé en retard ?", o=["Une panne avait empêché les organisateurs d'ouvrir la salle.", "Le conférencier voulait faire vivre au public son sujet d'étude.", "Le conférencier souhaitait terminer ses observations sur Namur."], a=1),
        dict(q="Selon le conférencier, l'attente est un temps…", o=["entièrement occupé par la pensée de son terme.", "vide, que chacun remplit comme il le peut.", "propice à la rencontre avec des inconnus."], a=0),
        dict(q="Que montrent les estimations des personnes interrogées ?", o=["Plus l'attente est longue, plus l'erreur est importante.", "Personne n'est capable d'évaluer correctement une durée.", "Une attente expliquée est perçue de façon plus juste."], a=2),
        dict(q="Pourquoi la dame qui demande « juste un renseignement » irrite-t-elle autant ?", o=["Elle ralentit une file déjà très lente.", "Elle rompt l'égalité sur laquelle repose la file.", "Elle ment sur la véritable raison de sa présence."], a=1),
        dict(q="Que pense le conférencier des priorités accordées dans les files ?", o=["Elles sont légitimes quand elles répondent à un besoin.", "Elles devraient toutes disparaître au nom de l'égalité.", "Elles sont acceptables si leur prix reste raisonnable."], a=0),
        dict(q="Pourquoi rapporte-t-il les paroles du garçon de huit ans ?", o=["Pour s'amuser de la naïveté des enfants face à l'argent.", "Pour critiquer un père incapable de justifier sa réponse.", "Parce qu'elles résument parfaitement une injustice."], a=2),
        dict(q="Quelle est son attitude envers les agents des administrations ?", o=["Il les disculpe en renvoyant la faute au manque de moyens.", "Il leur reproche de profiter de leur position de pouvoir.", "Il les juge trop résignés devant la colère du public."], a=0),
        dict(q="Pourquoi dit-il que la situation est « moins romanesque » ?", o=["Parce que les usagers ne racontent plus leurs difficultés.", "Parce qu'aucun coupable identifiable ne peut être désigné.", "Parce que les administrations se sont enfin modernisées."], a=1),
        dict(q="Que reproche-t-il surtout à la prise de rendez-vous en ligne ?", o=["D'exclure les personnes qui n'ont pas d'ordinateur.", "D'allonger des délais qui étaient déjà excessifs.", "D'isoler ceux qui attendent et de cacher leur nombre."], a=2),
        dict(q="Que veut-il illustrer en parlant de son livre ?", o=["Certaines choses ne se comprennent qu'avec le temps.", "Les éditeurs ignorent les contraintes de la recherche.", "Un travail bien organisé peut éviter les longs délais."], a=0),
        dict(q="Quelle distinction établit-il à propos de la patience ?", o=["Elle est utile en privé, mais nuisible dans la vie publique.", "Elle n'a de valeur que si elle est librement consentie.", "Elle convient aux créateurs, mais pas aux gens pressés."], a=1),
        dict(q="Sur quel ton le conférencier termine-t-il son récit ?", o=["Avec amertume, parce que son travail n'a servi à rien.", "Avec confiance, car le ministère va suivre ses conseils.", "Avec ironie, car il est victime de ce qu'il a étudié."], a=2),
    ])

P2_L2 = dict(
    t="Exercice 2",
    ins="Vous allez entendre une seule fois deux documents radiophoniques courts. Pour chaque document, répondez aux trois questions.",
    en="You will hear two short radio items once only. For each one, answer the three questions.",
    audio=[
        "Document 1.",
        ["Reporter", "Ici, on n'achète pas, on emprunte : une perceuse, une tente, un appareil à raclette, et même un costume de mariage. La bibliothèque d'objets de Rive-Haute vient de fêter ses cinq ans et, contre toute attente, ce ne sont pas les étudiants sans le sou qui la fréquentent le plus. Ce sont des quadragénaires bien installés, dont les placards débordent. Romane, qui tient le comptoir le samedi, s'en amuse : au début, l'association croyait lutter contre la pauvreté, elle s'est aperçue qu'elle soignait l'encombrement. Tout n'est pas rose pour autant. Les objets reviennent parfois cassés, plus souvent sales, et il a fallu instaurer une caution, ce qui, de l'aveu même des fondateurs, a fait fuir une partie de ceux que l'on voulait aider. La vraie surprise est ailleurs. Pour emprunter une scie, il faut expliquer ce que l'on compte en faire ; alors un bénévole s'en mêle, puis un autre usager, et l'on repart une demi-heure plus tard avec un conseil, un numéro de téléphone, quelquefois un coup de main pour le dimanche. Romane le reconnaît : certains reviennent sans avoir besoin de quoi que ce soit. Au registre, elle ne sait pas dans quelle colonne les inscrire."],
        "Document 2.",
        ["Chroniqueur", "J'ai une confession à vous faire : hier soir, j'ai dit « merci » à mon enceinte connectée. Elle venait de m'annoncer de la neige sur Montréal, ce que ma fenêtre m'apprenait déjà fort bien. Ma fille a éclaté de rire. « Papa, c'est une machine ! » Elle a raison. Mais savez-vous ce qu'elle a fait, elle, trois minutes après ? Elle lui a crié dessus, parce que la chanson n'était pas la bonne. Et là, c'est moi qui n'ai pas ri. Comprenez-moi bien, je ne crains pas de vexer un haut-parleur. Je me demande simplement ce que devient une voix d'enfant qui s'habitue à donner des ordres à quelqu'un, ou à quelque chose, qui répond toujours d'un ton égal, généralement féminin d'ailleurs, et qui ne se fâche jamais. La politesse, au fond, n'est pas un cadeau que l'on fait aux autres ; c'est une gymnastique, et une gymnastique se perd quand on ne la pratique plus. Certains fabricants l'ont compris et proposent un mode qui exige le mot magique. Très peu pour moi : je n'ai pas envie qu'une entreprise élève ma fille à ma place. Alors, à la maison, on a fait plus simple. L'enceinte est dans le placard. Et pour savoir s'il neige, on ouvre les rideaux."],
    ],
    q=[
        dict(q="Document 1. Qu'est-ce qui a surpris les fondateurs ?", o=["Leur public n'est pas celui auquel ils s'attendaient.", "Les objets les plus demandés sont aussi les plus chers.", "Les étudiants empruntent sans jamais rien rapporter."], a=0),
        dict(q="Document 1. Quel effet la caution a-t-elle eu ?", o=["Elle a permis de recruter de nouveaux bénévoles.", "Elle a rendu les emprunteurs beaucoup plus soigneux.", "Elle a contrarié l'objectif social du projet."], a=2),
        dict(q="Document 1. Pourquoi Romane ne sait-elle pas où inscrire certains visiteurs ?", o=["Ils refusent d'expliquer l'usage qu'ils feront des objets.", "Ils viennent en réalité chercher de la compagnie.", "Ils ne remplissent pas les conditions d'inscription."], a=1),
        dict(q="Document 2. Qu'est-ce qui a troublé le chroniqueur ?", o=["Le rire moqueur de sa fille à son égard.", "L'agressivité de sa fille envers l'appareil.", "La mauvaise qualité des réponses obtenues."], a=1),
        dict(q="Document 2. Pour lui, la politesse est avant tout…", o=["une habitude qui exige d'être entretenue.", "une marque d'affection envers nos proches.", "une convention que la technique rend inutile."], a=0),
        dict(q="Document 2. Pourquoi rejette-t-il le mode proposé par les fabricants ?", o=["Il doute que l'appareil reconnaisse toutes les formules.", "Il estime que les enfants le contourneraient facilement.", "Il ne veut pas déléguer un rôle qui revient aux parents."], a=2),
    ])

P2_R = dict(
    t="Exercice unique",
    ins="Lisez l'article, puis répondez aux questions en choisissant la bonne réponse.",
    en="Read the article, then answer the questions by choosing the right answer.",
    texts=[dict(h="Ceux par qui rien n'arrive", b="""On inaugure les ponts ; on n'inaugure jamais leur entretien. Le jour où l'on ouvre un ouvrage à la circulation, il y a un ruban, des ciseaux, un orchestre, et des enfants qu'on a fait venir en car. Vingt ans plus tard, quand une équipe descend sous le tablier pour y remplacer des boulons rongés par la rouille, il n'y a personne, sinon des automobilistes furieux d'avoir perdu un quart d'heure. Cette dissymétrie paraît si naturelle qu'on ne songe pas à s'en étonner. Elle en dit pourtant long sur ce que nous admirons, et sur ce que nous préférons ne pas voir.

Il faut dire que ceux qui entretiennent partent avec un sérieux handicap : lorsque leur travail est bien fait, il ne se passe rien. Le train arrive, l'eau coule, l'ascenseur monte. Leur chef-d'œuvre est un non-événement. Un artiste laisse un tableau, un bâtisseur un immeuble ; eux laissent un mardi ordinaire. Comment remercier quelqu'un pour la catastrophe qui n'a pas eu lieu ? Comment même savoir qu'on la lui doit ? Le jour où quelque chose cède, en revanche, on les découvre d'un coup, et c'est pour leur demander des comptes.

J'ai voulu voir de plus près ces vies consacrées à l'absence d'histoires, et j'ai suivi pendant une semaine Maïmouna, qui dirige l'équipe de nuit d'un réseau de tramway. Je m'attendais, je l'avoue, à de la répétition et à un peu de tristesse. J'ai trouvé des enquêteurs. Maïmouna pose la main sur un moteur et fronce les sourcils. Elle n'a encore rien mesuré ; elle a senti une vibration « un peu bavarde ». Les instruments confirmeront une heure plus tard ce que sa paume avait compris. « Une machine vous prévient presque toujours, m'a-t-elle expliqué. Encore faut-il l'avoir connue en bonne santé. » On ne saurait mieux dire que l'entretien n'est pas le contraire de l'intelligence, mais une intelligence d'un genre particulier, faite de fréquentation.

Or cette fréquentation est précisément ce que nos organisations supportent mal. Elle ne se résume pas dans un tableau. Elle demande que les mêmes personnes restent longtemps auprès des mêmes objets, à l'heure où l'on vante la mobilité ; elle exige des moments où l'on regarde sans rien produire, à l'heure où l'on traque les minutes perdues. Aussi confie-t-on volontiers la tâche à des sous-traitants, que l'on change tous les trois ans et qui, ignorant l'histoire des lieux, remplacent la pièce au lieu de comprendre la panne. J'ai entendu un responsable défendre ce choix, graphiques à l'appui, devant une assemblée conquise ; au fond de la salle, deux mécaniciens proches de la retraite échangeaient un regard que nul n'a jugé utile d'interroger. Sur le papier, l'opération est avantageuse. Elle le demeure aussi longtemps que l'on évite de tourner la page.

Je n'accuse pas pour autant les gestionnaires d'aveuglement. Beaucoup savent parfaitement ce qu'ils font, et c'est bien là le plus inquiétant. Un maire qui consacre un million à refaire des canalisations enterre, au sens propre, son argent : aucun électeur ne le verra. S'il bâtit une médiathèque, il pourra la montrer. Celui qui diffère l'entretien n'est donc pas un sot, c'est un homme qui fait un calcul juste dans un système qui compte mal. Il encaisse aujourd'hui l'économie et lègue la facture à un successeur dont il ignore le nom, et qui, de son côté, héritera du blâme. Pour que ce calcul cesse d'être juste, il ne suffira pas de changer les hommes ; il faudra changer ce que l'on inscrit dans les colonnes.

Le même mécanisme joue, à l'échelle domestique, dans des foyers qui n'ont jamais voté le moindre budget. Qui a pensé à prendre rendez-vous chez le dentiste ? Qui sait que le petit n'a plus de chaussures de sport, que la chaudière doit être révisée avant l'hiver ? Le plus souvent, quelqu'un dont on dira qu'elle est « très organisée », comme s'il s'agissait d'un trait de caractère et non d'un travail. On se dispute dans les couples pour savoir qui fait la vaisselle, laquelle a au moins l'élégance de se voir. On oublie plus facilement celle qui se souvient. Il n'est pas indifférent que l'entretien des choses, comme le soin des personnes, ait été si longtemps confié à des femmes, à des domestiques, à des immigrés : l'invisibilité du travail s'est nourrie de celle des travailleurs, et réciproquement.

Est-ce à dire qu'il faudrait renoncer à l'innovation et faire de la burette d'huile l'emblème de la République ? Certains auteurs, séduits par le sujet, ne sont pas loin de le suggérer, et je ne les suivrai pas jusque-là. Il est des choses qu'il vaut mieux remplacer que prolonger ; entretenir pieusement une chaudière qui empoisonne le quartier n'est pas de la sagesse, c'est de l'entêtement. La célébration de l'entretien peut même servir d'alibi à ceux qui n'ont tout simplement pas les moyens, ou pas l'envie, de changer quoi que ce soit. À trop chanter le raccommodage, on finit par trouver du charme aux trous.

Mais l'opposition elle-même me paraît trompeuse. Interrogez Maïmouna : elle passe son temps à innover. Telle pièce n'étant plus fabriquée, il a fallu la redessiner ; tel défaut revenant chaque automne, elle a fini par comprendre que les feuilles mortes n'y étaient pour rien et que c'était un joint, choisi quinze ans plus tôt par quelqu'un qui n'avait jamais vu la pluie d'ici. Aucune de ces trouvailles n'a fait l'objet d'un communiqué. Elles ont été notées dans un cahier à spirale, à l'usage de l'équipe suivante. Je me suis demandé combien d'inventions de ce genre dormaient ainsi dans des cahiers, et combien disparaissaient chaque fois qu'un atelier fermait.

La langue, qui a parfois plus de mémoire que nous, aurait dû nous mettre sur la voie. Entretenir, c'est d'abord tenir ensemble : le même verbe désigne ce que l'on fait à une route, à une flamme, à une amitié, et jusqu'à la conversation que l'on a avec quelqu'un. Dans tous les cas, il s'agit d'une chose qui se déferait si l'on cessait de s'en occuper, et dont on ne pourra jamais déclarer qu'elle est achevée. Voilà peut-être ce qui nous gêne : l'entretien nous rappelle que rien ne tient tout seul, pas même ce que nous croyions acquis. Bâtir flatte notre goût de l'éternité ; graisser, resserrer, repeindre nous ramène à la condition commune des choses, qui est de s'user, et à la nôtre, qui n'est guère différente.

Que faire ? On a proposé une journée nationale, des médailles, une statue. L'intention est aimable. Je crains qu'elle ne produise que ce que produisent les journées nationales, à savoir un discours et trois cent soixante-quatre jours de tranquillité. Il me semble plus utile de changer un détail dans notre manière de compter. Que l'on oblige, par exemple, quiconque annonce une construction à annoncer dans la même phrase ce que coûtera son entretien pendant cinquante ans, et qui le paiera. Les rubans n'en seraient pas moins jolis. Il s'en couperait peut-être un peu moins, et l'on saurait mieux ce que l'on fête.

La dernière nuit, vers quatre heures, j'ai demandé à Maïmouna s'il lui arrivait de souhaiter que les voyageurs sachent. Elle a réfléchi plus longtemps que je ne l'aurais cru. Puis elle m'a dit que, lorsqu'elle prenait elle-même le tramway, le matin, pour rentrer chez elle, elle regardait les gens s'endormir contre la vitre. « S'ils dorment, c'est qu'ils nous font confiance, même s'ils ne savent pas à qui. » J'ai trouvé la réponse magnifique. Il m'a fallu quelques jours pour me demander si elle n'était pas aussi, pour nous autres, un peu trop confortable.""")],
    q=[
        dict(q="À quoi sert la scène d'inauguration qui ouvre l'article ?", o=["À faire apparaître une différence de traitement que l'on ne remarque plus.", "À déplorer le coût des cérémonies organisées par les pouvoirs publics.", "À rappeler que les ponts d'autrefois étaient construits pour durer."], a=0),
        dict(q="Que signifie l'expression « eux laissent un mardi ordinaire » ?", o=["Les équipes d'entretien travaillent surtout en milieu de semaine.", "Le fruit de leur travail se confond avec le cours normal des choses.", "Leurs tâches sont si monotones que les jours se ressemblent tous."], a=1),
        dict(q="En suivant Maïmouna, l'auteur découvre…", o=["un univers aussi répétitif qu'il l'avait imaginé.", "que l'intuition remplace avantageusement les instruments.", "une activité d'observation qui dément ses préjugés."], a=2),
        dict(q="Que faut-il comprendre par une intelligence « faite de fréquentation » ?", o=["Une connaissance née d'un contact prolongé avec les choses.", "Un savoir qui se transmet dans les échanges entre collègues.", "Une compétence acquise en changeant souvent de poste."], a=0),
        dict(q="Pourquoi l'auteur critique-t-il le recours aux sous-traitants ?", o=["Leurs tarifs dépassent largement ceux des équipes internes.", "Ils manquent des connaissances que seule donne la durée.", "Ils négligent volontairement de signaler les pannes graves."], a=1),
        dict(q="Que sous-entend la phrase « aussi longtemps que l'on évite de tourner la page » ?", o=["Que ces contrats devraient être abandonnés sans délai.", "Que les documents comptables sont souvent falsifiés.", "Que le bénéfice annoncé disparaît dès qu'on regarde plus loin."], a=2),
        dict(q="Comment l'auteur juge-t-il le maire qui diffère les travaux ?", o=["Il agit de manière rationnelle dans un cadre qui l'y incite.", "Il fait preuve d'une ignorance technique impardonnable.", "Il trompe délibérément ses électeurs sur l'état du réseau."], a=0),
        dict(q="Pourquoi l'auteur passe-t-il à la sphère domestique ?", o=["Pour opposer la bonne gestion des familles à celle des villes.", "Pour montrer que la même invisibilité s'y retrouve.", "Pour suggérer que les couples devraient établir un budget."], a=1),
        dict(q="Que reproche-t-il à l'expression « très organisée » ?", o=["De contenir une critique que l'on n'ose pas formuler.", "D'être employée à propos de personnes qui ne le sont pas.", "De présenter comme une qualité naturelle un véritable labeur."], a=2),
        dict(q="Quelle fonction remplit le septième paragraphe ?", o=["Il met en garde contre une version excessive de la thèse défendue.", "Il abandonne la thèse défendue jusque-là au profit de l'innovation.", "Il résume les arguments précédents avant d'aborder les solutions."], a=0),
        dict(q="Que veut dire « on finit par trouver du charme aux trous » ?", o=["On prend plaisir à réparer ce qui pourrait encore servir.", "On en vient à se satisfaire d'une situation dégradée.", "On découvre de la beauté dans les objets les plus simples."], a=1),
        dict(q="Pourquoi l'exemple du joint est-il important ?", o=["Il prouve que les concepteurs font toujours de mauvais choix.", "Il montre l'effet du climat sur les équipements de transport.", "Il établit qu'entretenir conduit aussi à inventer."], a=2),
        dict(q="Que pense l'auteur d'une journée nationale ?", o=["Elle donnerait bonne conscience sans rien changer.", "Elle constituerait une première étape indispensable.", "Elle déplairait aux personnes qu'elle veut honorer."], a=0),
        dict(q="Quel effet attend-il de la mesure qu'il propose ?", o=["Que les constructeurs prennent en charge toutes les réparations.", "Que l'on décide de construire en connaissance de cause.", "Que les cérémonies officielles soient enfin supprimées."], a=1),
        dict(q="Pourquoi la réponse de Maïmouna lui paraît-elle finalement « un peu trop confortable » ?", o=["Elle révèle que Maïmouna ne mesure pas l'importance de son métier.", "Elle laisse penser que les conditions de travail de nuit sont faciles.", "Elle pourrait nous dispenser de reconnaître ce que nous devons à d'autres."], a=2),
    ])

P2_SRC = """**Document 1 : Une année sans notes, et après ?**
(témoignage d'une professeure de mathématiques, magazine pédagogique)

Quand notre collège a décidé de supprimer les notes en sixième et en cinquième, j'ai voté pour, sans enthousiasme. J'enseignais depuis dix-neuf ans, j'avais mis des milliers de « 11 sur 20 », et je soupçonnais mes jeunes collègues de vouloir casser le thermomètre pour faire tomber la fièvre.

La première surprise est venue des élèves. Lorsque je rendais une copie notée, trente paires d'yeux se précipitaient sur le chiffre, puis la feuille disparaissait au fond du sac ; mes commentaires, rédigés le dimanche soir, n'avaient pour ainsi dire pas de lecteurs. Désormais, faute de chiffre, il fallait bien lire. « Vous savez calculer un pourcentage, mais vous ne justifiez pas vos étapes » : voilà une phrase avec laquelle on peut travailler dès le lendemain. Avec un onze, on ne peut que se réjouir ou se désoler.

La deuxième surprise, ce furent les élèves fragiles. J'en ai vu lever la main qui se taisaient depuis des années. L'erreur ne leur coûtait plus rien ; elle devenait une étape, et non une condamnation. Les plus brillants, eux, ont été un peu perdus. L'un d'eux m'a demandé, presque inquiet, à quoi il reconnaîtrait désormais qu'il était le meilleur. Je n'ai pas trouvé que c'était une mauvaise question à se poser à douze ans.

Je ne cacherai pas les difficultés. Remplir des grilles de quarante compétences m'a pris un temps considérable, et la première version, truffée de jargon, était incompréhensible pour les familles. Nous l'avons ramenée à huit critères, écrits en français ordinaire. Quelques parents convertissaient d'ailleurs en cachette nos couleurs en points, ce qui prouve que l'on ne se défait pas en un trimestre d'une habitude vieille de plusieurs générations.

Il reste que le dispositif s'arrête à la porte de la quatrième, où les notes reviennent, parce que l'orientation approche. Mes élèves me l'ont fait remarquer avec une logique implacable : si les notes sont mauvaises pour apprendre, pourquoi les rétablir au moment où cela compte ? Je n'ai pas de réponse satisfaisante. Je sais seulement que je ne reviendrais pas volontiers en arrière. J'ai cessé de classer mes élèves, et je me suis aperçue que je les connaissais mieux. Quant au temps passé à remplir les bilans, je le reprends désormais sur celui que je consacrais à calculer des moyennes au dixième de point, exercice d'une précision admirable dont je n'ai jamais su, au bout du compte, ce qu'il mesurait. Mon seul vrai regret concerne les parents : nous leur avons expliqué la réforme en septembre, en une heure, dans un gymnase glacial. Il aurait fallu les y associer un an plus tôt.

**Document 2 : La note, ce mal-aimé qui nous protège**
(point de vue d'un ancien chef d'établissement, quotidien national)

Il est devenu de bon ton d'accuser la note de tous les maux : elle stresserait, humilierait, découragerait. J'ai dirigé pendant vingt-cinq ans des établissements très différents, et j'ai constaté tout cela. J'ai constaté aussi que l'on confondait le messager et le message. Un élève en difficulté souffre d'abord de ses difficultés ; les lui annoncer en vert pâle plutôt qu'en chiffres ne les fait pas disparaître, mais peut retarder le jour où quelqu'un s'en préoccupe.

La note est imparfaite, nul ne l'ignore. Deux correcteurs n'attribuent pas toujours le même résultat à la même copie, et la moyenne, qui additionne une dictée et un exposé, est une curieuse opération. Elle possède néanmoins une vertu que ses adversaires sous-estiment : tout le monde la comprend. Le père qui n'a pas fait d'études, la mère qui lit mal le français savent ce que veut dire un sept et ce que veut dire un quinze. Remplacez-les par « compétence en cours d'acquisition » et vous aurez réservé le mode d'emploi de l'école à ceux qui le possédaient déjà. Les familles averties, soyez-en sûrs, sauront toujours où en est leur enfant.

J'ajoute que la suppression des notes ne supprime pas la sélection, elle la déplace. Un jour ou l'autre, il faut choisir entre des candidats. Si les résultats ne sont pas chiffrés, on se fiera à la réputation de l'établissement, à la lettre de motivation que les parents auront relue, à l'impression laissée lors d'un entretien. Je ne vois pas ce que la justice y gagnerait. Le concours anonyme a ses cruautés, mais il ne demande pas à quelle adresse vous habitez. J'ai connu un fils de routier qui collectionnait les bons résultats sans que personne, dans son entourage, ait jamais songé pour lui à de longues études ; ce sont ses chiffres, et non nos appréciations bienveillantes, qui ont convaincu ses parents, puis un lycée réputé, puis lui-même. Une phrase aimable se discute, se soupçonne, s'oublie. Un dix-huit, non.

Est-ce à dire qu'il ne faut rien changer ? Loin de là. On note trop, trop tôt, et trop souvent pour faire tenir une classe tranquille. Rien n'oblige à chiffrer les premiers essais, ni à inscrire dans la moyenne l'exercice que l'on vient à peine d'expliquer. On devrait permettre à un élève de repasser une épreuve et ne retenir que le meilleur résultat. Un chiffre accompagné d'un conseil précis, annoncé à l'avance et susceptible d'être amélioré, n'a rien d'une humiliation. C'est une information, et les enfants ont droit à la vérité, pourvu qu'on leur donne en même temps les moyens de la changer."""

P2_W = [
    dict(
        t="Exercice 1 : Synthèse",
        ins="Faites la synthèse des deux documents, en 220 à 240 mots, avec vos propres mots et sans donner votre avis.",
        en="Write a synthesis of the two documents in 220–240 words, in your own words and without giving your opinion.",
        task="Vous êtes stagiaire au service éducation d'une grande ville. Votre responsable, qui doit animer une réunion sur l'évaluation scolaire, vous demande une synthèse des deux documents. Dégagez les idées essentielles, organisez-les selon un plan personnel et présentez-les dans un texte unique et cohérent. N'ajoutez ni information extérieure ni commentaire personnel, et ne recopiez pas de phrases des documents.",
        type="synthèse", reg="neutral", words=[220,240], source=P2_SRC,
        points=[
            dict(es="Présenter le thème et la question commune aux documents", en="Present the theme and the question the documents share", kw=["evaluation", "chiffr"]),
            dict(es="Réunir les critiques que les deux auteurs adressent à l'usage actuel des notes", en="Bring together the criticisms both authors make of marks as used today", kw=["defaut", "abus", "critiqu", "reproch"]),
            dict(es="Confronter les effets sur les élèves en difficulté", en="Compare the effects on struggling pupils", kw=["fragile", "difficulte"]),
            dict(es="Traiter la question de la clarté pour les familles", en="Deal with how clear it is for families", kw=["famille", "parents"]),
            dict(es="Traiter la question de l'orientation et de la sélection", en="Deal with choice of track and selection", kw=["orientation", "selection"]),
        ],
        model="""Supprimer l'évaluation chiffrée aide-t-il les élèves à progresser ? Une enseignante qui en a fait l'expérience au collège et un ancien chef d'établissement en débattent.

Aucun des deux ne défend les pratiques actuelles. Lui déplore des évaluations trop fréquentes, trop précoces et parfois arbitraires ; elle constate que le résultat brut éclipse les remarques destinées à faire avancer l'élève.

Ils s'opposent, en revanche, sur les bénéfices d'une suppression pure et simple. Selon la première, les plus fragiles reprennent confiance dès lors que se tromper n'est plus sanctionné, tandis que l'enseignant affine son regard sur chacun. Le second rétorque qu'adoucir le verdict ne règle pas les difficultés et risque même de différer l'aide nécessaire.

La lisibilité constitue un autre point sensible. Tous deux reconnaissent que le vocabulaire des compétences déroute les parents. Mais ce qui n'est, pour l'une, qu'un défaut corrigeable par une présentation simplifiée, représente pour l'autre une injustice, car seules les familles initiées sauraient déchiffrer ces bilans.

Reste la question de l'orientation, sur laquelle bute le dispositif. L'enseignante admet l'incohérence d'un retour aux chiffres à cette étape ; l'ancien directeur y voit la preuve que toute sélection exige un critère objectif, faute de quoi l'origine sociale pèserait davantage.

Une voie médiane se dessine néanmoins : ne pas sanctionner les apprentissages en cours, multiplier les conseils précis et autoriser les élèves à se rattraper."""),
    dict(
        t="Exercice 2 : Essai argumenté",
        ins="Rédigez une lettre argumentée de 250 à 320 mots, structurée et convaincante.",
        en="Write a structured, convincing letter of 250–320 words.",
        task="Le collège de votre quartier envisage de remplacer les notes par des bilans rédigés dans toutes les classes. En tant que parent d'élève, vous écrivez une lettre ouverte à la principale et au conseil d'administration, qui doit voter le mois prochain. Vous prenez position, vous répondez aux craintes des personnes de l'avis contraire et vous formulez une demande précise. Vous pouvez vous inspirer des documents de l'exercice 1 sans les recopier.",
        type="lettre ouverte", reg="formal", words=[250, 320],
        points=[
            dict(es="Vous adresser aux destinataires et dire pourquoi vous écrivez", en="Address the readers and say why you are writing", kw=["madame la principale"]),
            dict(es="Prendre position sans ambiguïté", en="Take a clear position", kw=["favorable", "oppose", "soutien"]),
            dict(es="Donner des arguments illustrés par l'expérience", en="Give arguments illustrated by experience", kw=["fils", "fille", "enfant"]),
            dict(es="Répondre aux craintes des opposants", en="Answer the fears of those who disagree", kw=["crain", "inquiet"]),
            dict(es="Formuler une demande précise", en="Make a precise request", kw=["demand", "souhait"]),
            dict(es="Prendre congé selon les usages", en="Close the letter in the proper way", kw=["salutations", "consideration"]),
        ],
        model="""Madame la Principale, Mesdames et Messieurs les membres du conseil d'administration,

Vous vous prononcerez bientôt sur le remplacement des notes par des bilans rédigés. Je suis favorable à ce projet, mais je voudrais vous dire à quelles conditions il me semble pouvoir réussir.

Mon fils est en cinquième. L'an dernier, il a rapporté un huit en histoire. Nous avons parlé du huit pendant toute la soirée, de l'histoire pas une seconde. Je ne savais pas s'il avait mal appris, mal lu la question ou mal rédigé ; lui non plus. Un bilan de trois lignes aurait ouvert une conversation là où le chiffre l'avait close.

Je n'ignore pas les craintes que suscite cette réforme. Beaucoup de parents redoutent d'être tenus dans le flou. Ils ont raison de se méfier : un vocabulaire de spécialiste serait pire qu'une mauvaise note, et ce sont les familles les moins à l'aise avec l'écrit qui en paieraient le prix. D'autres s'inquiètent de voir baisser l'exigence. Il me paraît au contraire plus exigeant de s'entendre dire ce que l'on doit reprendre que d'être simplement rangé au-dessous de la moyenne.

C'est pourquoi je vous demande d'assortir votre vote de trois garanties. Que les bilans soient d'abord relus par un groupe de parents, et que toute formule incomprise en soit bannie. Que chaque famille puisse ensuite rencontrer un enseignant deux fois par an, avec un interprète s'il le faut. Qu'une évaluation publique ait lieu, enfin, au bout de deux ans, et que l'on accepte de revenir en arrière si les résultats sont décevants.

Une réforme de l'école ne se décrète pas ; elle s'explique. Je me tiens à votre disposition pour participer à ce travail.

Je vous prie d'agréer, Madame la Principale, Mesdames et Messieurs, l'expression de ma considération distinguée.

Camille Renard"""),
]

P2_CARD = """**Document 1 : Le renard du square**

Il est passé à dix-huit heures trente, en longeant tranquillement le bac à sable. Le temps que les parents sortent leur téléphone, il avait disparu derrière les poubelles. Depuis, on ne parle plus que de lui dans le quartier. Les enfants lui ont donné un prénom, une voisine lui dépose du poulet, un autre voisin réclame que la mairie « fasse quelque chose ». Personne n'a l'air de se demander depuis combien de temps il habite là.

Or les spécialistes de la faune urbaine le répètent : l'animal ne s'est pas égaré. Renards, fouines et faucons ont trouvé dans nos villes de la nourriture, des abris, une température clémente et, bien souvent, moins de pesticides et de fusils qu'à la campagne. Ce n'est pas la nature qui envahit la ville ; c'est la ville qui, en s'étendant et en se verdissant, est devenue un milieu comme un autre. Reste à apprendre les bonnes manières. La première consiste à ne pas nourrir un animal sauvage : celui qui perd sa crainte de l'homme finit généralement mal, et la voisine au poulet, avec toute sa tendresse, lui rend un bien mauvais service. La seconde est de fermer les poubelles. C'est moins poétique qu'un prénom, mais nettement plus efficace.

Pour le reste, il n'y a pas grand-chose à faire, et c'est peut-être cela qui nous déconcerte. Habitués à ce que tout, en ville, ait été voulu, dessiné, autorisé par quelqu'un, nous supportons mal une présence qui n'a rempli aucun formulaire. Un arbre municipal porte un numéro ; le renard n'en a pas. Il va où il veut, il travaille la nuit, il ne nous doit rien. Au bout de quelques semaines, les parents du square ont cessé de le photographier. Les enfants, eux, continuent de le guetter, en silence, ce que personne n'avait jamais obtenu d'eux.

**Document 2 : Cohabiter, dites-vous ?**

Le mot est partout : il faudrait « cohabiter » avec le vivant. J'habite au rez-de-chaussée d'un immeuble dont la cour est très appréciée des rats, et je serais curieux d'inviter quelques amoureux de la biodiversité à y passer une soirée d'été. On remarquera que l'enthousiasme pour les bêtes en ville varie beaucoup selon l'espèce et selon l'étage. Le hérisson a ses défenseurs, l'écureuil ses photographes ; le pigeon et la blatte attendent toujours les leurs.

Je ne réclame pas des rues stériles. Je comprends que les arbres rafraîchissent les places et que les oiseaux ont besoin des insectes que nous écrasons. Mais la cohabitation suppose des règles, des moyens et quelqu'un pour les faire appliquer. Quand un sanglier retourne un jardin en périphérie, ou que des goélands empêchent tout un quartier de dormir, les discours sur l'émerveillement ne suffisent pas, et les habitants qui se plaignent ne sont pas des ennemis de la nature. Ce sont souvent ceux dont les logements sont mal isolés, mal entretenus et proches des dépôts d'ordures. Avant de nous demander d'aimer les animaux, que l'on s'occupe des immeubles. On découvrira peut-être que la question animale, en ville, est d'abord une question sociale.

J'ai participé à une réunion publique sur ce thème. On nous a projeté de très belles images de chauves-souris, puis on nous a invités à installer des nichoirs sur nos balcons. Une femme a levé la main : elle n'avait pas de balcon, mais elle avait des souris dans la chambre de son fils, et elle voulait savoir à quel bureau s'adresser. Un long silence a suivi. L'animateur a promis de se renseigner. Elle attend encore, je crois, et ses souris aussi. Que l'on ne s'étonne pas, après cela, si certains quartiers accueillent avec un sourire crispé les brochures sur la biodiversité."""

P2_S = [
    dict(
        t="Exercice 1 : Exposé",
        ins="À partir des deux documents, préparez un exposé structuré sur le thème proposé, puis présentez-le.",
        en="Using the two documents, prepare a structured talk on the theme, then give it.",
        task="Thème : « Quelle place pour les animaux sauvages dans nos villes ? » Vous présentez une réflexion ordonnée, avec une introduction et une conclusion, en vous servant des documents comme d'une base. Mettez en évidence quelques points importants et ajoutez vos propres idées et exemples : il ne s'agit ni d'un résumé ni d'un compte rendu des textes.",
        prep=60, speak=9, words=[480, 640], card=P2_CARD,
        points=[
            dict(es="Introduire le sujet, poser une problématique et annoncer le plan", en="Introduce the topic, set the central question and announce the plan", kw=["je commencerai", "plan", "dans un premier temps"]),
            dict(es="Expliquer la présence des animaux sauvages en ville", en="Explain why wild animals live in towns", kw=["nourriture", "abri"]),
            dict(es="Montrer les bénéfices et les conflits", en="Show the benefits and the conflicts", kw=["conflit", "benefi", "nuisance"]),
            dict(es="Mettre en lumière la dimension sociale", en="Bring out the social side", kw=["social", "quartiers"]),
            dict(es="Apporter des exemples personnels, hors des documents", en="Bring in examples of your own, not from the documents", kw=["exemple", "montreal", "grand mere"]),
            dict(es="Proposer des solutions et conclure", en="Suggest solutions and conclude", kw=["pour conclure", "en conclusion"]),
        ],
        model="""Bonjour. Le sujet que je vais traiter commence par une scène minuscule : un renard traverse un square, et tout un quartier se divise. Les uns lui donnent un prénom, les autres appellent la mairie. Cette petite histoire pose à mon avis une question beaucoup plus large : la ville est-elle réservée aux humains, et si elle ne l'est pas, qui fixe les règles de la vie commune ? Je commencerai par rappeler pourquoi ces animaux sont là. J'examinerai ensuite les conflits que leur présence provoque. Je terminerai par les conditions d'une coexistence raisonnable.

Première idée : les animaux sauvages ne sont pas en visite. Ils trouvent en ville de la nourriture, des abris et une relative sécurité. Nous avons d'ailleurs tout fait pour les attirer, souvent sans le vouloir : nous plantons des arbres, nous laissons des sacs-poubelle sur le trottoir, nous chauffons nos bâtiments. À Montréal, par exemple, voir une mouffette ou un raton laveur dans une ruelle n'étonne plus personne ; on apprend aux enfants à garder leurs distances, voilà tout. Il s'agit donc moins d'une invasion que d'un voisinage dont nous venons de prendre conscience.

Deuxième idée : ce voisinage a des bénéfices, mais aussi un coût, et ce coût n'est pas réparti équitablement. Les bénéfices sont connus. Les oiseaux et les chauves-souris mangent des insectes, les sols vivants absorbent mieux la pluie, et je suis persuadé qu'un enfant qui a observé un nid ne regarde plus un arbre de la même façon. Les nuisances, elles, se concentrent. L'auteur du second document le montre avec ironie : on s'émerveille plus facilement au cinquième étage qu'au rez-de-chaussée. Je partage en grande partie son analyse. Le conflit n'oppose pas ceux qui aiment la nature à ceux qui la détestent ; il oppose souvent des quartiers bien entretenus à d'autres qui ne le sont pas. J'apporterais toutefois une réserve : améliorer les immeubles est indispensable, mais cela n'empêchera pas un sanglier de franchir une clôture. La dimension sociale n'explique pas tout.

Que faire, alors ? Je vois trois priorités. D'abord, informer, car la plupart des problèmes naissent de bonnes intentions. Ma grand-mère nourrissait les pigeons de sa place par bonté ; elle a mis longtemps à admettre qu'elle ne rendait service ni à eux ni à ses voisins. Ensuite, aménager : des poubelles fermées, des passages pour la petite faune, un éclairage nocturne plus discret. Enfin, arbitrer. Dans certains cas, il faudra déplacer des animaux, voire limiter leur nombre, et il vaut mieux le dire franchement que le faire en cachette. Une cohabitation sans règles n'est pas de la tolérance, c'est de l'abandon.

Pour conclure, je dirais que les animaux sauvages ont leur place en ville, à condition que nous ne les traitions ni comme des peluches ni comme des ennemis. Le renard du square n'a besoin ni de poulet ni d'un prénom. Il a besoin que nous sachions vivre à côté de lui, ce qui, au fond, est exactement ce que nous essayons d'apprendre entre voisins. Je vous remercie."""),
    dict(
        t="Exercice 2 : Débat",
        ins="Après votre exposé, répondez aux questions de l'examinateur, défendez votre point de vue et nuancez-le si nécessaire.",
        en="After your talk, answer the examiner's questions, defend your view and qualify it where necessary.",
        task="Vous discutez avec l'examinateur des idées de votre exposé. Développez chaque réponse, réagissez aux objections et donnez des exemples.",
        prep=0, speak=15, words=[220, 340],
        ask=[
            "Une ville qui manque de logements peut-elle vraiment se permettre de dépenser de l'argent pour des hérissons ?",
            "Vous dites qu'il faut parfois limiter le nombre d'animaux. Qui devrait en décider, et selon quels critères ?",
            "Pourquoi protégeons-nous l'écureuil et non le rat ? N'est-ce pas une simple question d'esthétique ?",
            "Faut-il sanctionner les personnes qui nourrissent les animaux sauvages ?",
            "Notre intérêt pour la nature en ville n'est-il pas une façon d'oublier ce que nous détruisons ailleurs ?",
        ],
        points=[
            dict(es="Répondre directement à la question, puis développer", en="Answer the question directly, then develop", kw=["oui", "non"]),
            dict(es="Concéder une part de vérité à l'objection", en="Grant what is true in the objection", kw=["je vous l'accorde", "vous avez raison", "je reconnais"]),
            dict(es="Maintenir ou nuancer votre position", en="Maintain or qualify your position", kw=["toutefois", "cependant", "pour autant", "en revanche"]),
            dict(es="Illustrer par un exemple", en="Illustrate with an example", kw=["exemple", "imagin"]),
        ],
        model="""Présentée ainsi, l'alternative paraît évidente : le logement d'abord. Mais je ne crois pas qu'il faille choisir. Planter une haie ou percer un passage sous une clôture coûte peu, surtout si l'on y pense au moment de construire. Un quartier neuf peut accueillir à la fois des familles et des oiseaux.

Quant à la limitation des animaux, la décision devrait revenir aux élus, parce qu'ils rendent des comptes, mais après l'avis d'écologues et de vétérinaires indépendants. Le critère ne peut pas être la seule gêne. Il faudrait un danger réel, pour la santé ou pour d'autres espèces, et la preuve que les solutions plus douces ont échoué.

Vous avez raison, l'apparence joue un rôle énorme. L'écureuil a une belle queue, le rat a mauvaise réputation. Toutefois, il existe aussi une raison sanitaire que l'on ne peut pas balayer d'un revers de main. Je dirais que l'esthétique décide de notre sympathie, mais qu'elle ne devrait pas décider de nos politiques.

Sanctionner ? Oui, mais en dernier recours. Imaginez une personne âgée et seule pour qui nourrir des chats ou des pigeons est l'unique rendez-vous de la journée. Lui envoyer une amende sans lui parler serait à la fois cruel et inefficace. Commençons par la rencontrer.

Votre dernière question me touche, car je reconnais que ce risque existe. On peut s'attendrir devant un nid et fermer les yeux sur une forêt rasée à l'autre bout du monde. Pour autant, je préfère y voir un point de départ. On défend rarement ce que l'on n'a jamais regardé."""),
]

PAPER2 = dict(theme="Temps, école et vivant", auditiva=[P2_L1, P2_L2], lectura=[P2_R], escritura=P2_W, oral=P2_S)

EXAMS = [PAPER1, PAPER2]
