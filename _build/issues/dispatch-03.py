# DiSPatch, issue 3. Merged from Amal's final draft and Claude's draft (news of 25 November to 8 December 2026).
# Each story: tag, headline, what happened, why it matters, an optional note, sources.
# Pictures for this issue live in dispatch/issue-03/images/.
# Sources: only verified primary sources or reputed outlets (editor's rule). Nvidia and EU-probe stories dropped as repeats.
# Before sending: check Bitcoin's latest price and any new statement on the encryption findings; the Poincaré claim.

NEWSLETTER = 'dispatch'

ISSUE = {'number': 3,
 'volume': 1,
 'date_label': '10 December 2026',
 'date_short': '10 DEC 2026',
 'period': 'fortnight',
 'stamp': None,
 'launch_intro': False,
 'title': 'The fortnight in AI: your money, your shopping and your next job',
 'page_meta': 'A six-minute read, compiled by Amal Francis and Aayush Kalia.',
 'cover': 'images/cover.jpg',
 'cover_alt': 'A giant glowing padlock with thin cracks running across it, floating above a night city of servers, '
              'while a small robot with a magnifying glass inspects one of the cracks',
 'cover_bg': '#0B1530',
 'subject': 'DiSPatch #3: AI scare sinks Bitcoin, OpenAI’s $45B burn',
 'preheader': 'Plus a $77.5B AI shopping week, the RBI’s AI kill switch, Anthropic’s pause and the DoorDash breach.',
 'email_kicker': 'This fortnight’s AI news, about a six-minute read.',
 'email_headline': 'Fears that AI could break encryption sink Bitcoin',
 'email_teaser': 'Also in this issue: AI steered almost $1 in every $4 spent online in Cyber Week, the RBI wants '
                 'kill switches on bank AI, Anthropic hits pause, OpenAI’s $45 billion bill and a Christmas market '
                 'undone by its own AI ads.',
 'try': 'Question one AI statistic. Pick a headline number from this issue, such as “28% of job cuts are due to AI”. '
        'Write down who measured it, what exactly it counts and what else could explain it. Then rewrite the '
        'sentence so it claims only what the evidence supports.'}

NUMBERS = [('$77.5B', 'Cyber Week online sales that AI tools and shopping agents influenced'),
 ('$40,953', 'Bitcoin’s low on 5 and 6 December, its lowest since January 2024'),
 ('$45B', 'cash OpenAI expects to burn this year, about 80% more than it planned'),
 ('28%', 'share of November’s US job cuts that employers linked to AI')]

