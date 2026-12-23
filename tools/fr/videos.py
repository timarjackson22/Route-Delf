"""Route DELF: the video library (#videos). One line per video: id | level | title | channel | length | note | words for the topic.
The rule (the owner, December 2026: «too many, and a lot don't have captions»): a short list, and every video can be read along.
- Not a song: French subtitles (or the dialogue itself) are IN THE PICTURE, so they are always in time. Checked by looking at three still frames of
  each video (https://i.ytimg.com/vi/ID/hq1.jpg, hq2, hq3). 115 videos were looked at; exam guides, news, sport and forecasts had none and were taken out.
- A song: LYRICS gives the number of its timed lyrics on LRCLIB. Taken only if the recording is as long as the video (1 second at most), one version was
  timed on the official clip itself, and the other versions of that length agree on when the lines start. 11 of 30 songs passed.
Every id was checked with YouTube's oEmbed service on 23 December 2026 (it exists, the channel is the one named, other apps may play it). Nobody here could
play the videos, so the note says only what title, channel, series and still frames tell; the words are the topic's own, not a transcript; the tasks
(TASKS) are open; levels are estimates. Copyright: links and numbers only, no captions or lyrics here. Check again: python3 tools/fr/check_videos.py"""

CATS = [["dialogos", "Everyday dialogues", "Dialogues du quotidien"], ["entrevistas", "Interviews", "Interviews"], ["cultura", "Culture and ideas", "Culture et idées"],
        ["podcasts", "Stories and daily life", "Histoires et vie quotidienne"], ["musica", "Music", "Musique"]]

# song → its timed lyrics on LRCLIB (https://lrclib.net/api/get/NUMBER)
LYRICS = {"0TFNGRYMz1U": 29460054, "niyGWxVE-e4": 30379674, "K5KAc5CoCuk": 9678557, "oiKj0Z_Xnjc": 11723768, "nBI0bDH8W28": 11408702, "m5qXr9lLdwA": 10053807,
          "a79iLjV-HKw": 15097153, "8AF-Sm8d8yk": 8328354, "_eUYB7M4EDE": 17492152, "Hi7Rx3En7-k": 12224941, "jabih9mV6RQ": 17689887}

