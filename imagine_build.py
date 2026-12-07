#!/usr/bin/env python3
"""Builds imagine.html (English) and imagine.fr.html (French) from one template.
Run: python3 imagine_build.py     (no dependencies)
The stylesheet is copied from before_the_bang.html so the two pages share one look."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
base = open(os.path.join(HERE, "before_the_bang.html"), encoding="utf-8").read()
CSS = re.search(r"<style>(.*?)</style>", base, re.S).group(1)

EXTRA_CSS = """
/* imagine page */
.tiles { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; }
.tile { background: var(--plate); border: 1px solid var(--hair); border-radius: 6px; padding: 1.1rem; display: grid; gap: 0.5rem; align-content: start; min-width: 0; }
.tile .big { font: 700 1.5rem/1.15 var(--display); color: var(--warm); overflow-wrap: anywhere; }
.tile .what { font: 500 0.74rem/1.2 var(--mono); letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
.tile p { margin: 0; font-size: 0.98rem; }
.doors { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; }
.door { background: var(--plate); border: 1px solid var(--hair); border-radius: 6px; padding: 1.1rem; display: grid; gap: 0.7rem; align-content: start; min-width: 0; }
.door svg { max-width: 200px; justify-self: center; }
.door p { margin: 0; font-size: 0.98rem; }
.door .price { font-size: 0.9rem; color: var(--muted); border-top: 1px dashed var(--hair); padding-top: 0.6rem; }
.door .price b { color: var(--ink); font-weight: 600; }
.slider { display: grid; gap: 0.4rem; }
.slider label { font: 500 0.74rem/1.3 var(--mono); letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
.slider input[type=range] { width: 100%; accent-color: var(--warm); margin: 0; height: 2rem; }
.readout { font-size: 1.02rem; margin: 0; max-width: 70ch; min-height: 3.2em; }
.readout b { color: var(--warm); font-weight: 600; }
.ladder { display: grid; gap: 0.7rem; padding: 0; margin: 0; list-style: none; max-width: 70ch; }
.ladder li { display: grid; grid-template-columns: 9.5rem minmax(0, 1fr); gap: 1rem; align-items: baseline; }
#hill-scroll svg { display: block; max-width: 760px; margin: 0 auto; }
.bars { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; }
.bars .bl, .bars .bs { font: 500 0.78rem/1.3 var(--mono); text-align: center; }
.bars .bs { color: var(--muted); }
.bars .track { height: 3rem; border: 1px solid var(--hair); border-radius: 4px; padding: 2px; margin: 0.4rem 0; }
.bars .fill { height: 100%; width: 2%; background: var(--warm); border-radius: 3px; transition: width 0.4s ease; }
@media (prefers-reduced-motion: reduce) { .bars .fill { transition: none; } }
.backlink { font: 500 0.78rem/1 var(--mono); letter-spacing: 0.06em; color: var(--cold); }
.links { display: flex; flex-wrap: wrap; gap: 0.6rem 1.4rem; }
@media (max-width: 760px) { .tiles, .doors { grid-template-columns: minmax(0, 1fr); } .ladder li { grid-template-columns: minmax(0, 1fr); gap: 0.3rem; } }
"""

T = {
"en": dict(
 lang="en", other_href="imagine.fr.html", other_lang="fr", other_label="Version française →",
 main_href="before_the_bang.html", main_label="← Back to Before the Bang",
 title="The beginning, in pictures", desc="The beginning of the universe explained with everyday pictures you can play with: a film run backwards, three doors, a balloon, a ball and a hill.",
 eyebrow="A companion to Before the Bang · November 2026",
 h1a="The beginning,", h1b="in pictures",
 lede="No equations. Four pictures you can play with, the big numbers made concrete, and what a computer can and cannot check. Each part says what is solid and what is a guess.",
 k1="Proved, and checked by computer", k2="Measured", k3="Guess",
 # 1
 e1="1 · The road that runs out", t1="proved, checked by computer",
 h1_="Walk backwards along a ray of light, and you run out of road",
 p1a="The universe is expanding: galaxies drift apart, like raisins in rising bread. Run the film backwards and everything crowds together.",
 p1b="Now imagine walking backwards along a ray of light, counting your steps. You might expect that you could walk forever. A theorem from 2003 says you cannot, as long as the universe has been expanding, on average, all along. The further back you go, the more history each step covers, and the total number of steps is finite. However far you rewind, the counter never passes a fixed limit.",
 s1="How far back do you rewind?",
 r1z="You are at today. Move the slider to run the film backwards.",
 c1="The slider runs through twelve shrinkings of the universe, each by a factor of about 2.7. The road is drawn for the simplest case, a universe that stretches at a steady rate.",
 road_today="today", road_edge="the edge", road_walker="you",
 r1="You have rewound until the universe was <b>{f}</b> times smaller. Your step counter shows <b>{p}%</b> of its limit. {m}",
 r1m0="Still plenty of road, it seems.", r1m1="The counter is slowing down.", r1m2="You keep rewinding, but the counter has almost stopped. This is the edge: the road cannot be continued.",
 p1c="That is all the theorem says: the road has an edge. It does not say what is at the edge, or whether anything lies beyond it.",
 # 2
 e2="2 · Three doors", t2="proved, checked by computer",
 h2_="If there was no beginning, the universe must have used one of three doors",
 p2a="Suppose you refuse to accept a beginning. The road of picture 1 only runs out if the universe was expanding all along, so a way out needs a universe that was not always expanding, or rules other than ours. For a universe that looks the same everywhere, the mathematics leaves three ways out, and each has a price.",
 d1h="Door 1: the trampoline", d1p="The universe was shrinking, then bounced. In flat space a bounce needs a kind of energy that gets thinner when space is squeezed, instead of denser like everything ordinary. Nothing ordinary behaves like that.",
 d1c="<b>Price:</b> exotic energy. If it obeys the limits quantum physics is thought to put on such energy, the bounce is over in a few tens of the shortest meaningful instants of time, where our theory of gravity stops working. (That duration is an estimate, not a theorem.)",
 d2h="Door 2: the balloon", d2p="Space is closed on itself, like the skin of a balloon. Such a universe can shrink to a smallest size and grow again, with nothing more exotic than the energy of empty space.",
 d2c="<b>Price:</b> space must be curved. That would leave a trace we could measure, but only in special cases. Try it in picture 3.",
 d3h="Door 3: new rules", d3p="Our assumptions fail: the universe is not the same everywhere, or gravity does not follow Einstein's theory at the start, or the edge is not really an end.",
 d3c="<b>Price:</b> physics we do not have yet. The best-known attempts are in picture 4.",
 # 3
 e3="3 · The balloon test", t3="proved, plus measured limits",
 h3_="A giant balloon looks flat. How flat tells you how much it was blown up",
 p3a="Stand on a small balloon and you see it curve. Blow it up enormously and your little patch looks perfectly flat. The early universe was blown up by a burst of stretching called inflation. If space is a closed balloon, a little curvature survives, and less of it for every extra moment of stretching.",
 s3="Extra stretching beyond the bare minimum",
 c3="The orange piece is the part of space we can see. The curve is the balloon, drawn to scale. The numbers come from the checked formula.",
 r3="Curvature left today: <b>{c}</b>. The balloon's radius is <b>{n}</b> times the distance to the farthest things we can see. That is like knowing a patch of the Earth about <b>{km}</b> across. {v}",
 r3s="Curvature left today: <b>{c}</b>. The balloon would be smaller than the distance we can see: we could look all the way around it. {v}",
 v0="We would already have noticed: this much curvature is ruled out by measurements.",
 v1="Allowed by the older limits, but the newest combined data already lean against it. Coming surveys could settle it.",
 v2="At the very edge of what could ever be measured.",
 v3="Too flat to detect, ever. The balloon would be there, and we could never know.",
 p3b="Today's measurements see no such curvature. If anything they lean the other way, toward space curved like a saddle rather than a ball. So if door 2 is the right one, the stretching went on long enough to hide it.",
 km="km",
 # 4
 e4="4 · The ball and the hill", t4="guess",
 h4_="A universe from nothing: the ball that appears on the far side of the hill",
 p4a="In the quantum world a ball that lacks the energy to roll over a hill can still, occasionally, turn up on the other side. It tunnels. Two famous proposals say the whole universe began like that: it had no smaller size to come from, and simply appeared at its smallest allowed size, already growing.",
 play="▶ Play", hill_nothing="nothing", hill_universe="a small universe, growing", hill_forbidden="sizes a classical universe cannot have", hill_axis="size of the universe →",
 p4b="The two proposals use the same hill. They differ in one sign in the rulebook, and that one sign reverses what they predict.",
 s4="Choose a rulebook",
 b_hh="No-boundary (Hartle and Hawking)", b_t="Tunnelling (Vilenkin)",
 bar_short="a little stretching", bar_long="a lot of stretching", bar_fav="favoured", bar_dis="disfavoured",
 r4_hh="This rule prefers universes that were stretched <b>as little as possible</b>, so they should look noticeably curved. A universe as flat as ours is disfavoured by a factor of 1 followed by about <b>a billion zeros</b>. Either the rule is wrong, or something else forces a long stretch.",
 r4_t="This rule prefers universes that were stretched <b>as much as possible</b>, so they should look perfectly flat, as ours does. That fits what we see. But it also means the curvature test can never confirm it.",
 p4c="Nobody knows whether either rulebook is right. Specialists still argue about whether they are even consistent. What we checked by computer is the calculation the two share.",
 # 5
 e5="5 · How big, how small", h5_="The numbers in this story, turned into things you can picture",
 n1w="The shortest instant", n1b="0.000…0005 s: 43 zeros after the point", n1p="The Planck time, below which our idea of time itself is in doubt. A bounce lasting twenty of them is to one second as one second is to two million billion billion times the age of the universe.",
 n2w="One step of stretching", n2b="× 2.7, sixty-one times", n2p="Physicists count inflation in steps that each multiply sizes by about 2.7. Sixty-one steps turn a 1 mm grain of sand into something thirteen times wider than the distance to the Andromeda galaxy.",
 n3w="A billion zeros", n3b="35 years to write down", n3p="The odds in picture 4 are 1 followed by about a billion zeros. Writing that number at one digit per second, without sleeping, would take about 35 years. Printed, it fills roughly a thousand books.",
 n4w="How flat space is", n4b="curvature below 0.004", n4p="If space is a balloon, it is at least five times wider than everything we can see. On the Earth, that is like knowing only a region about 2,600 km across and trying to tell that the planet is round.",
 # 6
 e6="6 · What a computer can and cannot check", h6_="The computer checked the reasoning, not the universe",
 p6a="A proof checked by computer is like a recipe checked step by step by a machine that never gets tired or distracted. It guarantees that every step follows from the one before. It cannot taste the dish: it does not know whether the ingredients match the real world.",
 l1t="checked", l1="The reasoning: if the universe has been expanding on average, the road has an edge. And without a beginning, one of the three doors is needed.",
 l2t="measured", l2="The ingredients we rely on: the universe is expanding, and space is flat to the precision we can reach.",
 l3t="guess", l3="Everything about the edge itself: the bounce, the balloon, the ball and the hill. And the deepest puzzle, why the universe started out so smooth, is untouched by any of this.",
 foot1="Made together, as a team, by Jean-Roch Bécart and Claude (Anthropic's Claude Fable 5.2), November 2026.",
 foot2="The proofs behind this page", foot3="The longer story, with the seven hypotheses and the measurements that will decide",
 dec=".", thou=",",
),
"fr": dict(
 lang="fr", other_href="imagine.html", other_lang="en", other_label="English version →",
 main_href="before_the_bang.fr.html", main_label="← Retour à Avant le Bang",
 title="Le début, en images", desc="Le début de l'univers expliqué avec des images de tous les jours que l'on peut manipuler : un film à l'envers, trois portes, un ballon, une bille et une colline.",
 eyebrow="Un complément à Avant le Bang · novembre 2026",
 h1a="Le début,", h1b="en images",
 lede="Aucune équation. Quatre images à manipuler, les grands nombres rendus concrets, et ce qu'un ordinateur peut vérifier ou non. Chaque partie précise ce qui est solide et ce qui est une supposition.",
 k1="Démontré, et vérifié par ordinateur", k2="Mesuré", k3="Supposition",
 e1="1 · La route qui s'arrête", t1="démontré, vérifié par ordinateur",
 h1_="Remontez un rayon de lumière à reculons : la route finit par manquer",
 p1a="L'univers est en expansion : les galaxies s'éloignent les unes des autres, comme les raisins d'une brioche qui lève. Passez le film à l'envers et tout se resserre.",
 p1b="Imaginez maintenant que vous remontiez un rayon de lumière à reculons, en comptant vos pas. On s'attendrait à pouvoir marcher indéfiniment. Un théorème de 2003 dit que non, du moment que l'univers a toujours été en expansion, en moyenne. Plus on remonte, plus chaque pas couvre d'histoire, et le nombre total de pas est fini. Aussi loin que l'on rembobine, le compteur ne dépasse jamais une limite fixe.",
 s1="Jusqu'où rembobinez-vous ?",
 r1z="Vous êtes à aujourd'hui. Déplacez le curseur pour passer le film à l'envers.",
 c1="Le curseur parcourt douze rétrécissements de l'univers, chacun d'un facteur 2,7 environ. La route est dessinée pour le cas le plus simple : un univers qui s'étire à rythme constant.",
 road_today="aujourd'hui", road_edge="le bord", road_walker="vous",
 r1="Vous avez rembobiné jusqu'à un univers <b>{f}</b> fois plus petit. Votre compteur de pas affiche <b>{p} %</b> de sa limite. {m}",
 r1m0="Il reste beaucoup de route, semble-t-il.", r1m1="Le compteur ralentit.", r1m2="Vous continuez à rembobiner, mais le compteur s'est presque arrêté. C'est le bord : la route ne peut pas être prolongée.",
 p1c="Le théorème ne dit rien de plus : la route a un bord. Il ne dit pas ce qu'il y a au bord, ni s'il existe quelque chose au-delà.",
 e2="2 · Trois portes", t2="démontré, vérifié par ordinateur",
 h2_="S'il n'y a pas eu de début, l'univers a dû emprunter l'une de trois portes",
 p2a="Supposons que l'on refuse l'idée d'un début. La route de l'image 1 ne s'arrête que si l'univers a toujours été en expansion : pour y échapper, il faut un univers qui ne l'a pas toujours été, ou d'autres règles que les nôtres. Pour un univers identique partout, les mathématiques ne laissent que trois issues, et chacune a un prix.",
 d1h="Porte 1 : le trampoline", d1p="L'univers se contractait, puis il a rebondi. Dans un espace plat, un rebond exige une énergie qui se dilue quand l'espace se comprime, au lieu de se concentrer comme tout ce qui est ordinaire. Rien d'ordinaire ne se comporte ainsi.",
 d1c="<b>Prix :</b> une énergie exotique. Si elle respecte les limites que la physique quantique semble imposer à une telle énergie, le rebond est terminé en quelques dizaines des plus petits instants qui aient un sens, là où notre théorie de la gravité cesse de fonctionner. (Cette durée est une estimation, pas un théorème.)",
 d2h="Porte 2 : le ballon", d2p="L'espace est refermé sur lui-même, comme la peau d'un ballon. Un tel univers peut rétrécir jusqu'à une taille minimale puis grandir à nouveau, sans rien de plus exotique que l'énergie du vide.",
 d2c="<b>Prix :</b> l'espace doit être courbe. Cela laisserait une trace mesurable, mais seulement dans des cas particuliers. Essayez avec l'image 3.",
 d3h="Porte 3 : d'autres règles", d3p="Nos hypothèses sont fausses : l'univers n'est pas le même partout, ou la gravité ne suit pas la théorie d'Einstein au tout début, ou le bord n'est pas vraiment une fin.",
 d3c="<b>Prix :</b> une physique que nous n'avons pas encore. Les tentatives les plus connues sont dans l'image 4.",
 e3="3 · Le test du ballon", t3="démontré, plus limites mesurées",
 h3_="Un ballon géant paraît plat. Sa platitude dit à quel point il a été gonflé",
 p3a="Sur un petit ballon, on voit la courbure. Gonflez-le énormément et votre petit morceau paraît parfaitement plat. L'univers jeune a été gonflé par une phase d'étirement appelée inflation. Si l'espace est un ballon fermé, un peu de courbure subsiste, et d'autant moins que l'étirement a duré.",
 s3="Étirement supplémentaire au-delà du strict minimum",
 c3="Le morceau orange est la partie de l'espace que nous voyons. La courbe est le ballon, dessiné à l'échelle. Les nombres viennent de la formule vérifiée.",
 r3="Courbure restante aujourd'hui : <b>{c}</b>. Le rayon du ballon vaut <b>{n}</b> fois la distance des objets les plus lointains que nous voyons. C'est comme ne connaître de la Terre qu'une région d'environ <b>{km}</b> de large. {v}",
 r3s="Courbure restante aujourd'hui : <b>{c}</b>. Le ballon serait plus petit que la distance à laquelle nous voyons : on pourrait en faire le tour du regard. {v}",
 v0="Nous l'aurions déjà remarqué : une telle courbure est exclue par les mesures.",
 v1="Permis par les limites plus anciennes, mais les données combinées les plus récentes penchent déjà contre. Les prochains relevés pourraient trancher.",
 v2="À la toute limite de ce qui pourra jamais être mesuré.",
 v3="Trop plat pour être détecté, à jamais. Le ballon serait là, et nous ne pourrions jamais le savoir.",
 p3b="Les mesures actuelles ne voient pas une telle courbure. Elles penchent même plutôt dans l'autre sens, vers un espace courbé comme une selle plutôt que comme un ballon. Si la porte 2 est la bonne, l'étirement a donc duré assez longtemps pour la cacher.",
 km="km",
 e4="4 · La bille et la colline", t4="supposition",
 h4_="Un univers à partir de rien : la bille qui apparaît de l'autre côté de la colline",
 p4a="Dans le monde quantique, une bille qui n'a pas assez d'énergie pour franchir une colline peut quand même, parfois, se retrouver de l'autre côté. C'est l'effet tunnel. Deux propositions célèbres disent que l'univers entier a commencé ainsi : il n'avait pas de taille plus petite d'où venir, et il est simplement apparu à sa plus petite taille permise, déjà en train de grandir.",
 play="▶ Lancer", hill_nothing="rien", hill_universe="un petit univers, qui grandit", hill_forbidden="tailles interdites à un univers classique", hill_axis="taille de l'univers →",
 p4b="Les deux propositions utilisent la même colline. Elles diffèrent par un seul signe dans la règle du jeu, et ce signe inverse ce qu'elles prédisent.",
 s4="Choisissez une règle du jeu",
 b_hh="Sans bord (Hartle et Hawking)", b_t="Effet tunnel (Vilenkin)",
 bar_short="peu d'étirement", bar_long="beaucoup d'étirement", bar_fav="favorisé", bar_dis="défavorisé",
 r4_hh="Cette règle préfère les univers étirés <b>le moins possible</b>, qui devraient donc paraître nettement courbes. Un univers aussi plat que le nôtre est défavorisé par un facteur de 1 suivi d'environ <b>un milliard de zéros</b>. Soit la règle est fausse, soit autre chose impose un long étirement.",
 r4_t="Cette règle préfère les univers étirés <b>le plus possible</b>, qui devraient donc paraître parfaitement plats, comme le nôtre. Cela correspond à ce que l'on observe. Mais cela signifie aussi que le test de la courbure ne pourra jamais la confirmer.",
 p4c="Personne ne sait si l'une de ces règles est la bonne. Les spécialistes débattent encore de leur cohérence. Ce que nous avons vérifié par ordinateur, c'est le calcul que les deux partagent.",
 e5="5 · Très grand, très petit", h5_="Les nombres de cette histoire, changés en choses que l'on peut se représenter",
 n1w="Le plus petit instant", n1b="0,000…0005 s : 43 zéros après la virgule", n1p="Le temps de Planck, en dessous duquel notre idée même du temps est en doute. Un rebond qui en dure vingt est à une seconde ce qu'une seconde est à deux millions de milliards de milliards de fois l'âge de l'univers.",
 n2w="Un cran d'étirement", n2b="× 2,7, soixante et une fois", n2p="Les physiciens comptent l'inflation en crans qui multiplient chacun les tailles par 2,7 environ. Soixante et un crans changent un grain de sable d'un millimètre en un objet treize fois plus large que la distance de la galaxie d'Andromède.",
 n3w="Un milliard de zéros", n3b="35 ans à écrire", n3p="Les chances de l'image 4 valent 1 suivi d'environ un milliard de zéros. Écrire ce nombre à raison d'un chiffre par seconde, sans dormir, prendrait environ 35 ans. Imprimé, il remplit à peu près mille livres.",
 n4w="La platitude de l'espace", n4b="courbure inférieure à 0,004", n4p="Si l'espace est un ballon, il est au moins cinq fois plus large que tout ce que nous voyons. Sur Terre, c'est comme ne connaître qu'une région d'environ 2 600 km de large et essayer de deviner que la planète est ronde.",
 e6="6 · Ce qu'un ordinateur peut vérifier, et ce qu'il ne peut pas", h6_="L'ordinateur a vérifié le raisonnement, pas l'univers",
 p6a="Une démonstration vérifiée par ordinateur ressemble à une recette vérifiée étape par étape par une machine qui ne se fatigue jamais et ne se laisse jamais distraire. Elle garantit que chaque étape découle de la précédente. Elle ne peut pas goûter le plat : elle ne sait pas si les ingrédients correspondent au monde réel.",
 l1t="vérifié", l1="Le raisonnement : si l'univers est en expansion en moyenne, la route a un bord. Et sans début, il faut l'une des trois portes.",
 l2t="mesuré", l2="Les ingrédients sur lesquels on s'appuie : l'univers est en expansion, et l'espace est plat à la précision que l'on peut atteindre.",
 l3t="supposition", l3="Tout ce qui concerne le bord lui-même : le rebond, le ballon, la bille et la colline. Et l'énigme la plus profonde, pourquoi l'univers a commencé si lisse, n'est touchée par rien de tout cela.",
 foot1="Réalisé ensemble, en équipe, par Jean-Roch Bécart et Claude (Claude Fable 5.2, d'Anthropic), novembre 2026.",
 foot2="Les démonstrations derrière cette page", foot3="L'histoire complète, avec les sept hypothèses et les mesures qui trancheront",
 dec=",", thou=" ",
),
}

TEMPLATE = r"""<!doctype html>
<html lang="{{lang}}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="{{desc}}">
<title>{{title}}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&family=IBM+Plex+Mono:wght@400;500&display=swap">
<style>%%CSS%%</style>
</head>
<body>
<main>

<header class="hero">
  <div class="eyebrow">{{eyebrow}}</div>
  <div class="links"><a class="backlink" href="{{main_href}}">{{main_label}}</a><a class="lang" href="{{other_href}}" hreflang="{{other_lang}}" lang="{{other_lang}}">{{other_label}}</a></div>
  <h1>{{h1a}} <span>{{h1b}}</span></h1>
  <p class="lede">{{lede}}</p>
  <div class="key">
    <span style="--c: var(--solid)">{{k1}}</span>
    <span style="--c: var(--support)">{{k2}}</span>
    <span style="--c: var(--spec)">{{k3}}</span>
  </div>
</header>

<section aria-labelledby="h-road">
  <div class="prose">
    <div class="eyebrow">{{e1}} <span class="tag" style="--c: var(--solid)">{{t1}}</span></div>
    <h2 id="h-road">{{h1_}}</h2>
    <p>{{p1a}}</p>
    <p>{{p1b}}</p>
  </div>
  <figure>
    <div class="slider"><label for="s-road">{{s1}}</label><input type="range" id="s-road" min="0" max="12" step="0.1" value="0"></div>
    <div class="scroll" id="road-scroll"><svg viewBox="0 0 900 200" role="img" aria-labelledby="road-desc">
      <desc id="road-desc">{{p1b}}</desc>
      <g id="gal"></g>
      <line x1="80" y1="150" x2="840" y2="150" stroke="var(--hair)" stroke-width="6" stroke-linecap="round"/>
      <line id="road-done" x1="840" y1="150" x2="840" y2="150" stroke="var(--warm)" stroke-width="6" stroke-linecap="round"/>
      <line x1="80" y1="118" x2="80" y2="182" stroke="var(--ink)" stroke-width="3"/>
      <text x="80" y="108" text-anchor="middle" font-size="13">{{road_edge}}</text>
      <text x="840" y="182" text-anchor="middle" font-size="13" style="fill: var(--muted)">{{road_today}}</text>
      <circle id="walker" cx="840" cy="150" r="9" fill="var(--warm)" stroke="var(--plate)" stroke-width="2"/>
      <text id="walker-t" x="840" y="130" text-anchor="middle" font-size="12">{{road_walker}}</text>
    </svg></div>
    <p class="readout" id="r-road" aria-live="polite"></p>
    <figcaption>{{c1}}</figcaption>
  </figure>
  <div class="prose"><p>{{p1c}}</p></div>
</section>

<section aria-labelledby="h-doors">
  <div class="prose">
    <div class="eyebrow">{{e2}} <span class="tag" style="--c: var(--solid)">{{t2}}</span></div>
    <h2 id="h-doors">{{h2_}}</h2>
    <p>{{p2a}}</p>
  </div>
  <div class="doors">
    <div class="door">
      <svg viewBox="0 0 200 120" aria-hidden="true">
        <path d="M20 30 Q100 150 180 30" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="4 4"/>
        <line x1="50" y1="100" x2="150" y2="100" stroke="var(--ink)" stroke-width="2"/>
        <path d="M60 100 q10 -14 20 0 q10 14 20 0 q10 -14 20 0 q10 14 20 0" fill="none" stroke="var(--warm)" stroke-width="2"/>
        <circle cx="100" cy="84" r="7" fill="var(--warm)"/>
      </svg>
      <h3>{{d1h}}</h3><p>{{d1p}}</p><p class="price">{{d1c}}</p>
    </div>
    <div class="door">
      <svg viewBox="0 0 200 120" aria-hidden="true">
        <circle cx="100" cy="60" r="46" fill="none" stroke="var(--muted)" stroke-width="1.5" stroke-dasharray="4 4"/>
        <circle cx="100" cy="60" r="18" fill="none" stroke="var(--ink)" stroke-width="2"/>
        <path d="M100 42 v-22 M92 28 l8 -8 l8 8 M100 78 v22 M92 92 l8 8 l8 -8" fill="none" stroke="var(--warm)" stroke-width="2"/>
      </svg>
      <h3>{{d2h}}</h3><p>{{d2p}}</p><p class="price">{{d2c}}</p>
    </div>
    <div class="door">
      <svg viewBox="0 0 200 120" aria-hidden="true">
        <rect x="70" y="18" width="60" height="90" rx="3" fill="none" stroke="var(--ink)" stroke-width="2"/>
        <circle cx="120" cy="64" r="3" fill="var(--warm)"/>
        <text x="100" y="72" text-anchor="middle" font-size="34" style="fill: var(--muted)">?</text>
      </svg>
      <h3>{{d3h}}</h3><p>{{d3p}}</p><p class="price">{{d3c}}</p>
    </div>
  </div>
</section>

<section aria-labelledby="h-balloon">
  <div class="prose">
    <div class="eyebrow">{{e3}} <span class="tag" style="--c: var(--solid)">{{t3}}</span></div>
    <h2 id="h-balloon">{{h3_}}</h2>
    <p>{{p3a}}</p>
  </div>
  <figure>
    <div class="slider"><label for="s-bal">{{s3}}</label><input type="range" id="s-bal" min="0.5" max="8" step="0.1" value="0.5"></div>
    <svg viewBox="0 0 900 250" role="img" aria-labelledby="bal-desc">
      <desc id="bal-desc">{{p3a}}</desc>
      <clipPath id="bal-clip"><rect x="0" y="0" width="900" height="250"/></clipPath>
      <g clip-path="url(#bal-clip)">
        <circle id="bal-circ" cx="450" cy="200" r="100" fill="none" stroke="var(--ink)" stroke-width="1.6"/>
        <path id="bal-patch" d="" fill="none" stroke="var(--warm)" stroke-width="6" stroke-linecap="round"/>
      </g>
    </svg>
    <p class="readout" id="r-bal" aria-live="polite"></p>
    <figcaption>{{c3}}</figcaption>
  </figure>
  <div class="prose"><p>{{p3b}}</p></div>
</section>

<section aria-labelledby="h-hill">
  <div class="prose">
    <div class="eyebrow">{{e4}} <span class="tag" style="--c: var(--spec)">{{t4}}</span></div>
    <h2 id="h-hill">{{h4_}}</h2>
    <p>{{p4a}}</p>
  </div>
  <figure>
    <div class="figbar"><button type="button" class="play" id="hill-play">{{play}}</button></div>
    <div class="scroll" id="hill-scroll"><svg viewBox="250 0 650 230" role="img" aria-labelledby="hill-desc">
      <desc id="hill-desc">{{p4a}}</desc>
      <path d="M300 190 L330 190 C420 190 420 60 500 60 C580 60 590 190 660 190 L860 215" fill="none" stroke="var(--ink)" stroke-width="2"/>
      <path d="M330 190 C420 190 420 60 500 60 C580 60 590 190 660 190 Z" fill="var(--hair)" opacity="0.55"/>
      <text x="495" y="212" text-anchor="middle" font-size="12" style="fill: var(--muted)">{{hill_forbidden}}</text>
      <text x="318" y="215" text-anchor="middle" font-size="13" style="fill: var(--muted)">{{hill_nothing}}</text>
      <text x="860" y="24" text-anchor="end" font-size="12" style="fill: var(--muted)">{{hill_axis}}</text>
      <text x="770" y="170" text-anchor="middle" font-size="13" style="fill: var(--muted)">{{hill_universe}}</text>
      <circle id="hill-ball" cx="318" cy="180" r="9" fill="var(--warm)"/>
    </svg></div>
    <figcaption>{{p4b}}</figcaption>
  </figure>
  <figure>
    <div class="control"><span id="l-rule">{{s4}}</span>
      <div class="seg" role="group" aria-labelledby="l-rule">
        <button type="button" id="rule-hh" aria-pressed="true">{{b_hh}}</button>
        <button type="button" id="rule-t" aria-pressed="false">{{b_t}}</button>
      </div>
    </div>
    <div class="bars" aria-hidden="true">
      <div><div class="bl">{{bar_short}}</div><div class="track"><div class="fill" id="bar-s"></div></div><div class="bs" id="bar-st"></div></div>
      <div><div class="bl">{{bar_long}}</div><div class="track"><div class="fill" id="bar-l"></div></div><div class="bs" id="bar-lt"></div></div>
    </div>
    <p class="readout" id="r-rule" aria-live="polite"></p>
  </figure>
  <div class="prose"><p>{{p4c}}</p></div>
</section>

<section aria-labelledby="h-num">
  <div class="prose">
    <div class="eyebrow">{{e5}}</div>
    <h2 id="h-num">{{h5_}}</h2>
  </div>
  <div class="tiles">
    <div class="tile"><div class="what">{{n1w}}</div><div class="big">{{n1b}}</div><p>{{n1p}}</p></div>
    <div class="tile"><div class="what">{{n2w}}</div><div class="big">{{n2b}}</div><p>{{n2p}}</p></div>
    <div class="tile"><div class="what">{{n3w}}</div><div class="big">{{n3b}}</div><p>{{n3p}}</p></div>
    <div class="tile"><div class="what">{{n4w}}</div><div class="big">{{n4b}}</div><p>{{n4p}}</p></div>
  </div>
</section>

<section aria-labelledby="h-check">
  <div class="prose">
    <div class="eyebrow">{{e6}}</div>
    <h2 id="h-check">{{h6_}}</h2>
    <p>{{p6a}}</p>
  </div>
  <ul class="ladder">
    <li><span class="tag" style="--c: var(--solid)">{{l1t}}</span><span>{{l1}}</span></li>
    <li><span class="tag" style="--c: var(--support)">{{l2t}}</span><span>{{l2}}</span></li>
    <li><span class="tag" style="--c: var(--spec)">{{l3t}}</span><span>{{l3}}</span></li>
  </ul>
</section>

</main>
<footer>
  <p>{{foot1}}</p>
  <p>{{foot2}}: <a href="https://github.com/Jrbecart-uo/bgv-lean">github.com/Jrbecart-uo/bgv-lean</a>. {{foot3}}: <a href="{{main_href}}">{{main_label}}</a></p>
</footer>

<script>
(function () {
  var S = %%STRINGS%%;
  var $ = function (id) { return document.getElementById(id); };
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function num(x, d) { return x.toFixed(d).replace(".", S.dec); }
  function big(x) {                       // 12345 -> 12,345 ; large -> words-free scientific
    if (x >= 1000) { var g = Math.pow(10, Math.floor(Math.log10(x)) - 1); x = Math.round(x / g) * g; }
    if (x < 1e6) return Math.round(x).toString().replace(/\B(?=(\d{3})+(?!\d))/g, S.thou);
    var e = Math.floor(Math.log10(x)); return num(x / Math.pow(10, e), 1) + " × 10" + sup(e);
  }
  function sup(n) { var m = {"-":"⁻","0":"⁰","1":"¹","2":"²","3":"³","4":"⁴","5":"⁵","6":"⁶","7":"⁷","8":"⁸","9":"⁹"}; return String(n).split("").map(function (c) { return m[c]; }).join(""); }
  function small(x) {                     // curvature formatting
    if (x >= 0.01) return num(x, x >= 0.1 ? 1 : 2);
    var e = Math.floor(Math.log10(x)); return num(x / Math.pow(10, e), 1) + " × 10" + sup(e);
  }
  function follow(id, x, x0, w) { var sc = $(id); sc.scrollLeft = (x - x0) / w * sc.scrollWidth - sc.clientWidth / 2; }
  function fill(t, o) { return t.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }

  /* 1. the road: steady stretching, a = e^{-n}; odometer fraction = 1 - e^{-n} */
  var gal = $("gal"), dots = [];
  for (var i = -3; i <= 3; i++) { var c = document.createElementNS("http://www.w3.org/2000/svg", "circle"); c.setAttribute("r", 5); c.setAttribute("cy", 50); c.setAttribute("fill", "var(--cold)"); gal.appendChild(c); dots.push([c, i]); }
  function road() {
    var n = parseFloat($("s-road").value), f = 1 - Math.exp(-n), x = 840 - 760 * f;
    $("walker").setAttribute("cx", x); $("walker-t").setAttribute("x", Math.max(x, 110)); $("road-done").setAttribute("x2", x);
    dots.forEach(function (d) { d[0].setAttribute("cx", 450 + d[1] * Math.max(110 * Math.exp(-n / 2.2), 1.2)); });
    var m = f < 0.6 ? S.r1m0 : (f < 0.97 ? S.r1m1 : S.r1m2);
    follow("road-scroll", x, 0, 900);
    if (n < 0.05) { $("r-road").innerHTML = S.r1z; return; }
    $("r-road").innerHTML = fill(S.r1, { f: big(Math.exp(n)), p: num(100 * f, f > 0.999 ? 3 : 1), m: m });
  }
  $("s-road").addEventListener("input", road); road();

  /* 3. the balloon: curvature = 1/(e^{2x}-1); balloon radius / visible radius = 1/(3.2 sqrt(curv)) */
  function balloon() {
    var x = parseFloat($("s-bal").value), om = 1 / (Math.exp(2 * x) - 1), ratio = 1 / (3.2 * Math.sqrt(om));
    var R = Math.min(150 * ratio, 2e5), cy = 60 + R, th = Math.min(300 / R / 2, 3.1);
    $("bal-circ").setAttribute("r", R); $("bal-circ").setAttribute("cy", cy);
    var x1 = 450 - R * Math.sin(th), x2 = 450 + R * Math.sin(th), y = cy - R * Math.cos(th);
    $("bal-patch").setAttribute("d", "M" + x1 + " " + y + " A" + R + " " + R + " 0 " + (th > Math.PI / 2 ? 1 : 0) + " 1 " + x2 + " " + y);
    var v = om > 0.004 ? S.v0 : (om > 1e-3 ? S.v1 : (om > 1e-4 ? S.v2 : S.v3));
    var km = 2 * 6371 / ratio, mag = Math.pow(10, Math.floor(Math.log10(km)) - 1); km = Math.round(km / mag) * mag;
    $("r-bal").innerHTML = fill(ratio < 1 ? S.r3s : S.r3, { c: small(om), n: ratio < 10 ? num(ratio, 1) : big(Math.round(ratio)), km: (km >= 10 ? big(km) : num(km, 1)) + "\u00a0" + S.km, v: v });
  }
  $("s-bal").addEventListener("input", balloon); balloon();

  /* 4a. the hill */
  var ball = $("hill-ball"), running = false;
  function hillEnd() { follow("hill-scroll", 760, 250, 650); ball.setAttribute("cx", 760); ball.setAttribute("cy", 196); ball.setAttribute("r", 22); ball.setAttribute("opacity", 1); }
  $("hill-play").addEventListener("click", function () {
    if (running) return;
    if (reduce) { hillEnd(); return; }
    running = true; var t0 = null;
    function step(ts) {
      if (!t0) t0 = ts; var t = (ts - t0) / 1000;
      if (t < 1.2) { ball.setAttribute("cx", 318 + 3 * Math.sin(t * 25)); ball.setAttribute("cy", 180); ball.setAttribute("r", 9); ball.setAttribute("opacity", 1); }
      else if (t < 2.2) { var u = (t - 1.2); ball.setAttribute("cx", 318 + 352 * u); ball.setAttribute("opacity", 0.12 + 0.2 * Math.abs(Math.sin(u * 9))); }
      else if (t < 4.2) { var w = (t - 2.2) / 2; ball.setAttribute("opacity", 1); ball.setAttribute("cx", 670 + 90 * w); ball.setAttribute("cy", 181 + 15 * w); ball.setAttribute("r", 9 + 13 * w); }
      else { hillEnd(); running = false; return; }
      follow("hill-scroll", +ball.getAttribute("cx"), 250, 650);
      requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  });

  /* 4b. the rulebooks */
  function rule(hh) {
    $("rule-hh").setAttribute("aria-pressed", hh ? "true" : "false"); $("rule-t").setAttribute("aria-pressed", hh ? "false" : "true");
    $("bar-s").style.width = hh ? "100%" : "2%"; $("bar-l").style.width = hh ? "2%" : "100%";
    $("bar-st").textContent = hh ? S.bar_fav : S.bar_dis; $("bar-lt").textContent = hh ? S.bar_dis : S.bar_fav;
    $("r-rule").innerHTML = hh ? S.r4_hh : S.r4_t;
  }
  $("rule-hh").addEventListener("click", function () { rule(true); }); $("rule-t").addEventListener("click", function () { rule(false); }); rule(true);
})();
</script>
</body>
</html>
"""

JS_KEYS = ["r1", "r1z", "r1m0", "r1m1", "r1m2", "r3", "r3s", "v0", "v1", "v2", "v3", "km", "bar_fav", "bar_dis", "r4_hh", "r4_t", "dec", "thou"]
def fr_typo(v):
    """Narrow no-break space before ? ! ; % and no-break space before : (French rules)."""
    v = re.sub(r" ([?!;%])", "\u202f\\1", v)
    return re.sub(r" :", "\u00a0:", v)

T["fr"] = {k: fr_typo(v) for k, v in T["fr"].items()}
T["fr"]["thou"] = "\u202f"
for L, t in T.items():
    html = TEMPLATE.replace("%%CSS%%", CSS + EXTRA_CSS).replace("%%STRINGS%%", json.dumps({k: t[k] for k in JS_KEYS}, ensure_ascii=False))
    html = re.sub(r"\{\{(\w+)\}\}", lambda m: t[m.group(1)], html)
    name = "imagine.html" if L == "en" else "imagine.fr.html"
    open(os.path.join(HERE, name), "w", encoding="utf-8").write(html)
    print("wrote", name, len(html))
