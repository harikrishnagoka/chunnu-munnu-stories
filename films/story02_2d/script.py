# (id, who, Telugu, English, pause_before) | ("hold", id, seconds)
# who: a Ammamma, c Chunnu, m Munnu, r Bujji (rabbit), l lion, e Grandpa Elephant
S = [
 ("hold", "hook", 2.0),
 ("l1", "c", "అమ్మమ్మా, ఈ రోజు ఏ కథ చెప్తావు?", "Ammamma, which story will you tell today?", 0.0),
 ("l2", "m", "సింహం కథ కావాలి!", "We want a lion story!", 0.3),
 ("l3", "a", "సరే, ఈ రోజు తెలివైన కుందేలు, గర్వం ఉన్న సింహం కథ చెప్తా.", "Okay, today I'll tell you about a clever rabbit and a proud lion.", 0.4),
 ("hold", "title", 3.8),
 ("l4", "a", "అనగనగా ఒక పెద్ద అడవి. ఆ అడవిలో ఒక బలమైన సింహం ఉండేది.", "Once upon a time there was a big forest. In it lived a mighty lion.", 0.3),
 ("l5", "a", "దానికి చాలా గర్వం. రోజూ వేటకు వెళ్ళి, కనిపించిన జంతువునల్లా పట్టేసేది.", "It was very proud. Every day it went hunting and caught every animal it saw.", 0.4),
 ("hold", "roar1", 1.4),
 ("l6", "l", "ఈ అడవికి రాజును నేనే! నాకు అడ్డు ఎవరూ లేరు!", "I am the king of this forest! No one can stop me!", 0.0),
 ("l7", "a", "జంతువులన్నీ భయపడిపోయాయి. ఒక రోజు అవన్నీ ఒక పెద్ద చెట్టు కింద కలిశాయి.", "All the animals were frightened. One day they all met under a big tree.", 0.4),
 ("l8", "e", "ఇలా అయితే అడవిలో ఎవరూ మిగలరు. సింహంతో మాట్లాడదాం.", "At this rate no one will be left in the forest. Let's talk to the lion.", 0.4),
 ("l9", "e", "మహారాజా! మీరు వేటకు రావద్దు. రోజుకు ఒక జంతువు మీ దగ్గరకే వస్తుంది.", "Your Majesty! Please don't go hunting. Every day, one animal will come to you.", 0.5),
 ("l10", "l", "హ్మ్... సరే! కానీ ఒక్క రోజు ఆలస్యమైనా, అందరినీ పట్టేస్తా!", "Hmm... fine! But if you're late even one day, I'll catch you all!", 0.4),
 ("l11", "m", "అమ్మో! నాకు భయమేస్తోంది అమ్మమ్మా!", "Oh no! I'm scared, Ammamma!", 0.4),
 ("l12", "a", "భయపడకు నాన్నా. ఒక రోజు బుజ్జి అనే చిన్న కుందేలు వంతు వచ్చింది.", "Don't be scared, dear. One day it was the turn of a little rabbit named Bujji.", 0.3),
 ("l13", "r", "నేను చిన్నదాన్నే, కానీ నాకు బుర్ర ఉంది! ఒక ఉపాయం ఆలోచిస్తా.", "I'm small, but I have a brain! I'll think of a plan.", 0.4),
 ("l14", "a", "బుజ్జి కావాలనే నెమ్మదిగా, ఆడుతూ పాడుతూ నడిచింది. దారిలో ఒక పాత బావి కనిపించింది.", "Bujji walked slowly on purpose, playing and singing. On the way she saw an old well.", 0.4),
 ("l15", "r", "ఆహా! బావి నీళ్ళలో నా బొమ్మ కనిపిస్తోంది!", "Aha! I can see myself in the water of the well!", 0.3),
 ("hold", "idea", 2.2),
 ("l16", "a", "సాయంత్రం అయ్యాక బుజ్జి సింహం దగ్గరకు వెళ్ళింది. సింహానికి బాగా కోపం వచ్చింది.", "By evening Bujji reached the lion. The lion was furious.", 0.2),
 ("l17", "l", "ఇంత ఆలస్యమా?! ఇంత చిన్న కుందేలు నా ఆకలికి ఎలా సరిపోతుంది?", "So late?! How can a tiny rabbit fill my hungry tummy?", 0.3),
 ("l18", "r", "మహారాజా, క్షమించండి! దారిలో ఇంకో సింహం నన్ను ఆపేసింది. అదే ఈ అడవికి రాజునని చెప్పింది!", "Your Majesty, I'm sorry! Another lion stopped me on the way. It said it is the king of this forest!", 0.3),
 ("l19", "l", "ఏమిటీ?! నా అడవిలో ఇంకో రాజా? ఎక్కడున్నాడు వాడు? చూపించు!", "What?! Another king in my forest? Where is he? Show me!", 0.3),
 ("l20", "c", "ఇప్పుడు బుజ్జి ఏం చేస్తుంది?", "What will Bujji do now?", 0.4),
 ("l21", "m", "మీరైతే ఏం చేస్తారు? ఆలోచించండి!", "What would you do? Think about it!", 0.3),
 ("hold", "think", 3.2),
 ("l22", "a", "బుజ్జి సింహాన్ని ఆ పాత బావి దగ్గరకు తీసుకెళ్ళింది.", "Bujji led the lion to the old well.", 0.2),
 ("l23", "r", "మహారాజా, వాడు ఈ బావిలోనే దాక్కున్నాడు. లోపలికి చూడండి!", "Your Majesty, he's hiding inside this well. Look inside!", 0.3),
 ("l24", "a", "సింహం బావిలోకి తొంగి చూసింది. నీళ్ళలో దాని బొమ్మే కనిపించింది.", "The lion peeped into the well. It saw its own reflection in the water.", 0.3),
 ("hold", "roar2", 2.0),
 ("l25", "a", "సింహం గర్జిస్తే, బావిలోంచి కూడా గర్జన వినిపించింది!", "When the lion roared, a roar came right back from the well!", 0.2),
 ("l26", "l", "ఓహో! నాకే ఎదురు గర్జిస్తావా? ఆగు, నీ పని చెప్తా!", "Oho! You dare roar back at me? Just wait, I'll get you!", 0.3),
 ("l27", "a", "కోపంతో సింహం బావిలోకి దూకేసింది!", "In a rage, the lion jumped into the well!", 0.3),
 ("hold", "splash", 1.8),
 ("l28", "a", "తడిసి ముద్దయిన సింహం ఎలాగో బయటికి వచ్చి, సిగ్గుతో అడవి వదిలి పారిపోయింది!", "Soaking wet, the lion somehow scrambled out and ran away from the forest in shame!", 0.2),
 ("l29", "e", "హుర్రే! బుజ్జి మనందరినీ కాపాడింది!", "Hooray! Bujji saved us all!", 0.3),
 ("hold", "party", 2.0),
 ("l30", "c", "హహ్హా! చిన్న కుందేలు పెద్ద సింహాన్ని ఓడించింది!", "Haha! The little rabbit beat the big lion!", 0.3),
 ("l31", "m", "అమ్మమ్మా, ఈ కథలో నీతి ఏంటి?", "Ammamma, what's the lesson of this story?", 0.4),
 ("l32", "a", "బలం కన్నా బుద్ధి గొప్పది. ఇంకా, గర్వం ఎప్పటికైనా ఓడిపోతుంది.", "Brains are greater than strength. And pride always loses in the end.", 0.4),
 ("l33", "a", "ఇక కళ్ళు మూసుకోండి. గుడ్ నైట్!", "Now close your eyes. Good night!", 0.4),
 ("l34", "c", "గుడ్ నైట్ అమ్మమ్మా!", "Good night, Ammamma!", 0.3),
 ("l35", "m", "మళ్ళీ కథ వినడానికి సబ్‌స్క్రైబ్ చేయండి!", "Subscribe to hear the next story!", 0.4),
 ("hold", "end", 3.0),
]
if __name__ == '__main__':
    import json; json.dump(S, open('voice/script.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    md = ['# సింహం, కుందేలు (The Clever Rabbit and the Lion) — script', '', '| id | who | Telugu | English |', '|---|---|---|---|']
    md += [f'| {s[0]} | {s[1]} | {s[2]} | {s[3]} |' for s in S if s[0] != 'hold']
    open(r'C:/Claude/Drive/Chunnu Munnu Channel/12-Stories/02-kundelu-simham/script.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    print(len([s for s in S if s[0] != 'hold']), 'lines')
