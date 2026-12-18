# PerSPective, issue 3: AI x Bollywood, by Aayush Kalia.
# Pictures for this issue live in perspective/issue-03/images/.
# Sources: Variety (Eros CEO and Aanand L Rai quotes), Tribune/Outlook/Deccan Herald (Dhanush statement, 1 Aug 2025
# re-release), Siasat/Pinkvilla (fans cheering), LiveLaw/Business Today/Bar & Bench/The Quint (Anil Kapoor order,
# 20 Sep 2023), Analytics India Magazine (Biren Ghose, Cypher 2023), Legal500/SCC Online/Hogan Lovells (Akira Nandan
# order, 23 Jan 2026), SCC Online/Bananaip (Vivek Oberoi, Jubin Nautiyal), LiveLaw (Arjun Kapoor, May 2026),
# ARY News (Kriti Sanon petition, Oct 2026).

NEWSLETTER = 'perspective'

ISSUE = {
    'number': 3,
    'volume': 1,
    'date_label': 'Sunday 20 December 2026',
    'date_short': '20 DEC 2026',
    'stamp': None,

    # Web page
    'kicker': 'AI × BOLLYWOOD',
    'title': 'Who owns the ending?',
    'page_meta': 'By Aayush Kalia.',
    'cover': 'images/cover-poster.jpg',
    'cover_alt': 'A retro hand-painted Bollywood-style poster of a heroic robot in a red cape holding giant golden '
                 'scissors aloft, a film strip swirling around it, a heart in the sunset behind, and the title THE HAPPY END',
    'cover_bg': '#1A2A8A',
    'reply_big': 'Which film ending would you let AI change, and which one would you protect?',
    'reply_small': 'Reply to the PerSPective mail and tell us.',

    # Email
    'subject': 'Who owns the ending? | PerSPective #3',
    'preheader': 'A studio used AI to give a famous Bollywood tragedy a happy ending. What it means for managers.',
    'intro_text': 'Our PGP2s are done with placements and our PGP1s are deep in end-term prep, so this time we kept it '
                  'light. Aayush Kalia looks at Bollywood, where AI has started rewriting endings and copying faces.',
    'email_kicker': 'AI × Bollywood',
    'email_headline': 'Who owns the ending?',
    'email_teaser': 'Last year, a studio used AI to give one of Bollywood’s best loved tragedies a happy ending, '
                    'without asking the people who made it. The fans cheered, the makers were furious, and the stars '
                    'ran to court. Here is what that means for future managers.',
    'email_byline': 'Written by Aayush Kalia',
    'button': 'Read the article',
    'email_reply_small': 'Reply to this mail and tell us.',
}