V = {}
V["dialogos"] = """
JTCzrSvm_p0|A1|DELF A1 : s'entraîner à l'oral|CCube Academy|8:03|Speaking practice for beginners preparing the A1 test.|l'épreuve=the test paper;la famille=the family;les loisirs=free-time activities;le prix=the price;acheter=to buy;merci beaucoup=thank you very much
Rux7jBCGGEE|A1|Commander au restaurant|La prof Elisabeth|2:44|A short acted dialogue for A1: ordering in a restaurant. The dialogue is written on the screen.|le menu=the set menu;la carte=the menu (list);je voudrais=I would like;l'addition=the bill;une carafe d'eau=a jug of water;le dessert=dessert
Mb_T3Ewz1Ng|A1|Acheter des fruits et des légumes au marché|La prof Elisabeth|2:33|A short acted dialogue for A1: buying fruit and vegetables at the market. The dialogue is written on the screen.|un kilo de=a kilo of;une pomme=an apple;une carotte=a carrot;combien=how much;c'est tout=that's all;la monnaie=change (coins)
MBK7K1Xw3Lc|A1|Commander un café|Easy French|4:40|From the slow series «Super Easy French»: how to order coffee in a French café.|un café=an espresso;un café allongé=a longer, weaker coffee;un café crème=a coffee with milk;s'il vous plaît=please;en terrasse=outside, on the terrace;régler=to pay
ZKnn-l4mLLQ|A1|Demander son chemin|Easy French|9:04|From the slow series «Super Easy French»: asking for and giving directions.|excusez-moi=excuse me;je cherche=I'm looking for;au bout de=at the end of;le carrefour=the crossroads;à pied=on foot;c'est loin=it's far
oXIWKV2VpbA|A2|À la boulangerie|Easy French|9:50|Slow French at the bakery: how to order bread and pastries.|une baguette=a baguette;un pain au chocolat=a chocolate pastry (une chocolatine in the south-west and in Québec);une part de=a slice of;bien cuit=well baked;il vous faut autre chose=do you need anything else;le boulanger=the baker
3jdRN1LZvSg|A2|Au marché, en français lent|Easy French|12:53|A visit to a typical French market in slow French.|le marchand=the stallholder;le fromage=cheese;goûter=to taste;frais=fresh;de saison=in season;peser=to weigh
VidF6hKAiZo|A2|Faire des projets entre amis|Easy French|5:50|A slow conversation: making plans together.|ça te dit=do you fancy it;on se retrouve où=where shall we meet;être libre=to be free;d'accord=OK;plutôt=rather;à ce soir=see you this evening
Kw6SlbImmkY|A2|Les transports publics à Paris|Easy French|7:57|Slow French in the Paris transport network.|le métro=the underground;la ligne=the line;la station=the underground station;un ticket=a ticket;changer=to change trains;descendre=to get off
_9hbPW7tbLU|A2|Prendre le train de Paris à Bruxelles|Easy French|7:15|A train journey from Paris to Brussels, told in slow French.|la gare=the railway station;le quai=the platform;le billet=the train ticket;la voiture=the coach (of a train);la correspondance=the connection;arriver à l'heure=to arrive on time
071rT-6irr8|A2|Chez le médecin (français lent)|Easy French|7:13|At the doctor's, in slow French.|avoir mal à=to have a pain in;la gorge=the throat;la fièvre=fever;une ordonnance=a prescription;depuis deux jours=for two days;respirer=to breathe
UsW1bR2oWj4|A2|Parler du temps, en français lent|Easy French|5:49|Slow conversations about the weather.|il fait beau=the weather is nice;il pleut=it's raining;le soleil=the sun;un nuage=a cloud;il fait froid=it's cold;quel temps fait-il=what's the weather like
CmTYhv2F96k|B1|Dix expressions d'argot|Easy French|6:03|Ten slang expressions, explained in slow French. Know them when you hear them; use them only with friends.|l'argot=slang;familier=informal;une expression=an expression;le sens=the meaning;entre amis=among friends;poli=polite
"""
V["entrevistas"] = """
YCuU4SjcS2A|B1|Pourquoi habitez-vous à Paris ?|Easy French|8:41|Street interviews: people say why they live in Paris.|déménager=to move house;le quartier=the neighbourhood;le loyer=the rent;grandir=to grow up;s'habituer à=to get used to;animé=lively
2lMIShoMuIk|B1|Votre routine du matin|Easy French|9:39|Street interviews about mornings: a good way to hear reflexive verbs.|se lever=to get up;se doucher=to have a shower;prendre le petit-déjeuner=to have breakfast (déjeuner in Québec, Belgium and Switzerland);se dépêcher=to hurry;le réveil=the alarm clock;traîner au lit=to lie in bed
7g0dpw-2TTA|B1|Ce que les Français aiment en France|Easy French|9:34|Street interviews: what people love about their own country.|le paysage=the landscape;la gastronomie=fine food;la liberté=freedom;le patrimoine=heritage;fier de=proud of;ce que j'aime, c'est=what I like is
hkSLPJuyAU8|B1|Pourquoi habitez-vous à Bruxelles ?|Easy French|10:09|Street interviews in Brussels: listen for Belgian French.|la capitale=the capital;un mélange=a mixture;accueillant=welcoming;les institutions européennes=the European institutions;un étranger=a foreigner;se sentir chez soi=to feel at home
zfMY9Y-0mas|B1|Montréal|Easy Languages|6:02|Street interviews in Montréal: a first ear for Québec French.|la fin de semaine=the weekend (Québec);le fleuve=the (big) river;l'hiver=winter;un accent=an accent;magasiner=to go shopping (Québec);c'est le fun=it's fun (Québec, informal)
bMmulJO5BnI|B1|Le Canada est-il bilingue ?|Easy Languages|6:42|Street interviews about French and English in Canada.|l'anglais=English;francophone=French-speaking;anglophone=English-speaking;la majorité=the majority;la loi=the law;protéger=to protect
6xrRoIYZ6A0|B2|Les Français utilisent-ils l'IA ?|Easy French|10:13|Micro-trottoir sur l'intelligence artificielle au quotidien.|l'intelligence artificielle=artificial intelligence;un outil=a tool;faire confiance à=to trust;remplacer=to replace;gagner du temps=to save time;se méfier de=to be wary of
CoCs5q2Jfa8|B2|Ce que les Français pensent des États-Unis|Easy French|10:40|Micro-trottoir : images et clichés d'un pays vu de loin. Des avis personnels, à comparer au vôtre.|un cliché=a cliché;un préjugé=a prejudice;fasciner=to fascinate;la démesure=excess, going too far;s'inspirer de=to take ideas from;partagé=in two minds
"""
V["cultura"] = """
413hB6vb7LQ|A2|On visite un marché de Noël|Wandering French|8:24|A walk round a Christmas market in easy Québec French.|le marché de Noël=the Christmas market;un cadeau=a present;la neige=snow;un artisan=a craftsperson;un sapin=a fir tree;le temps des Fêtes=the holiday season (Québec)
MTWbvhBFaeM|A2|Balade sur l'avenue du Mont-Royal|Wandering French|8:57|A walk down a Montréal street in easy Québec French.|une balade=a stroll;une boutique=a small shop;un dépanneur=a corner shop (Québec);le trottoir=the pavement;une murale=a wall painting (Québec);traverser=to cross
2ldQ5ii1j88|A2|Visitons Liège|Easy Languages|8:10|From the slow series: a visit to Liège, in Belgium.|la ville=the town;un escalier=a staircase;une marche=a step;la vue=the view;une spécialité=a speciality;monter=to go up
rLO9jKfuZfA|B1|Ne pas confondre climat et météo|Météo-France|1:37|France's weather service on two words people mix up.|la météo=the weather forecast;le climat=the climate;confondre=to mix up;une moyenne=an average;à long terme=in the long run;prévoir=to forecast
3jE2u1grxRM|B2|Comment Météo-France anticipe une canicule|Météo-France|3:56|Les coulisses de l'alerte à la chaleur.|une canicule=a heatwave;la vigilance rouge=red alert;prévenir=to warn;une personne âgée=an elderly person;s'hydrater=to drink enough;un prévisionniste=a forecaster
IIP4c1O_6eM|C1|Olympe de Gouges, pionnière du féminisme|France tv culture|6:13|La vie de l'autrice de la «Déclaration des droits de la femme et de la citoyenne» (1791).|une pionnière=a pioneer (woman);la Révolution=the French Revolution;l'égalité=equality;une citoyenne=a citizen (woman);guillotiner=to guillotine;revendiquer=to claim, to demand
"""
V["podcasts"] = """
tcF32PewZqY|A2|Ma routine du matin, en français lent|Easy French|8:44|A morning routine told slowly: listen for se lever, se laver, s'habiller.|se réveiller=to wake up;se laver=to wash;s'habiller=to get dressed;se brosser les dents=to brush one's teeth;tôt=early;avant de=before (doing)
40IAXVvjSDA|A2|Le petit-déjeuner, en français lent|Easy French|14:54|Breakfast in slow French.|le petit-déjeuner=breakfast (le déjeuner in Québec, Belgium and Switzerland);une tartine=a slice of bread with butter or jam;la confiture=jam;un bol=a bowl;le thé=tea;sucré=sweet
e_9R40bGGtA|A2|Une vraie conversation lente|Français avec Nelly|12:30|A conversation in slow French for learners.|raconter=to tell;je trouve que=I find that;par exemple=for example;ça dépend=it depends;vraiment=really;souvent=often
qIzM5nZd5Wc|B1|Un dimanche dans ma vie à Paris|Français avec Nelly|14:03|A Sunday in Paris, told by a French teacher.|le dimanche=on Sundays;flâner=to stroll about;un musée=a museum;se détendre=to relax;un quartier=a neighbourhood;profiter de=to make the most of
df_geP_aii8|B1|Ma nouvelle vie au Portugal|Piece of French|10:16|Ten minutes of listening practice with French subtitles.|déménager=to move house;une nouvelle vie=a new life;s'adapter=to adapt;le quotidien=everyday life;au début=at first;avoir le mal du pays=to be homesick
"""
V["musica"] = """
0TFNGRYMz1U|A2|Je veux|Zaz|3:37|Her first hit (2010): love and freedom matter more than luxury. Good practice of «je veux».|le bonheur=happiness;l'argent=money;un bijou=a jewel;la liberté=freedom;l'amour=love;s'en moquer=not to care
niyGWxVE-e4|A2|Avenir|Louane|3:15|A break-up song that repeats its key lines: easy to follow.|l'avenir=the future;oublier=to forget;seul=alone;partir=to leave;espérer=to hope;mieux=better
K5KAc5CoCuk|B1|Dernière danse|Indila|3:35|One of the most-watched French songs in the world.|dernier=last;une danse=a dance;la douleur=pain;le vent=the wind;la pluie=rain;s'envoler=to fly away
oiKj0Z_Xnjc|B1|Papaoutai|Stromae|3:53|The title is «Papa, où t'es ?» written as it sounds: a boy looks for his father.|un père=a father;absent=absent;se cacher=to hide;compter=to count;un doigt=a finger;élever un enfant=to bring up a child
nBI0bDH8W28|B1|Pas là|Vianney|3:37|Someone is missing. The spoken «pas là» drops the «ne», as people do.|être là=to be there;manquer à=to be missed by;attendre=to wait;une absence=an absence;le silence=silence;revenir=to come back
m5qXr9lLdwA|B1|Il est où, le bonheur ?|Christophe Maé|4:14|The title asks a question the way people speak: il est où, not où est-il.|le bonheur=happiness;chercher=to look for;une bougie=a candle;un verre=a glass;Noël=Christmas;essayer=to try
a79iLjV-HKw|B1|Bruxelles je t'aime|Angèle|4:02|A Belgian singer's love letter to her city.|une ville=a city;le ciel gris=the grey sky;rentrer=to go home;diviser=to divide;une langue=a language;manquer=to be missing
8AF-Sm8d8yk|B1|Dommage|Bigflo & Oli|3:23|Rap that tells stories of people who didn't dare. Full of regrets: listen for the conditional.|dommage=what a pity;oser=to dare;un regret=a regret;une occasion=a chance;timide=shy;trop tard=too late
_eUYB7M4EDE|B1|Feel Good|Charlotte Cardin|2:42|Montréal pop: a French song that mixes in English, as many in Québec do.|se sentir bien=to feel good;danser=to dance;une ombre=a shadow;le regard=the look in someone's eyes;la chaleur=warmth;un refrain=a chorus
Hi7Rx3En7-k|B2|Balance ton quoi|Angèle|4:26|Une chanson belge contre le sexisme ; le titre joue sur le mouvement «Balance ton porc».|balancer=to throw; to report someone (slang);le sexisme=sexism;un cliché=a cliché;le respect=respect;se taire=to keep quiet;un jeu de mots=a pun
jabih9mV6RQ|B2|On brûlera|Pomme|3:32|Une chanson douce au futur simple : un amour qu'on dit interdit.|brûler=to burn;l'enfer=hell;une flamme=a flame;les cendres=ashes;interdit=forbidden;l'éternité=eternity
"""

