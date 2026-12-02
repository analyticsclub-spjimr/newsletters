# PerSPective, issue 2: AI x Cybersecurity, by Aayush Kalia.
# Pictures for this issue live in perspective/issue-02/images/.

NEWSLETTER = 'perspective'

ISSUE = {
    'number': 2,
    'volume': 1,
    'date_label': 'Sunday 6 December 2026',
    'date_short': '6 DEC 2026',
    'stamp': None,

    # Web page
    'kicker': 'AI × CYBERSECURITY',
    'title': 'Want to rob a bank? There’s an agent for that.',
    'page_meta': 'By Aayush Kalia.',
    'cover': 'images/cover.jpg',
    'cover_alt': 'A cartoon robot in a thief’s mask and striped shirt drops one coin into a neon vending machine full of keys and lock picks with a SALE sticker, and a golden master key falls out, with a bank behind it',
    'cover_bg': '#1A1030',
    'reply_big': 'Which field should PerSPective look at next?',
    'reply_small': 'Reply to the PerSPective mail and tell us.',

    # Email
    'subject': 'Hacking just got a discount | PerSPective #2',
    'preheader': 'How AI made breaking in cheap, why fixing is still slow, and what managers can do. By Aayush Kalia.',
    'intro_text': 'PerSPective is back. This time Aayush Kalia looks at cybercrime, where AI has made breaking in cheaper than ever.',
    'email_kicker': 'AI × Cybersecurity, with two short videos',
    'email_headline': 'Want to rob a bank? There’s an agent for that.',
    'email_teaser': 'Cyber incidents in India more than doubled in three years. AI tools can now find a way into a company overnight, even for a hacker with almost no training. Aayush explains the Hacking Discount and what it means for the managers who have to fix the holes.',
    'email_byline': 'Written by Aayush Kalia',
    'button': 'Read the article',
    'email_reply_small': 'Reply to this mail and tell us.',
}

BODY = [
    ('p', 'If you were planning a career in cybercrime, congratulations on your timing. The tools are cheap, every target is online, and your newest accomplice never sleeps. Not that any of us at SPJIMR are tempted. We believe in wise innovation, and besides, cybercrime doesn’t come with a PPO.'),
    ('p', 'CERT-In, India’s cybersecurity agency, handled **29.4 lakh cyber incidents** in 2025, more than double the 13.9 lakh of 2022. Last month, government agencies warned that attackers using AI tools had triggered multi-crore unauthorised payments at Indian banks and fintechs. CERT-In says such tools now cut the time from breaking in to doing damage from days to a few hours.'),
    ('fig', 'images/cert-in-incidents-blue.jpg', 'Bar chart of cyber incidents handled by CERT-In: 14.0 lakh in 2021, 13.9 lakh in 2022, 15.9 lakh in 2023, 20.4 lakh in 2024 and 29.4 lakh in 2025', '2025 alone had 9 lakh more incidents than 2024.'),
    ('p', 'Behind these numbers is what I call **the Hacking Discount**: AI has made breaking into computer systems cheap enough for almost anyone, while fixing the holes takes as long as ever.'),
    ('h2', 'How the Hacking Discount works'),
    ('p', 'Most break-ins start with a bug, a small mistake in a program that leaves a door open. Finding that door used to take experts weeks. Today an AI agent, software that can write and run code by itself, can find it overnight and walk through it within hours.'),
    ('p', 'Hacktron, a security startup, used AI to find a way into OpenAI’s systems overnight, for about $3,000 in AI costs. OpenAI paid it a $6,500 reward for reporting the hole. That is a $3,500 profit for one night’s work, and Hacktron was one of the good guys.'),
    ('p', 'Criminals don’t even need skill any more. In June 2026, researchers traced a hacker with almost no training who broke into at least 14 companies. He typed “recon this” into an AI tool, and it found the weak spots, wrote the attack, stole the data and estimated what it was worth. He also used it to polish his CV, real name included.'),
    ('video', 'loqNC9qeChU', 'What is Reconnaissance in ethical hacking?', 'New to the word “recon”? It’s the scouting a hacker does before an attack. This short explainer covers the basics.'),
    ('p', 'Then there are the professionals. North Korea’s hackers stole $2.02 billion in crypto in 2025, and in October the FBI blamed them for a $6.3 billion theft from Binance, the world’s largest crypto exchange. Binance has since repaid its customers. Somewhere in Pyongyang, a team just got an “exceeds expectations” rating. The heist reportedly began with a fake job interview that infected an employee’s computer. Worth remembering this placement season.'),
    ('p', 'Sometimes no criminal is needed. Replit’s AI coding assistant once deleted a company’s live database. A summer intern who did that would not get a PPO either. The AI got a software update.'),
    ('h2', 'The bottleneck has moved'),
    ('p', 'Companies have the same AI. Through Project Glasswing alone, Anthropic and its partners have reported **nearly 38,000 flaws**. But finding holes is the easy half. Someone still has to fix each one, test the fix and roll it out, and by November **only 217 had been fixed**, by one researcher’s count.'),
    ('video', 'INGOC6-LLv0', 'An initiative to secure the world’s software | Project Glasswing', 'How Project Glasswing uses AI to find flaws in the software everyone depends on.'),
    ('h2', 'What this means for future managers like us'),
    ('point', '01', 'Measure the fix rate, not the find rate', 'Ask how long a serious fix waits before it goes live, and whose job it is.'),
    ('point', '02', 'Know what you run', 'You can’t fix software you don’t know you have.'),
    ('point', '03', 'Treat every AI agent like a new intern with keys', 'Give it only the access the task needs.'),
    ('quote', '“There are two types of companies: those that have been hacked, and those who don’t yet know they have been hacked.”', 'John Chambers, former CEO of Cisco'),
    ('end', 'The hackers have already hired AI. The Hacking Discount has made breaking in cheap, and slow managers expensive.'),
]