STORIES = [{'num': '01',
  'tag': 'MARKETS',
  'short': 'Encryption fears sink Bitcoin',
  'headline': 'Fears that AI could break encryption push Bitcoin to its lowest since January 2024',
  'body': 'Bitcoin fell to $40,953 on the weekend of 5 and 6 December, its lowest since January 2024, and by 7 '
          'December had lost about 20% since 3 December. The slide followed Anthropic’s disclosure that its '
          'unreleased models helped design a theoretical attack on the maths behind some post-quantum encryption '
          'standards, and a 2 December call from three US security agencies to switch to new encryption faster, '
          'though they saw no immediate, widespread threat. Standard Chartered halved its end-2027 Bitcoin forecast '
          'to $100,000.',
  'why': 'Finance, risk and technology teams should note how fast a security finding moved asset prices, and start '
         'planning the move to encryption built to resist quantum computers and AI-assisted attacks.',
  'sources': [('Virginia Business',
               'https://virginiabusiness.com/bitcoin-steadies-near-3-year-low-ai-encryption-concerns/'),
              ('The Register', 'https://www.theregister.com/a/5314095'),
              ('CISA, NSA and ONCD (joint statement)',
               'https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities')]},
 {'num': '02',
  'tag': 'RETAIL',
  'short': 'AI steered $1 in every $4 online',
  'headline': 'AI steered almost $1 in every $4 spent online during Cyber Week',
  'body': 'Shoppers spent a record $352.4 billion online worldwide in Cyber Week (24 to 30 November), up 4.7%, and '
          'AI tools and shopping agents influenced $77.5 billion of it, Salesforce said on 3 December. One in five '
          'shoppers began inside an AI tool, and brands with their own shopping agents grew sales 69% faster. Adobe '
          'found that Black Friday visitors arriving from AI tools converted 68% better than other visitors.',
  'why': 'Marketing, e-commerce and sales teams should check how their products show up in AI answers, and plan '
         'stock and pricing for shoppers who arrive ready to buy.',
  'sources': [('Salesforce', 'https://www.salesforce.com/news/press-releases/2026/12/03/cyber-week-results-2026/'),
              ('CMSWire (Adobe data)',
               'https://www.cmswire.com/digital-experience/who-won-black-friday-conversions-ai-in-a-landslide/')]},
 {'num': '03',
  'tag': 'INDIA · BANKING',
  'short': 'RBI wants a kill switch on bank AI',
  'headline': 'The RBI tells lenders to keep a kill switch on their AI',
  'body': 'On 3 December, the Reserve Bank of India issued final guidance on how banks, NBFCs and other lenders must '
          'manage risks from their models, including AI. Lenders need a board-approved policy, a central list of '
          'every model and independent checks. Chatbots must tell customers they are AI and offer a human on '
          'request, and generative and agentic AI need kill switches. Lenders stay fully responsible for models '
          'bought from outside vendors.',
  'why': 'Risk, compliance and product teams in banking and fintech should list every AI tool in use, including '
         'pilots, and decide who can switch each one off.',
  'sources': [('Reserve Bank of India', 'https://rbi.org.in/scripts/Bs_viewcontent.aspx?Id=5240'),
              ('Swarajya',
               'https://swarajyamag.com/business/rbi-allows-foreign-banks-to-use-global-risk-management-frameworks-introduces-stricter-rules-for-generative-and-agentic-ai')]},
 {'num': '04',
  'tag': 'SAFETY',
  'short': 'Anthropic taps the brakes',
  'headline': 'Anthropic delays its next AI model by at least six weeks',
  'body': 'Anthropic chief executive Dario Amodei said on 30 November that the company has pushed back pretraining '
          'of its next model, the first big step in building it, from November to January. No incident triggered it, '
          'he said. Anthropic wants stronger safety and security first. It is moving more than 100 more staff to '
          'safety work, and for 14 days after its next big model is trained, nobody may use it to help build the one '
          'after.',
  'why': 'Top labs are rarely more than a few months apart, so six weeks is a real cost. The bigger idea is a speed '
         'limit on AI helping to build better AI, which Amodei wants written into law.',
  'pic': {'label': 'PICTURE FOR THIS STORY',
          'desc': 'An AI lab hits pause',
          'file': 'images/meme-pause.jpg',
          'alt': 'Cartoon of a robot at a computer whose screen shows a big pause symbol, while a calendar on the '
                 'wall has November crossed out and January circled'},
  'sources': [('YourStory',
               'https://yourstory.com/ai-story/anthropic-pushes-back-ai-model-launch-to-focus-on-safety'),
              ('Computerworld', 'https://www.computerworld.com/?p=4255101')]},
 {'num': '05',
  'tag': 'FINANCE',
  'short': 'OpenAI’s $45 billion bill',
  'headline': 'OpenAI is on track to burn $45 billion this year',
  'body': 'OpenAI expects to burn about $45 billion in cash in 2026, roughly 80% more than it planned, The '
          'Information reported on 1 December. Revenue is beating forecasts at about $35 billion, but spending on '
          'computing is rising faster. Its funding round has shrunk too: it is now trying to raise $20 billion at a '
          '$1.25 trillion valuation, down from $30 billion at $1.4 trillion.',
  'why': 'Growth that costs more than it earns works only while investors keep paying. Anthropic, which listed in '
         'November, made an operating loss of $567 million last quarter, against about $13.5 billion at OpenAI. '
         'OpenAI expects its revenue to triple next year.',
  'pic': {'label': 'CHART FOR THIS STORY',
          'desc': 'OpenAI’s revenue and cash burn',
          'file': 'images/openai-chart.jpg',
          'alt': 'Bar chart of OpenAI’s reported figures: in 2026, about $35 billion of revenue against $45 billion '
                 'of cash burn, up from a planned $25 billion; for 2027, a forecast of $105 billion of revenue and '
                 '$40 billion of cash burn'},
  'sources': [('Reuters (via The Star)',
               'https://www.thestar.com.my/tech/tech-news/2026/12/02/openai-expects-cash-burn-to-surge-to-45-billion-in-2026-the-information-reports'),
              ('The Next Web', 'https://thenextweb.com/news/openai-cash-burn-45-billion-2026-the-information'),
              ('TechSpot', 'https://techspot.com/news/114799-openai-reportedly-track-burn-45-billion-year-80.html')]},
 {'num': '06',
  'tag': 'MARKETING',
  'short': 'A Christmas market’s AI ads backfire',
  'headline': 'A Christmas market’s AI ads backfire, and every booking is refunded',
  'body': 'Kernow Christmas Market in Cornwall, England, advertised itself with AI-generated images of stalls under '
          'Christmas trees, garlands and glowing lights. Visitors found about five stalls in a bare warehouse, with '
          'buckets catching water from a leaking roof. The organiser cancelled all 2026 bookings and promised full '
          'refunds. The man who made the images called it “a lesson learned”.',
  'why': 'Treat AI visuals as promises to customers. If the real product cannot match the picture, the money saved '
         'on design is lost to refunds and reputation.',
  'sources': [('LBC', 'https://www.lbc.co.uk/article/christmas-market-cancel-ai-generated-ad-5HjdnYb_2/'),
              ('KTLA', 'https://ktla.com/news/nationworld/christmas-market-ai-advertising-fail/amp/')]},
 {'num': '07',
  'tag': 'INDIA',
  'short': 'Jio and Accenture’s $480M AI bet',
  'headline': 'Jio and Accenture bet $480 million on AI that runs businesses',
  'body': 'Jio Platforms and Accenture said on 2 December that they will each put $240 million into a new, equally '
          'owned company. It will build AI products that let large companies run more of their operations on their '
          'own, with people keeping oversight. The products will be tested first inside Reliance’s telecom, retail '
          'and energy businesses, then sold to companies in the US and Europe from 2027.',
  'why': 'An Indian group is exporting AI products, not just IT services. Reliance supplies giant businesses to test '
         'on, and Accenture brings the global clients. For future consultants and product managers, “autonomous '
         'operations” could be the next phrase in every client pitch.',
  'sources': [('Reuters (via The Star)',
               'https://www.thestar.com.my/tech/tech-news/2026/12/02/india039s-jio-accenture-to-form-480-million-enterprise-ai-venture'),
              ('Business Today',
               'https://www.businesstoday.in/latest/corporate/story/jio-accenture-to-invest-480-million-in-new-venture-to-bring-autonomous-operations-to-global-enterprises-570801-2026-12-02')]},
 {'num': '08',
  'tag': 'SECURITY',
  'short': 'DoorDash hackers used AI tools',
  'headline': 'DoorDash says hackers used AI tools, and 273.9 million emails surface',
  'body': 'DoorDash disclosed on 3 December that attackers used automated AI tools to exploit a flaw in its systems, '
          'taking names, email addresses, phone numbers and delivery addresses. It says passwords and payment cards '
          'were not exposed. On 7 December, breach-alert service Have I Been Pwned loaded 273.9 million unique email '
          'addresses linked to the theft. DoorDash has not said how many people were affected.',
  'why': 'Check how much customer data your firm keeps and who can reach it. AI tools let attackers probe systems '
         'faster and more cheaply, as our last PerSPective explained.',
  'sources': [('TechCrunch',
               'https://techcrunch.com/2026/12/07/doordash-data-breach-leaks-over-273m-users-addresses/'),
              ('BleepingComputer',
               'https://bleepingcomputer.com/news/security/doordash-hack-allegedly-exposed-274-million-email-addresses')]},
 {'num': '09',
  'tag': 'CAREERS',
  'short': 'AI job cuts reach consumer goods',
  'headline': 'AI-linked US job cuts jump, led by consumer goods and insurers',
  'body': 'Employers linked 20,992 planned US job cuts to AI in November, 28% of the 75,321 total and up from 1,265 '
          'in October, Challenger, Gray & Christmas reported on 3 December. The jump came from consumer-goods makers '
          'and insurers rather than tech: Procter & Gamble named AI among its reasons for shrinking its '
          'product-supply workforce by 20% to 30% by 2030. Closer home, students at the older IITs report fewer '
          'software roles this placement season.',
  'why': 'Consumer goods and insurance are big MBA recruiters. Challenger counts AI whenever a company mentions it, '
         'so a stated reason is not proof of cause, but the direction is clear.',
  'pic': {'label': 'PICTURE FOR THIS STORY',
          'desc': 'Placement season, 2026 edition',
          'file': 'images/meme-placements.jpg',
          'alt': 'Cartoon of a campus placement hall where a long queue of students waits at a nearly empty row of '
                 'company desks, while one desk with a robot sign has a huge crowd and a glowing salary board'},
  'sources': [('CFO Dive', 'https://www.cfodive.com/news/ai-related-job-cuts-resurge-november-layoffs/876337/'),
              ('HR Director (HCA)',
               'https://www.hcamag.com/us/specialization/recruitment/ai-job-cuts-near-21000-the-highest-monthly-total-since-may/600171'),
              ('The Wire (IIT placements)',
               'https://thewire.in/education/students-flag-fewer-tech-jobs-during-placements-in-iits')]},
 {'num': '10',
  'tag': 'MUSIC',
  'short': 'YouTube stops paying fully AI songs',
  'headline': 'YouTube stops paying subscription money to fully AI-made songs',
  'body': 'On 4 December, YouTube said it will exclude fully AI-generated tracks from music subscription payouts, so '
          'more of that money goes to human artists. Such tracks may still earn from ads. It is also extending its '
          'likeness-detection tool to find AI copies of an artist’s singing voice, and artists who opt in can ask '
          'for takedowns. Streaming service Deezer says up to 85% of streams on fully AI tracks in 2025 were '
          'fraudulent.',
  'why': 'Platforms are deciding who gets paid for AI content. Media and brand teams should check usage rights and '
         'fraud controls before building on it.',
  'sources': [('YouTube', 'https://blog.youtube/news-and-events/youtube-ai-music-artist-protections/'),
              ('Music Business Worldwide',
               'https://www.musicbusinessworldwide.com/youtube-is-cutting-fully-ai-generated-tracks-out-of-its-subscription-payouts-and-launching-a-tool-to-detect-ai-clones-of-artists-singing-voices/')]},
 {'num': '11',
  'tag': 'HEALTHCARE',
  'short': 'A CEO tests his AI drug on himself',
  'headline': 'A drug company boss took the first dose of his AI-designed painkiller',
  'body': 'Insilico Medicine said on 2 December that its founder and chief executive, Alex Zhavoronkov, was the only '
          'volunteer in the first human test of ISM9528, a non-opioid painkiller designed with the company’s AI '
          'tools. He took rising doses over nine days in Abu Dhabi. The drug reached a human within four months of '
          'being picked as a candidate, which is unusually fast.',
  'why': 'Drug makers are betting big on AI design: the same week, Gilead and Lilly each signed AI drug deals worth '
         'over $1 billion in potential payments. One volunteer proves little, but speed is what investors are paying '
         'for.',
  'sources': [('Insilico Medicine',
               'https://en.prnasia.com/releases/global/establishing-local-r-d-loop-in-abu-dhabi-insilico-medicine-completes-first-in-human-dosing-for-ism9528-558991.shtml'),
              ('Genesis Molecular AI (Gilead deal)',
               'https://www.genesis.ml/news/genesis-molecular-ai-expands-strategic-collaboration-with-gilead-sciences-to-advance-ai-driven-drug-discovery'),
              ('Biolojic Design (Lilly deal)',
               'https://www.biospace.com/press-releases/biolojic-design-announces-multi-target-collaboration-with-lilly-to-discover-and-develop-multibody-therapeutics-using-biolojics-ai-driven-design-platform')]}]
