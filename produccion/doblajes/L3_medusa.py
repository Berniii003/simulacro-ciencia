TITULO = dict(
 en="The Raft of the Medusa: It Wasn't Hunger That Killed Them",
 la="La balsa de la Medusa: no los mató el hambre")
DESC = dict(en="""France, 1816. The frigate Medusa runs aground, there aren't enough boats, and you get the raft: 147 people on 20 × 7 meters. Thirteen days later, 15 are left. We count the dead night by night and find something almost nobody mentions: nearly two out of three died in the first 48 hours, before hunger or thirst could kill anyone.

How we did the math: 20 missing after the first night and 60 to 65 after the second (Savigny and Corréard's account) add up to about 85 of the 132 deaths on the raft, 64%. Space: 20 × 7 = 140 m² for 147 people. Rescued: 15 of 147 on the raft (10%) and 3 of 17 on the frigate (18%).
What isn't certain: the figures vary slightly by source, and almost everything we know about the raft comes from two survivors who sided with the officers.

Sources:
· J.-B. H. Savigny and A. Corréard, "Narrative of a Voyage to Senegal in 1816" — Project Gutenberg no. 11772
· The Siècle, episode 36: the wreck of the Medusa — thesiecle.com/episode36
· French frigate Méduse (1810), Hugues Duroy de Chaumareys and The Raft of the Medusa (Wikipedia, with their references)
· Royal Museums Greenwich: plan of the raft of the Medusa

Chapters:
0:00 Intro
0:24 Four ships
1:14 The trap
2:05 Six boats
2:55 The Machine
3:50 The first night
4:42 Doing the math
5:02 Day four
6:01 Fifteen
6:24 A sail
6:57 The seventeen
7:55 The tiny dot

#history #shipwreck #medusa #louvre""")
LA = {}
_CAMBIOS = [("No viajáis solos", "No viajan solos"), ("Haced cuentas", "Hagan cuentas"), ("remolcaros", "remolcarlos"), ("te dicen", "les dicen"), ("sois treinta", "son treinta"),
            ("os ha quemado", "les quemó"), ("Hacéis una torre", "Hacen una torre"), ("Gritáis", "Gritan"), ("Os tumbáis", "Se acuestan"), ("vuestros nombres", "sus nombres"),
            ("Lo tenéis casi encima", "Lo tienen casi encima"), ("que dejasteis atrás", "que dejaron atrás"), ("la soltaron a propósito", "la soltaron a propósito"), ("Encuentran unos dientes", "Encuentran unos dientes")]
import guiones as _g
for _i, (_, _t) in enumerate(_g.MEDUSA["lines"]):
    _n = _t
    for _a, _b in _CAMBIOS: _n = _n.replace(_a, _b)
    if _n != _t: LA[_i] = _n
LA.update({15: "Delante hay una trampa que sale en todos los mapas: el banco de Arguin. Kilómetros de arena escondida bajo el agua.",
 23: "Tirarlos son cuarenta y dos toneladas menos. El capitán no quiere.",
 82: "Resulta que la Medusa no se hundió. Seguía ahí semanas después, tumbada en la arena."})