TASKS = {
 "dialogos": [["Qui parle ? Où sont-ils ?", "Who is speaking? Where are they?"], ["Que veut chaque personne ?", "What does each person want?"], ["Notez une formule de politesse et réutilisez-la à voix haute.", "Note one polite phrase and use it aloud."]],
 "entrevistas": [["Combien de personnes répondent ? Qui est d'accord avec qui ?", "How many people answer? Who agrees with whom?"], ["Notez deux raisons données par les gens.", "Note two reasons people give."], ["Et vous ? Répondez à la même question en trois phrases.", "And you? Answer the same question in three sentences."]],
 "cultura": [["Quelle question la vidéo pose-t-elle ?", "What question does the video ask?"], ["Notez un fait que vous ne connaissiez pas.", "Note one fact you didn't know."], ["Est-ce pareil dans votre pays ? Comparez.", "Is it the same in your country? Compare."]],
 "musica": [["Écoutez une fois sans lire : quels mots attrapez-vous ?", "Listen once without reading: which words do you catch?"], ["De quoi parle la chanson ? À qui parle-t-on ?", "What is the song about? Who is it addressed to?"], ["Chantez le refrain avec la chanson.", "Sing along with the chorus."]],
 "podcasts": [["Quel est le sujet ? Dites-le en une phrase.", "What is the topic? Say it in one sentence."], ["Notez trois idées dans l'ordre.", "Note three ideas in order."], ["Réécoutez une minute et répétez juste après la voix.", "Listen to one minute again and repeat right after the voice."]],
}

