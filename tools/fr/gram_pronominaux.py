"""Grammar hub: pronominal verbs. One line per item: verb | English | level | use (construction, agreement in the passé composé, traps) | example | its English [| Québec note]; «## » opens a type."""


def _items(text):
    out, typ = [], ""
    for ln in text.strip().splitlines():
        ln = ln.strip()
        if not ln:
            continue
        if ln.startswith("## "):
            typ = ln[3:]
            continue
        p = [x.strip() for x in ln.split("|")]
        assert len(p) in (6, 7), ln
        d = dict(w=p[0], en=p[1], type=typ, lvl=p[2], use=p[3], ex=p[4], exEn=p[5])
        if len(p) == 7:
            d["latam"] = p[6]
        out.append(d)
    order = "A1 A2 B1 B2 C1 C2".split()
    return sorted(out, key=lambda d: order.index(d["lvl"]))


GUIDE = {
    "what": "A pronominal verb carries an extra pronoun that matches its subject: je me lève, tu te lèves, elle se lève. Sometimes the action comes back to the person who does it, sometimes two people do it to each other, and sometimes the pronoun simply belongs to the verb. In the passé composé, all of them take être, and the past participle often agrees.",
    "rules": [
        dict(t="The pronoun matches the subject", d="«Me, te, se, nous, vous, se»: the pronoun changes with the person, even in the infinitive («je vais me lever»). It is there because the subject is also the one affected, and French wants both roles spoken aloud. Before a vowel or a silent h, «me, te, se» become «m', t', s'», as French avoids two vowels in a row.", ex="Je me lève tôt, mais vous vous levez tard.", exEn="I get up early, but you get up late."),
        dict(t="Four families", d="Reflexive: the action returns to the subject («elle se lave»). Reciprocal: people do it to each other («ils s'écrivent»). Passive in meaning: a thing is the subject («ça se vend bien»). Purely pronominal: the pronoun has no separate meaning («se souvenir»). Knowing the family tells you how to translate, and later whether the participle agrees.", ex="Ils se parlent tous les jours. Ce plat se mange froid.", exEn="They talk to each other every day. This dish is eaten cold."),
        dict(t="Être in the passé composé", d="Every pronominal verb takes «être», even when the plain verb takes «avoir»: «j'ai lavé la voiture», but «je me suis lavé». With «être», the sentence is felt as describing the subject, and here the subject is precisely the one the action touches. There are no exceptions, which makes this the easiest rule of all.", ex="Nous nous sommes promenés hier.", exEn="We went for a walk yesterday."),
        dict(t="When the participle agrees", d="The participle agrees when the pronoun is the direct object, that is, when it answers 'whom?': «elle s'est lavée» (she washed whom? herself). As the pronoun stands before the verb, you already know its gender and number, so the participle can show them. In practice, this covers most everyday pronominal verbs.", ex="Elles se sont levées à sept heures.", exEn="They got up at seven o'clock."),
        dict(t="When it doesn't agree: another object", d="If a direct object follows the verb, the pronoun becomes indirect ('to herself'), and agreement disappears: «elle s'est lavé les mains». What she washed is her hands, and they come after the verb, too late to affect the participle. If that object moves in front, it takes over the agreement: «les mains qu'elle s'est lavées».", ex="Elle s'est lavé les mains.", exEn="She washed her hands."),
        dict(t="When it doesn't agree: to each other", d="Some verbs take «à»: parler à, téléphoner à, écrire à, plaire à. Their pronoun means 'to each other', an indirect object, so there is no agreement: «elles se sont parlé». Test it by putting the person back: «parler à quelqu'un» means no agreement; «voir quelqu'un» means agreement, as in «elles se sont vues».", ex="Elles se sont vues, puis elles se sont téléphoné.", exEn="They saw each other, then they phoned each other."),
        dict(t="Purely pronominal verbs agree", d="With «se souvenir», «s'enfuir» or «se moquer», the pronoun can't be analysed: nobody 'souvient' anybody. French treats it as part of the verb and simply makes the participle agree with the subject. The same goes for verbs with a passive meaning. The well-known exception is «se rendre compte», which never agrees, since «compte» is already the object.", ex="Elle s'est souvenue de tout. Elle s'est rendu compte de son erreur.", exEn="She remembered everything. She realised her mistake."),
        dict(t="Where the pronoun goes", d="It stands right before the verb, or before the auxiliary: «je me lève», «je me suis levé». With an infinitive, it stays next to the infinitive it belongs to: «je dois me lever». Object pronouns are weak words in French: they can't stand alone, so they lean on the verb they go with.", ex="On va s'asseoir au soleil.", exEn="We're going to sit in the sun."),
        dict(t="Negative and questions", d="«Ne» comes before the pronoun and «pas» after the conjugated verb: «je ne me lève pas», «je ne me suis pas levé». The pronoun and the verb form a block that the negative wraps around. In a formal question, only the subject moves behind the verb, and the pronoun stays in front: «vous vous levez» gives «vous levez-vous ?».", ex="Je ne me suis pas réveillé ce matin.", exEn="I didn't wake up this morning."),
        dict(t="Giving orders", d="In a positive command the pronoun goes after the verb with a hyphen, and «te» becomes «toi»: «lève-toi !». The end of the group is the stressed place in French, and the weak «te» can't carry that stress. In the negative, the pronoun goes back in front in its usual form: «ne te lève pas !».", ex="Dépêche-toi ! Ne t'inquiète pas !", exEn="Hurry up! Don't worry!"),
        dict(t="Body parts take the article", d="Say «je me brosse les dents», not «mes dents». The pronoun already tells us whose teeth they are, so the possessive would say it twice. English has no such pronoun and needs 'my'. The habit covers washing, brushing, cutting, breaking and burning any part of the body.", ex="Il s'est cassé le bras au ski.", exEn="He broke his arm skiing."),
    ],
    "mistakes": [
        dict(wrong="Je lève à sept heures.", right="Je me lève à sept heures.", why="Without the pronoun, «lever» means 'to lift' and needs an object."),
        dict(wrong="Je m'ai levé tard.", right="Je me suis levé tard.", why="All pronominal verbs take «être», never «avoir»."),
        dict(wrong="Elle s'est lavée les mains.", right="Elle s'est lavé les mains.", why="The direct object, «les mains», follows the verb, so there is no agreement."),
        dict(wrong="Elles se sont parlées.", right="Elles se sont parlé.", why="«Parler à quelqu'un»: the pronoun is indirect, so there is no agreement."),
        dict(wrong="Je me brosse mes dents.", right="Je me brosse les dents.", why="The pronoun already shows whose teeth they are."),
        dict(wrong="Nous allons se promener.", right="Nous allons nous promener.", why="The pronoun matches the subject even before an infinitive."),
        dict(wrong="Assieds-te !", right="Assieds-toi !", why="After a positive command, «te» becomes «toi»."),
        dict(wrong="Je me souviens mon grand-père.", right="Je me souviens de mon grand-père.", why="«Se souvenir» needs «de»; «se rappeler» takes no preposition."),
    ],
}

