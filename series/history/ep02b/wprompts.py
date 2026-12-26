Q=" Smooth natural slow motion, stable faces and hands, cinematic painterly animated film, steady camera."
I=lambda n:f'out/{n}.png'
V={k:(I(a),p+Q) for k,(a,p) in {
'table':('table_2',"A Yemeni family sits around a big steaming tray of rice and meat. They smile, talk and nod to each other, a man reaches his hand to the food, the little boy moves, steam rises and curls, coloured sunlight shimmers on the wall. Very slow push in."),
'epic':('epic_f',"A huge gathering in a canyon at dusk: people walk between many campfires, flames flicker, smoke drifts upward, cattle move slowly. Slow aerial push forward."),
'valley':('valley_1',"Long-horned cattle graze and swing their tails in a green valley, two herders walk forward beside them, the stream sparkles and flows, grass and trees sway in the wind. Slow push forward."),
'alone':('alone_f',"Static camera, locked frame. Exactly four people, a boy, a woman and a man carrying a small child, walk slowly side by side across a dry plateau, clothes and hair moving in the wind, their cow walks beside them, thin dust drifts past the cliffs."),
'meet':('meet_2',"An old man and an old woman shake hands warmly, smile and nod, the people behind wave their arms, the cow moves its head and ears, grass sways in the breeze."),
'feast':('feast_1',"People sit in a circle around a blazing campfire at night, flames flicker strongly, sparks fly up, the people laugh, talk and move their heads and hands, firelight dances on the cliffs. Slow push in."),
'place':('place_3',"An old man and a young woman gently lower a cattle skull into wet mud and press it firmly, their hands move slowly, hair and grass move in the wind."),
'why':('why_2',"People in cloaks stand hand in hand in blue moonlight before a ring of horned skulls, cloaks and hair move in the night wind, mist drifts slowly, moonlight shimmers. Slow push in."),
'flood':('flood_2',"Empty nature landscape, static camera, locked frame. Muddy brown water flows and ripples along the foot of the bank, light glitters on the water, clouds drift slowly across the sky. The old bones lie completely still in the bank. Nothing else moves, the canyon is deserted."),
'dig':('dig_1',"Two archaeologists gently brush soil from ancient bones, the brushes move back and forth, dust blows, they look at each other and smile."),
'zain':('zain_3',"A young Yemeni man smiles warmly at us, blinks and slightly nods, his red shawl and hair move in the morning wind, palm trees sway behind him."),
'top':('top_f',"View straight from above: a family around a big tray of rice and meat, hands reach in and take food, steam rises. The camera very slowly rises."),
'villages':('villages_2',"Mist drifts through green mountains around a stone village at sunrise, small people and sheep walk between the houses, grass moves in the wind. Slow push forward."),
}.items()}
