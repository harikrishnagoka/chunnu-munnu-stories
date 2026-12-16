# 30 s Short. who: a Ammamma (narrator), r Ramu (woodcutter), g Nadi Devata (river goddess), m Munnu
S = [
 ("l1", "a", "పేద కట్టెలవాడు రాము గొడ్డలి, నదిలో పడిపోయింది!", "Poor woodcutter Ramu's axe fell into the river!", 0.15),
 ("l2", "r", "అయ్యో! నా ఒక్కగానొక్క గొడ్డలి పోయింది!", "Oh no! My only axe is gone!", 0.2),
 ("l3", "a", "నీళ్ళలోంచి నదీ దేవత బంగారు గొడ్డలితో వచ్చింది.", "Out of the water came the river goddess, with a golden axe.", 0.25),
 ("l4", "g", "రామూ, ఇదేనా నీ గొడ్డలి?", "Ramu, is this your axe?", 0.15),
 ("l5", "r", "కాదమ్మా, అది నాది కాదు.", "No, mother, that's not mine.", 0.15),
 ("l6", "g", "మరి ఈ వెండి గొడ్డలి?", "Then this silver axe?", 0.15),
 ("l7", "r", "అదీ నాది కాదు. నాది పాత ఇనప గొడ్డలి.", "Not that either. Mine is an old iron axe.", 0.15),
 ("l8", "g", "నీ నిజాయితీ నాకు నచ్చింది. మూడు గొడ్డళ్ళూ నీకే!", "I love your honesty. All three axes are yours!", 0.2),
 ("l9", "m", "నిజం చెబితే, మంచే జరుగుతుంది!", "Tell the truth, and good things happen!", 0.2),
 ("hold", "end", 0.8),
]
if __name__ == '__main__':
    import json; json.dump(S, open('voice/script.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    md = ['# బంగారు గొడ్డలి (The Honest Woodcutter) — 30 s Short script', '', '| id | who | Telugu | English |', '|---|---|---|---|']
    md += [f'| {s[0]} | {s[1]} | {s[2]} | {s[3]} |' for s in S if s[0] != 'hold']
    open(r'C:/Claude/Drive/Chunnu Munnu Channel/12-Stories/06-bangaru-goddali/script.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
