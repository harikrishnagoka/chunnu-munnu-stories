# (id, who, Telugu, English, pause_before) | ("hold", id, seconds)
# who: a Ammamma, c Chunnu, m Munnu, k Chinni (crow, girl), u Chitti (squirrel, boy)
S = [
 ("hold", "hook", 2.0),
 ("l1", "m", "అమ్మమ్మా, బయట చాలా ఎండగా ఉంది కదా!", "Ammamma, it's so hot outside!", 0.0),
 ("l2", "c", "ఎండ కథ ఏదైనా చెప్పు అమ్మమ్మా!", "Tell us a story about a hot day, Ammamma!", 0.3),
 ("l3", "a", "సరే, ఈ రోజు దాహం వేసిన తెలివైన కాకి కథ చెప్తా.", "Okay, today I'll tell you about a clever, thirsty crow.", 0.4),
 ("hold", "title", 3.8),
 ("l4", "a", "అనగనగా ఒక ఊరు. అది మండు వేసవి కాలం. చెరువులు, కాలువలు అన్నీ ఎండిపోయాయి.", "Once upon a time there was a village. It was the peak of summer. All the ponds and streams had dried up.", 0.3),
 ("l5", "a", "ఆ ఊళ్ళో చిన్ని అనే ఒక కాకి ఉండేది. దానికి చాలా దాహం వేసింది.", "In that village lived a crow named Chinni. She was very, very thirsty.", 0.4),
 ("l6", "k", "కావ్ కావ్! అబ్బా, ఎంత దాహం! ఒక్క చుక్క నీళ్ళైనా దొరికితే బాగుండు!", "Caw caw! Oh, I'm so thirsty! If only I could find one drop of water!", 0.3),
 ("l7", "a", "చిన్ని ఎగురుతూ ఎగురుతూ, చాలా దూరం వెతికింది. ఎక్కడా నీళ్ళు లేవు.", "Chinni flew and flew, searching far and wide. There was no water anywhere.", 0.4),
 ("hold", "fly", 2.0),
 ("l8", "a", "చివరికి ఒక తోటలో, చెట్టు కింద ఒక కుండ కనిపించింది.", "At last, in a garden, under a tree, she saw a pot.", 0.3),
 ("l9", "k", "ఆహా! కుండ! అందులో నీళ్ళు ఉంటాయేమో!", "Aha! A pot! Maybe there's water in it!", 0.2),
 ("l10", "a", "చిన్ని కుండలోకి తొంగి చూసింది. అడుగున కొంచెం నీళ్ళు ఉన్నాయి. కానీ దాని ముక్కు అందలేదు!", "Chinni peeped into the pot. There was a little water at the bottom. But her beak couldn't reach it!", 0.3),
 ("l11", "u", "హిహిహి! కాకమ్మా, నీ ముక్కు చిన్నది. నీకు నీళ్ళు అందవు!", "Hee hee! Crow, your beak is too short. You'll never reach the water!", 0.3),
 ("l12", "a", "అది చిట్టి అనే ఉడుత. చెట్టు మీద కూర్చుని నవ్వుతోంది.", "That was Chitti, a squirrel, laughing from the tree.", 0.3),
 ("l13", "a", "చిన్ని కుండను వంచడానికి ప్రయత్నించింది. కానీ కుండ చాలా బరువు. కదల్లేదు.", "Chinni tried to tip the pot over. But it was too heavy. It wouldn't move.", 0.4),
 ("l14", "c", "అయ్యో! ఇప్పుడు చిన్ని ఏం చేస్తుంది?", "Oh no! What will Chinni do now?", 0.4),
 ("l15", "m", "మీరైతే ఏం చేస్తారు? ఆలోచించండి!", "What would you do? Think about it!", 0.3),
 ("hold", "think", 3.2),
 ("l16", "a", "చిన్ని ఏడవలేదు. ప్రయత్నం ఆపలేదు. ప్రశాంతంగా చుట్టూ చూసింది.", "Chinni didn't cry. She didn't give up. She calmly looked around.", 0.2),
 ("l17", "a", "కుండ పక్కనే చిన్న చిన్న గులకరాళ్ళు కనిపించాయి.", "Right next to the pot, she saw lots of little pebbles.", 0.3),
 ("hold", "idea", 2.2),
 ("l18", "k", "ఉపాయం దొరికింది! ఒక్కొక్క రాయి కుండలో వేస్తా!", "I've got an idea! I'll drop the pebbles into the pot, one by one!", 0.2),
 ("l19", "a", "చిన్ని ఒక్కొక్క రాయి తెచ్చి, కుండలో వేసింది. మనం కూడా లెక్కపెడదాం!", "Chinni brought the pebbles one by one and dropped them in. Let's count with her!", 0.3),
 ("c1", "c", "ఇదిగో, ఒకటి!", "One!", 0.5),
 ("c2", "m", "రెండు!", "Two!", 0.7),
 ("c3", "c", "మూడు!", "Three!", 0.7),
 ("c4", "m", "నాలుగు!", "Four!", 0.7),
 ("c5", "c", "ఇదిగో, ఐదు!", "Five!", 0.7),
 ("l20", "a", "రాళ్ళు వేసిన కొద్దీ, నీళ్ళు పైకి, పైకి వచ్చాయి!", "With every pebble, the water rose higher and higher!", 0.4),
 ("l21", "u", "అరే! నీళ్ళు పైకి వస్తున్నాయి! ఎలా?!", "Whoa! The water is coming up! How?!", 0.3),
 ("l22", "a", "చివరికి నీళ్ళు కుండ అంచు దాకా వచ్చాయి. చిన్ని కడుపు నిండా నీళ్ళు తాగింది.", "At last the water reached the top of the pot. Chinni drank until she was full.", 0.3),
 ("hold", "drink", 2.0),
 ("l23", "k", "ఆహా, ఎంత చల్లగా ఉన్నాయి! చిట్టీ, నువ్వూ రా, కలిసి తాగుదాం!", "Ahh, so cool! Chitti, you come too, let's drink together!", 0.2),
 ("l24", "u", "క్షమించు చిన్నీ, నిన్ను చూసి నవ్వాను. నువ్వు చాలా తెలివైనదానివి!", "Sorry, Chinni, I laughed at you. You are so clever!", 0.3),
 ("hold", "party", 2.0),
 ("l25", "c", "హహ్హా! చిన్ని రాళ్ళతో నీళ్ళు పైకి తెచ్చింది!", "Haha! Chinni brought the water up with pebbles!", 0.3),
 ("l26", "m", "అమ్మమ్మా, ఈ కథలో నీతి ఏంటి?", "Ammamma, what's the lesson of this story?", 0.4),
 ("l27", "a", "కష్టం వచ్చినప్పుడు భయపడకూడదు. ప్రయత్నం ఆపకుండా, ఆలోచిస్తే దారి దొరుకుతుంది.", "When trouble comes, don't be afraid. Keep trying and think, and you will find a way.", 0.4),
 ("l28", "a", "ఇక కళ్ళు మూసుకోండి. గుడ్ నైట్!", "Now close your eyes. Good night!", 0.4),
 ("l29", "c", "గుడ్ నైట్ అమ్మమ్మా!", "Good night, Ammamma!", 0.3),
 ("l30", "m", "మళ్ళీ కథ వినడానికి సబ్‌స్క్రైబ్ చేయండి!", "Subscribe to hear the next story!", 0.4),
 ("hold", "end", 3.0),
]
if __name__ == '__main__':
    import json; json.dump(S, open('voice/script.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    md = ['# దాహం వేసిన కాకి (The Thirsty Crow) — script', '', '| id | who | Telugu | English |', '|---|---|---|---|']
    md += [f'| {s[0]} | {s[1]} | {s[2]} | {s[3]} |' for s in S if s[0] != 'hold']
    open(r'C:/Claude/Drive/Chunnu Munnu Channel/12-Stories/03-dahapu-kaaki/script.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print(len([s for s in S if s[0] != 'hold']), 'lines')