EN = """See this rope? It's the only thing keeping you alive.
At one end are the boats, with the captain and the governor. At the other end is you, on a raft, with a hundred and forty-six more people.
In a little while, someone is going to let go of it.
Thirteen days later, a ship finds the raft. Fifteen are left.
Everyone thinks the others were killed by hunger and thirst.
Today we're counting the dead, night by night. And the numbers say otherwise.
France, June seventeenth, eighteen sixteen. You board a beautiful frigate: the Medusa.
She's going to Senegal, in Africa, with about four hundred people aboard. Soldiers, sailors, families, and a governor in a huge hurry.
You're not traveling alone. Four ships leave together, to help each other if anything goes wrong.
But look who's in charge of yours. His name is Chaumareys.
He's noble, he's loyal to the king, and he's barely sailed in about twenty years.
He didn't get the job for handling ships. He got it for being one of them.
And he trusts a passenger, a man named Richefort, who says he knows this coast.
The officers protest. The captain lets him set the course.
The Medusa is the fastest, so she leaves the other three behind. Goodbye, help.
Ahead lies a trap that's on every map: the Bank of Arguin. Miles and miles of sand hidden under the water.
To avoid it, you have to spot a cape. It seems that what they saw, and accepted, was a cloud.
July second. The water changes color. Seaweed shows up, and fish from the shallows.
An officer drops the sounding line, a rope with a weight, to measure the depth. It should be enormous. It's a hundred and eight feet.
The captain orders a turn. Too late.
It's past three in the afternoon, sunny, with a calm sea. And the frigate drives into the sand.
The worst part is the timing. She's run aground at the highest tide. The water won't rise any further to lift her off.
There's one solution: lighten the ship. She carries fourteen cannons, about three tons each.
Throw them overboard, and that's forty-two tons gone. The captain won't lose them.
And the ship sinks a little deeper into the mud.
Now count the boats. There are only six. They hold about two hundred and fifty people, out of four hundred.
The coast is about thirty miles away. So there's a sensible plan: there and back. Two trips, and everyone's ashore.
For everything else, using masts and planks, the carpenters build a huge raft.
Sixty-five feet long by twenty-three wide. The crew calls it the Machine.
But on the night of the fourth, a storm hits, and the hull starts breaking.
Panic spreads. No more two trips: everyone has to leave, right now.
Places are handed out. In the boats: the officers, the governor, and his family.
On the raft, mostly soldiers. A hundred and forty-six men, and one woman.
Seventeen would rather stay on the ship. Everyone thinks they're crazy. Remember them.
You put one foot on the raft, and the raft sinks.
Not completely. It floats just below the surface, and the water is up to your waist.
Fifteen hundred square feet, for a hundred and forty-seven people. About ten each, and no way to sit down.
And the food? A sack with twenty-five pounds of biscuit, which fell in the sea and is now a salty paste.
Six barrels of wine. Two small barrels of water. No oars, no map, no anchor.
Don't worry, they tell you. The boats will tow you to the coast.
The six line up and start to pull. People shout: long live the king!
But the raft is too heavy, and the current drags it out to sea. The people in the boats start looking at each other.
And then the rope falls into the water.
At first you think it broke. You wait for them to come back. The boats get smaller, and disappear.
According to two survivors, Savigny and Corréard, they let go on purpose. The governor's boat carried fewer than forty. It had room for fifty.
First night. The sea rises, and nobody can see a thing.
The gaps between the logs open and close with every wave. Get a leg in there, and it's not coming out.
At dawn, twenty are missing.
Second night. Another storm, a worse one. Everyone wants to be in the center, because at the edges the sea takes you.
A group of soldiers thinks they're going to die, and opens a barrel of wine. On an empty stomach, with no sleep.
Someone starts cutting the ropes that hold the raft together. The officers draw their sabers. And in the dark, waist-deep in water, a battle breaks out.
In the middle of the fight, the only woman and her husband are thrown overboard.
Corréard ties on a rope, jumps, and pulls her out. A carpenter saves the husband.
Even on the worst night, someone risks their life for a stranger.
The sun comes up. More than sixty people are missing.
And the two water barrels are at the bottom of the sea. Only one of wine is left.
Stop for a second and do the math. Two nights have gone by. Just two.
About eighty-five people are gone. In total, a hundred and thirty-two will die.
Nearly two out of three deaths come in the first forty-eight hours. Nobody starves to death that fast.
What killed them was lack of space, fear, wine, and darkness.
Hunger comes later. By day four they've been chewing on belts and straps.
And some do what nobody wants to talk about: they eat from the dead. Many officers refuse at first. Almost all of them give in.
Don't judge them too quickly. You haven't spent four days out there yet.
And suddenly, a gift. A school of flying fish gets trapped between the logs. About two hundred.
They're tiny. There's almost nothing each. But tonight there's dinner, and some give thanks on their knees.
It didn't last. Another fight. The next day, there are thirty of you.
The salt water has burned the skin off your legs. Hardly anyone can stand.
Twenty-seven left. And here comes the hardest decision in this story.
Twelve are in very bad shape. The others work out how much wine is left, and how long it will last.
They meet, they vote, and they let them fall into the sea. Among them is the woman they had saved.
The fifteen who remain gain six days of wine. Then they throw the weapons overboard, so they'll never use them again. They keep a single saber.
From that day on, the world becomes tiny.
A lemon turns up, just one, and they almost fight over it. They find a few cloves of garlic. A little bottle of tooth cleaner: one drop on the tongue, and it feels like luxury.
And one morning, a white butterfly lands on the sail.
A butterfly. On the open sea. Someone looks at it hungrily. The others defend it: if there are butterflies, there's land.
July seventeenth. An officer points at the horizon. There's a ship.
You make a human tower so that one man can wave a cloth from the very top. You shout for half an hour.
The ship gets smaller. And disappears.
You lie down under the sail to wait for the end. Someone suggests carving your names on a plank.
Two hours later, one man steps into the light and starts shaking. He can't get the words out. It's almost on top of you.
It's the Argus, one of the three ships you left behind. Fifteen climb aboard. Five will die very soon after.
And the seventeen crazy ones who stayed on the frigate?
It turns out the Medusa didn't sink. She was still there weeks later, half lying on the sand.
When someone finally went to look, more than fifty days had passed. Twelve had left on another raft, and were never heard from again. Three were still alive.
Put it on a scale. From the raft, fifteen out of a hundred and forty-seven made it back: one in ten.
On the doomed ship, three out of seventeen: almost one in five.
And in the boats, the vast majority survived. That's why I think the mistake that killed them wasn't the sand. It was breaking the two-trip plan.
The captain was tried in eighteen seventeen. He was facing the death penalty.
He was convicted of bad navigation, and of leaving before his people. For abandoning the raft, he was acquitted. Three years in prison.
And a warning: almost everything we know about the raft was written by two of the men who won the fights.
To them, the soldiers were the villains. The soldiers never got to tell their side.
Their book was a scandal. And a painter not yet thirty, Géricault, became obsessed with it.
He talked to the survivors, had a model of the raft built, and painted a canvas sixteen feet by twenty-three.
Today it hangs in the Louvre. And if you get very close, there's a tiny dot on the horizon. It's the Argus.
He painted exactly that moment: when they still don't know if they've been seen.
Would you have made it out? Your best card wasn't being strong. It was a spot in the center, not touching the wine, and having someone to hold on to you at night.
Or staying on the ship, with the crazy ones.
On the next trip, you get to choose: five moments in history.
You wouldn't last a day in any of them. And in one, what kills you is drinking a glass of water."""