def secs(t):
    p = [int(x) for x in t.split(":")]; return sum(x * 60 ** i for i, x in enumerate(reversed(p)))

def library():
    out, seen = [], set()
    for cat, _, _ in CATS:
        for ln in V[cat].strip().split("\n"):
            f = ln.split("|"); assert len(f) == 7, ("videos.py: seven fields", ln[:80])
            i, lv, t, ch, n, note, ws = f; w = [x.split("=", 1) for x in ws.split(";") if "=" in x]
            # a «;» inside an English meaning («a grenade; a pomegranate») belongs to the word before it
            parts, w = ws.split(";"), []
            for x in parts:
                if "=" in x: w.append(x.split("=", 1))
                else: w[-1][1] += ";" + x
            assert len(i) == 11 and i not in seen, ("videos.py: id", i); seen.add(i)
            assert lv in ("A1", "A2", "B1", "B2", "C1", "C2") and len(w) == 6, ("videos.py: level or words", i, len(w))
            assert (cat == "musica") == (i in LYRICS), ("videos.py: a song needs its lyrics", i)
            out.append([i, cat, lv, t, ch, secs(n), note, w, LYRICS.get(i, 0)])
    return out

if __name__ == "__main__":
    from collections import Counter
    L = library(); print(len(L), "videos"); print(Counter(x[1] for x in L), Counter(x[2] for x in L))