ITEMS = _items("""
## daily routine
se lever|to get up|A1|The stem changes: je me lève, nous nous levons. Agreement: elle s'est levée.|Je me lève à six heures et demie.|I get up at half past six.
se réveiller|to wake up|A1|Waking, not getting out of bed. Réveiller without se is to wake someone else. Agreement: elle s'est réveillée.|Il se réveille toujours avant moi.|He always wakes up before me.
se coucher|to go to bed|A1|Also used for the sun. It doesn't mean 'to fall asleep'. Agreement: elles se sont couchées.|Les enfants se couchent à huit heures.|The children go to bed at eight.
s'habiller|to get dressed|A1|Also 'to dress up' when the occasion is smart. Agreement: elle s'est habillée.|Tu t'habilles et on part !|Get dressed and we're off!
se laver|to wash (oneself)|A1|Agreement when alone (elle s'est lavée), none with a part of the body after it (elle s'est lavé les cheveux).|Lave-toi les mains avant de manger.|Wash your hands before eating.
se doucher|to have a shower|A1|Prendre une douche is just as common. Agreement: elle s'est douchée.|Je me douche le soir.|I shower in the evening.
se brosser|to brush (one's teeth, hair)|A1|With the article: les dents. No agreement then: elle s'est brossé les dents.|Brosse-toi les dents !|Brush your teeth!
se préparer|to get ready|A1|Se préparer à + noun or infinitive is 'to prepare for'. Agreement: elles se sont préparées.|Elle se prépare pour la fête.|She's getting ready for the party.
s'endormir|to fall asleep|A2|Conjugated like dormir: je m'endors. Agreement: elle s'est endormie.|Je me suis endormi devant la télé.|I fell asleep in front of the TV.
se reposer|to rest|A2|Not 'to repose' in a grand sense, just to rest. Agreement: elle s'est reposée.|Repose-toi un peu, tu as l'air fatigué.|Get some rest, you look tired.
se déshabiller|to get undressed|A2|At the doctor's you hear déshabillez-vous. Agreement: elle s'est déshabillée.|Il se déshabille dans le noir.|He gets undressed in the dark.
se changer|to change clothes|A2|Se changer alone is about clothes; 'to change' in general is changer. Agreement: elle s'est changée.|Je me change et j'arrive.|I'll get changed and I'll be there.
se recoucher|to go back to bed|A2|Formed with re-, 'again'. Agreement: elle s'est recouchée.|Il est cinq heures, recouche-toi !|It's five o'clock, go back to bed!
## body & health
se coiffer|to do one's hair|A2|Doing it yourself. For the hairdresser's, say se faire couper les cheveux. Agreement: elle s'est coiffée.|Elle se coiffe devant le miroir.|She's doing her hair in front of the mirror.
se raser|to shave|A2|Agreement: ils se sont rasés, but elle s'est rasé les jambes, since the object follows.|Mon père se rase tous les matins.|My father shaves every morning.
se maquiller|to put on make-up|A2|Agreement: elle s'est maquillée, but elle s'est maquillé les yeux.|Elle se maquille rarement.|She rarely wears make-up.
se peigner|to comb one's hair|A2|The more old-fashioned partner of se coiffer. Agreement: elle s'est peignée.|Peigne-toi avant la photo.|Comb your hair before the photo.
se sécher|to dry oneself|A2|The accent changes: je me sèche. Agreement: elle s'est séchée, but elle s'est séché les cheveux.|Sèche-toi vite, il fait froid.|Dry yourself quickly, it's cold.
se blesser|to hurt oneself, to get injured|A2|For a wound or an injury, not for feelings alone. Agreement: elle s'est blessée.|Il s'est blessé en jouant au rugby.|He got injured playing rugby.
se casser|to break (a bone); to break|A2|With the article for the body: se casser la jambe, no agreement. Slang se casser means 'to clear off'.|Elle s'est cassé le poignet.|She broke her wrist.
se brûler|to burn oneself|A2|Agreement: elle s'est brûlée, but elle s'est brûlé la langue.|Attention, tu vas te brûler !|Careful, you'll burn yourself!
se couper|to cut oneself|A2|Agreement: elle s'est coupée, but elle s'est coupé le doigt.|Je me suis coupé avec le couteau à pain.|I cut myself with the bread knife.
se faire mal|to hurt oneself|A2|Mal never changes and fait doesn't agree: elle s'est fait mal.|Tu t'es fait mal ?|Did you hurt yourself?
se sentir|to feel|B1|Followed by an adjective or bien, mal. Agreement: elle s'est sentie seule. Sentir without se is 'to smell'.|Je me sens mieux aujourd'hui.|I feel better today.
se soigner|to look after one's health, to treat oneself|B1|Taking medicine or seeing a doctor. Agreement: elle s'est soignée.|Il tousse, mais il refuse de se soigner.|He's coughing, but he refuses to get treatment.
se remettre (de)|to recover (from), to get over|B1|For an illness or a shock. Se remettre à means 'to start again'. Agreement: elle s'est remise.|Elle se remet doucement de son opération.|She's slowly recovering from her operation.
s'évanouir|to faint|B1|Regular -ir verb: je m'évanouis. It exists only with se. Agreement: elle s'est évanouie.|Il s'est évanoui à cause de la chaleur.|He fainted because of the heat.
## movement & position
s'asseoir|to sit down|A1|Irregular: je m'assieds or je m'assois. The state is être assis. Agreement: elle s'est assise.|Asseyez-vous, je vous en prie.|Please sit down.
se promener|to go for a walk|A1|Je me promène, with an accent. Agreement: elles se sont promenées.|On se promène au bord du canal.|We're walking along the canal.
s'arrêter|to stop|A1|S'arrêter de + infinitive is possible, but arrêter de is more common. Agreement: elle s'est arrêtée.|Le bus s'arrête devant la mairie.|The bus stops in front of the town hall.
se dépêcher|to hurry|A1|Se dépêcher de + infinitive. Agreement: elle s'est dépêchée.|Dépêche-toi, le film commence !|Hurry up, the film's starting!
se trouver|to be (located)|A2|A more careful être for places. Agreement: elle s'est trouvée seule.|Le musée se trouve près du port.|The museum is near the harbour.
s'approcher (de)|to come closer (to)|A2|Needs de: s'approcher du feu. Agreement: elle s'est approchée.|Ne t'approche pas du bord !|Don't go near the edge!
s'éloigner (de)|to move away (from)|B1|The opposite of s'approcher. Agreement: elle s'est éloignée.|Le bateau s'éloigne de la côte.|The boat is moving away from the coast.
se déplacer|to get around, to travel|B1|For daily travel or moving with effort. Agreement: elle s'est déplacée.|Elle se déplace à vélo.|She gets around by bike.
se retourner|to turn round|B1|Turning to look back, or turning over in bed. Agreement: elle s'est retournée.|Elle s'est retournée pour me dire au revoir.|She turned round to say goodbye to me.
s'installer|to settle in, to make oneself comfortable|B1|A chair, a flat or a new town. Agreement: ils se sont installés.|Ils se sont installés à Rennes.|They've settled in Rennes.
se rendre (à)|to go (to)|B1|A formal aller, for news and official texts. Agreement: elle s'est rendue à Lyon.|Pour vous rendre à la gare, prenez le tram.|To get to the station, take the tram.
se baisser|to bend down|B1|For the body; prices and sounds use baisser without se. Agreement: elle s'est baissée.|Il s'est baissé pour ramasser une pièce.|He bent down to pick up a coin.
s'allonger|to lie down|B1|On a bed, on the grass. Also 'to get longer', for days. Agreement: elle s'est allongée.|Allongez-vous, je vais vous examiner.|Lie down, I'm going to examine you.
se cacher|to hide|A2|Without se, cacher needs an object. Agreement: elle s'est cachée.|Le chat se cache sous le canapé.|The cat is hiding under the sofa.
se réfugier|to take shelter|B2|From rain or danger. Agreement: ils se sont réfugiés.|Nous nous sommes réfugiés sous un arbre.|We took shelter under a tree.
## emotions & reactions
s'amuser|to have fun|A1|'I had fun' is je me suis amusé, never j'ai eu du fun in France. Agreement: elles se sont amusées.|On s'est bien amusés hier soir.|We had a great time last night.|Informal Québec French says «avoir du fun» as well.
s'ennuyer|to be bored|A2|Je m'ennuie, with an i. S'ennuyer de quelqu'un is 'to miss someone'. Agreement: elle s'est ennuyée.|Il s'ennuie pendant les vacances.|He gets bored in the holidays.|In Québec «je m'ennuie de toi» is the everyday 'I miss you'; France usually says «tu me manques».
s'inquiéter (de, pour)|to worry|A2|Je m'inquiète: the accent changes. Ne t'inquiète pas is an everyday phrase. Agreement: elle s'est inquiétée.|Ne t'inquiète pas, tout ira bien.|Don't worry, everything will be fine.
s'énerver|to get annoyed|A2|A false friend: it isn't 'to be nervous'. Agreement: elle s'est énervée.|Il s'énerve dans les embouteillages.|He gets annoyed in traffic jams.
se fâcher|to get angry, to fall out|B1|Se fâcher contre someone is anger; se fâcher avec is falling out. Agreement: elle s'est fâchée.|Elle s'est fâchée avec son voisin.|She fell out with her neighbour.
se calmer|to calm down|A2|To people or storms. Calme-toi can sound sharp. Agreement: elle s'est calmée.|Calme-toi et raconte-moi tout.|Calm down and tell me everything.
se plaindre (de)|to complain (about)|B1|Je me plains, nous nous plaignons. Agreement: elle s'est plainte.|Les clients se plaignent du bruit.|The customers are complaining about the noise.
s'étonner (de)|to be surprised (at)|B2|S'étonner que takes the subjunctive, as a reaction. Agreement: elle s'est étonnée.|Je m'étonne de ton silence.|I'm surprised at your silence.
s'excuser (de)|to apologise (for)|A2|Je m'excuse is common; excusez-moi is more polite, as you ask rather than decide. Agreement: elle s'est excusée.|Il s'est excusé de son retard.|He apologised for being late.
se réjouir (de)|to be delighted (about)|B2|Formal or warm letters. Se réjouir que takes the subjunctive. Agreement: elle s'est réjouie.|Nous nous réjouissons de vous accueillir.|We are delighted to welcome you.
se vexer|to take offence|B1|Hurt pride, less strong than anger. Agreement: elle s'est vexée.|Ne te vexe pas, je plaisantais.|Don't take offence, I was joking.
s'attacher (à)|to grow fond (of)|B2|For people, animals and places. Agreement: elle s'est attachée à lui.|On s'attache vite à ce petit village.|You soon grow fond of this little village.
se décourager|to lose heart|B1|Agreement: elle s'est découragée.|Ne te décourage pas, tu progresses !|Don't lose heart, you're making progress!
se détendre|to relax|B1|For body and mind. Se relaxer exists but is less common. Agreement: elle s'est détendue.|Je me détends en jardinant.|I relax by gardening.
se passionner (pour)|to have a passion (for)|B2|Always with pour. Agreement: elle s'est passionnée.|Mon frère se passionne pour les étoiles.|My brother has a passion for the stars.
se faire du souci|to worry|B1|Fait doesn't agree, as du souci is the object: elle s'est fait du souci.|Ma mère se fait du souci pour rien.|My mother worries about nothing.
## each other
se voir|to see each other|A2|Voir quelqu'un, so agreement: elles se sont vues.|On se voit samedi ?|Shall we see each other on Saturday?
se parler|to talk to each other|A2|Parler à, so no agreement: elles se sont parlé.|Ils ne se parlent plus depuis des mois.|They haven't spoken to each other for months.
se téléphoner|to phone each other|A2|Téléphoner à, so no agreement: ils se sont téléphoné.|On se téléphone demain matin.|We'll phone each other tomorrow morning.
s'écrire|to write to each other|A2|No agreement for people (elles se sont écrit). For spelling: comment ça s'écrit ?|Nous nous écrivons depuis dix ans.|We've been writing to each other for ten years.
se rencontrer|to meet|A2|A first meeting or by chance; for a planned one, se retrouver. Agreement: elles se sont rencontrées.|Mes parents se sont rencontrés dans un train.|My parents met on a train.
se retrouver|to meet up|A2|Friends who arranged it. Also 'to end up'. Agreement: elles se sont retrouvées.|On se retrouve devant le théâtre à vingt heures.|We're meeting in front of the theatre at eight.
s'embrasser|to kiss|A2|A kiss, not an embrace, in spite of its look. Agreement: ils se sont embrassés.|Ils se sont embrassés sur le quai.|They kissed on the platform.
s'aimer|to love each other|A2|Agreement: ils se sont aimés.|Ils s'aiment depuis le lycée.|They've loved each other since secondary school.
se disputer (avec)|to argue (with)|A2|A quarrel, not a debate. Agreement: elles se sont disputées.|Les deux sœurs se disputent pour la télécommande.|The two sisters are arguing over the remote control.
s'entendre (avec)|to get on (with)|B1|Bien or mal usually follows. Agreement: elles se sont bien entendues.|Je m'entends bien avec mes collègues.|I get on well with my colleagues.
se connaître|to know each other|A2|Agreement: elles se sont connues à Metz means that is where they met.|Vous vous connaissez ?|Do you know each other?
s'aider|to help each other|B1|Aider quelqu'un, so agreement: elles se sont aidées. S'aider de is 'to use'.|Dans l'immeuble, on s'aide beaucoup.|In our building, we help each other a lot.
se quitter|to part, to split up|B1|Agreement: ils se sont quittés.|Ils se sont quittés bons amis.|They parted as good friends.
se marier (avec)|to get married (to)|A2|Épouser quelqu'un has no pronoun and no avec. Agreement: elle s'est mariée.|Ils se marient en juin.|They're getting married in June.
se séparer (de)|to separate, to part with|B1|Couples, groups, or things you give up. Agreement: ils se sont séparés.|Elle ne se sépare jamais de son carnet.|She's never without her notebook.
se réconcilier|to make up|B1|Agreement: elles se sont réconciliées.|Ils se disputent, puis ils se réconcilient.|They argue, then they make up.
se succéder|to follow one another|B2|Succéder à, so no agreement: les années se sont succédé. A favourite trap in dictations.|Les orages se succèdent depuis lundi.|There's been one storm after another since Monday.
se ressembler|to look alike|B1|Ressembler à, so no agreement: elles se sont ressemblé.|Les deux frères se ressemblent beaucoup.|The two brothers look very much alike.
## change of state
se terminer|to end|A2|For an event or a story. Agreement: la fête s'est terminée tard.|Le cours se termine à midi.|The class ends at noon.
s'améliorer|to improve|B1|To get better, for weather or skills. Agreement: elle s'est améliorée.|Ton accent s'améliore.|Your accent is improving.
se développer|to develop|B1|Agreement: la ville s'est développée.|Le tourisme se développe dans la région.|Tourism is developing in the area.
s'aggraver|to get worse|B2|For a problem or an illness. Agreement: la situation s'est aggravée.|La sécheresse s'aggrave chaque été.|The drought gets worse every summer.
se transformer (en)|to turn (into)|B1|Agreement: elle s'est transformée.|Le jardin s'est transformé en lac.|The garden turned into a lake.
s'habituer (à)|to get used (to)|B1|The result is être habitué à. Agreement: elle s'est habituée.|Je m'habitue au froid.|I'm getting used to the cold.
s'adapter (à)|to adapt (to)|B1|Agreement: elle s'est adaptée.|Les plantes s'adaptent au climat.|Plants adapt to the climate.
se perdre|to get lost|A2|People, or habits that disappear. Agreement: elle s'est perdue.|Nous nous sommes perdus dans la vieille ville.|We got lost in the old town.
s'enrichir|to get rich, to be enriched|B2|Money or experience. Agreement: elle s'est enrichie.|Une langue s'enrichit de mots nouveaux.|A language is enriched by new words.
s'effondrer|to collapse|B2|A building, prices, or a person in tears. Agreement: elle s'est effondrée.|Le toit s'est effondré sous la neige.|The roof collapsed under the snow.
s'éteindre|to go out (light, fire)|B1|Also a gentle word for dying. Agreement: la lampe s'est éteinte.|La lumière s'éteint toute seule.|The light goes out by itself.
## meaning change
s'appeler|to be called|A1|Two l's in je m'appelle, one in nous nous appelons. S'appeler also means 'to phone each other'.|Comment s'appelle ta sœur ?|What's your sister called?
se passer|to happen|A2|Usually with ce or ça. Se passer de is 'to do without'. Agreement: la soirée s'est bien passée.|Qu'est-ce qui se passe ?|What's happening?
s'occuper (de)|to take care (of)|A2|Occuper is 'to occupy'. Agreement: elle s'est occupée de tout.|Je m'occupe du dessert.|I'll take care of the dessert.
se servir (de)|to use; to help oneself|B1|With de, 'to use'; alone at table, 'to help yourself'. Agreement: elle s'est servie.|Servez-vous, il y en a pour tout le monde !|Help yourselves, there's enough for everyone!
se mettre (à)|to start (doing)|B1|Before an infinitive; en colère and à table are fixed phrases. Agreement: elle s'est mise à rire.|Il s'est mis à pleuvoir.|It started to rain.
se tromper (de)|to be wrong, to make a mistake|A2|Tromper is 'to deceive'. Se tromper de + noun is 'to get the wrong ...'. Agreement: elle s'est trompée.|Je me suis trompé de numéro.|I got the wrong number.
se demander|to wonder|B1|'To ask oneself', so indirect: no agreement, elle s'est demandé pourquoi.|Je me demande où il est passé.|I wonder where he's got to.
se rappeler|to remember|B1|In careful French it takes a direct object, without de. Agreement only if the object comes first.|Je me rappelle son prénom.|I remember his first name.
se rendre compte (de, que)|to realise|B1|Never agrees: elles se sont rendu compte. Not the same as réaliser in its first sense, 'to carry out'.|Elle s'est rendu compte qu'elle avait oublié ses clés.|She realised she had forgotten her keys.
s'agir de|to be about, to be a matter of|B1|Only with il: il s'agit de. Never say ce livre s'agit de.|Dans ce film, il s'agit d'une famille russe.|This film is about a Russian family.
s'attendre (à)|to expect|B2|Attendre is 'to wait for'. S'attendre à ce que takes the subjunctive. Agreement: elle s'est attendue au pire.|Je ne m'attendais pas à cette réponse.|I wasn't expecting that answer.
se douter (de)|to suspect, to have an idea|B2|The near opposite of douter, 'to doubt'. Agreement: elle s'est doutée de quelque chose.|Je me doutais bien qu'il viendrait.|I had a feeling he would come.
se débrouiller|to manage, to get by|B1|Very French: finding a way with what you have. Agreement: elle s'est débrouillée.|Je me débrouille en italien.|I get by in Italian.
s'en aller|to leave, to go away|A2|En stays with the verb: je m'en vais, va-t'en ! Formal past: elle s'en est allée; people often say elle est partie.|Il est tard, je m'en vais.|It's late, I'm off.
se tenir|to stand; to hold (oneself)|B2|Posture, behaviour, or an event that takes place. Agreement: elle s'est tenue droite.|Tiens-toi droit !|Stand up straight!
s'y connaître (en)|to know a lot (about)|B2|Y never leaves the verb. For practical knowledge. Agreement is rarely seen, as the past is rare.|Demande à Hugo, il s'y connaît en vélos.|Ask Hugo, he knows a lot about bikes.
s'en sortir|to pull through, to cope|B2|En stays with the verb. Agreement: elle s'en est sortie.|Avec un peu d'aide, elle s'en sortira.|With a little help, she'll pull through.
se taire|to be quiet, to stop talking|B1|Irregular: je me tais, tais-toi ! The command is blunt. Agreement: elle s'est tue.|Tout le monde s'est tu quand elle est entrée.|Everyone fell silent when she came in.
## always pronominal
se souvenir (de)|to remember|B1|Conjugated like venir, always with de. Agreement: elle s'est souvenue.|Tu te souviens de notre premier voyage ?|Do you remember our first trip?
se moquer (de)|to make fun (of); not to care (about)|B1|The second meaning, je m'en moque, is mild and usable anywhere. Agreement: elle s'est moquée.|Ne te moque pas de lui !|Don't make fun of him!
se méfier (de)|to be wary (of)|B2|The opposite of faire confiance. Agreement: elle s'est méfiée.|Méfie-toi des offres trop belles.|Be wary of offers that look too good.
s'enfuir|to run away|B1|Conjugated like fuir. Agreement: elle s'est enfuie.|Le voleur s'est enfui par la fenêtre.|The thief escaped through the window.
s'envoler|to fly away, to take off|B1|Birds, planes, prices. Agreement: elle s'est envolée.|Mon chapeau s'est envolé !|My hat has blown away!
s'écrier|to exclaim|B2|Mostly in stories, after direct speech with inversion. Agreement: elle s'est écriée.|« Enfin ! » s'est écriée ma tante.|'At last!' my aunt exclaimed.
s'efforcer (de)|to strive (to)|B2|More formal than essayer. Always de + infinitive. Agreement: elle s'est efforcée.|Il s'efforce de rester calme.|He's striving to stay calm.
s'absenter|to go away for a while|B2|Leaving a place for a short time. Agreement: elle s'est absentée.|Je m'absente cinq minutes.|I'll be away for five minutes.
s'abstenir (de)|to refrain (from), to abstain|C1|Conjugated like tenir. Also for not voting. Agreement: elle s'est abstenue.|Il s'est abstenu de tout commentaire.|He refrained from any comment.
s'emparer (de)|to seize, to take hold (of)|C1|Power, objects, feelings. Agreement: elle s'est emparée du micro.|La panique s'est emparée de la foule.|Panic took hold of the crowd.
s'évader|to escape|B2|From prison, or from daily life. Agreement: elle s'est évadée.|Lire, c'est s'évader sans bouger.|Reading is escaping without moving.
## passive meaning
se vendre|to sell, to be sold|B1|A thing is the subject and nobody is named. Agreement: la maison s'est vendue vite.|Ces livres se vendent bien.|These books are selling well.
se manger|to be eaten|B1|Says how something is usually eaten. Hardly ever used in the past.|Ce fromage se mange avec du miel.|This cheese is eaten with honey.
se dire|to be said; to tell oneself|B1|Ça se dit asks whether a phrase is right. For people, no agreement: elle s'est dit que oui.|Comment ça se dit en français ?|How do you say that in French?
se faire|to be done|B1|Ça ne se fait pas is said of bad manners. Se faire à is 'to get used to'.|Partir sans payer, ça ne se fait pas.|Leaving without paying just isn't done.
se faire (+ infinitive)|to have something done; to get (done to one)|B2|Someone else does it. Fait never agrees here: elle s'est fait couper les cheveux.|Je me suis fait couper les cheveux.|I had my hair cut.
""")

D = {"guide": GUIDE, "items": ITEMS}