BODY = [
    ('p', 'If AI could rewrite one ending, most of us would pick the same one: the last answer we gave in an interview.'),
    ('p', 'Bollywood picked something bolder. Last year, a studio used AI to rewrite the ending of one of its best loved films, without asking the people who made it. The question it left behind is one every manager will face soon: when AI can change anything, who gets to decide what changes?'),
    ('h2', '2023: the star owns the face'),
    ('p', 'The first big fight was over faces, not films. In September 2023, Anil Kapoor went to the Delhi High Court because his face, voice and even his “jhakaas” were being copied and sold without him. The court restrained 16 entities from using his “name, likeness, image, voice” and noted that AI was making this kind of misuse easier.'),
    ('p', 'The industry itself was hopeful. At a conference that year, Technicolor’s India head Biren Ghose predicted that stars would one day own their digital avatars and license them through their managers, like any other asset.'),
    ('p', 'So the rules looked simple. Your face is yours. Our films are ours. Everyone stays in their lane.'),
    ('h2', '2025: the studio owns the ending'),
    ('p', 'Bollywood has a proud tradition of killing the hero in the last ten minutes, so the audience can cry all the way to the parking lot. Raanjhanaa did exactly that in 2013, and audiences loved it for it. Then, on 1 August 2025, Eros International re-released the Tamil version with an AI-made happy ending, where the hero opens his eyes. Not with a doctor. With AI.'),
    ('fig', 'images/ai-surgeon.jpg', 'A robot in green surgical scrubs presses glowing defibrillator paddles onto a film reel lying on a hospital bed, while a heart monitor shows a heartbeat spike', 'Not with a doctor. With AI.'),
    ('p', 'Nobody asked the director. Aanand L Rai said it “sets a deeply troubling precedent” and called it “a breach of the very idea of authorship.” Dhanush, the lead actor, said it had “completely disturbed” him, and that it went ahead despite his clear objection.'),
    ('p', 'Eros did not back down. Its CEO Pradeep Dwivedi called it “a human-directed reinterpretation using AI as a tool, akin to VFX, editing, or colour grading enhancements,” and pointed out that the original film remains untouched.'),
    ('p', 'And the audience? In some theatres, people whistled and clapped when the hero woke up. Every Indian family has one uncle who walks out of a sad film asking why the hero could not just move to Canada. For one evening, that uncle won. So the studio, the creators and the customers each wanted something different, and each one had a point.'),
    ('fig', 'images/uncle-meme.jpg', 'Two cartoon panels of the same moustached uncle in a cinema. In 2013 he sobs into a handkerchief with popcorn spilled on his lap. After an arrow labelled AI ending, in 2025 he stands on his seat cheering and whistling as popcorn flies', 'The uncle, before and after.'),
    ('h2', '2026: everyone runs to court'),
    ('p', 'This year, the trickle became a queue. In January, the Delhi High Court stopped an AI-made film that used a young actor’s likeness without permission, noting that the very existence of the film showed his identity had commercial value. Orders followed for Vivek Oberoi, singer Jubin Nautiyal, Arjun Kapoor and more. In October, Kriti Sanon filed her own petition.'),
    ('p', 'If you are a Bollywood star in 2026, you need a manager, a stylist and a lawyer who specialises in your own face.'),
    ('h2', 'Next: the licensed twin'),
    ('p', 'The faces stars are protecting are about to become their most valuable product. Scan once, license a digital twin for ads and dubbing, and the fight shifts from “stop copying me” to “who signs off on what my copy does?”'),
    ('h2', 'This is not just a Bollywood problem'),
    ('p', 'The same thing can happen in any office. A developer ships a feature, a marketing team crafts a campaign, and a few weeks later leadership uses AI to change it overnight, without telling the people who built it. Nobody broke a rule. Somebody still broke trust.'),
    ('fig', 'images/ai-director.jpg', 'A robot in a beret and sunglasses lounges in a director’s chair with a megaphone on a film set at night, next to a clapperboard reading CLIMAX, TAKE 2, while a second director’s chair lies tipped over with a script on the floor', 'Climax, take 2. The original director was not consulted.'),
    ('h2', 'What managers can take from this'),
    ('point', '01', 'Old contracts do not cover new tools', 'Eros saw a legal right. Rai saw a breach of trust. Both were reading agreements written long before AI could rewrite a climax. If your contracts are older than ChatGPT, read them again.'),
    ('point', '02', 'Customers and creators can want opposite things', 'The fans cheered. The makers felt betrayed. Anyone whose case competition deck was “improved” by a teammate at 3 am knows that feeling. Before you press “generate”, decide whose trust you can least afford to lose.'),
    ('point', '03', 'Treat identity as an asset with a licence, not a free input', 'A face, a voice or a catchphrase has a price, and the courts are now saying so clearly. Pay for it, or leave it alone.'),
    ('quote', '“This alternate ending has stripped the film of its very soul.”', 'Dhanush, lead actor, Raanjhanaa'),
    ('end', 'Before you let AI fix the ending, ask who wrote the beginning.\n\nTHE END. (Director approved.)'),
]
