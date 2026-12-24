# DiSPatch, issue 4 (news of 9 to 23 December 2026).
# Each story: tag, headline, what happened, why it matters, an optional note, sources.
# Pictures for this issue live in dispatch/issue-04/images/.
# Sources: only verified primary sources or reputed outlets (editor's rule). Hiring-report story dropped as a repeat
# of issues 1 and 2; RBI responsible-AI guidance dropped as close to issue 3's RBI story.
# Before sending: check whether MeitY has published its AI consultation paper (expected around 24 December), and
# whether Meta has met MeitY or changed its WhatsApp policy.

NEWSLETTER = 'dispatch'

ISSUE = {'number': 4,
 'volume': 1,
 'date_label': '24 December 2026',
 'date_short': '24 DEC 2026',
 'period': 'fortnight',
 'stamp': None,
 'launch_intro': False,
 'theme': 'festive',
 'title': 'The fortnight in AI: the agents move in, and the gatekeepers push back',
 'page_meta': 'A six-minute read, compiled by Amal Francis and Aayush Kalia.',
 'cover': 'images/cover-festive.jpg',
 'cover_alt': 'A red sleigh flying over a snowy city at night, pulled by small white robots with rocket boosters, '
              'while a robot in a red Santa-style hat ticks off a to-do list on a tablet as parcels, shopping bags '
              'and phones spill from its sack',
 'cover_bg': '#0B1530',
 'subject': 'DiSPatch #4: WhatsApp shuts out rival AI, Google’s $1B fine',
 'preheader': 'Plus AI that calls shops for you, the 8.1x gap at work, Nvidia’s wild week and India’s draft AI '
              'rules.',
 'email_kicker': 'This fortnight’s AI news by Amal Francis and Aayush Kalia, about a six-minute read.',
 'email_headline': 'Meta locks rival AI out of WhatsApp, and India wants answers',
 'email_teaser': 'Also in this issue: OpenAI and Google launch AI that clicks and calls for you, the gap between top '
                 'and typical companies hits 8.1x, Google’s record $1 billion fine, Nvidia’s wild week and India’s '
                 'draft AI rules.',
 'try': 'Give an AI agent one small errand over the break, such as shortlisting three trains or flights for a trip, '
        'but stop before it pays. Then check every step it took: which sites it used, what it assumed about you and '
        'where it would have spent your money. Write down one thing you would never let it do alone.'}

NUMBERS = [('8.1x', 'AI output per person at the top 10% of companies, compared with typical ones'),
 ('$1B', 'Google’s record fine for switching on Gemini for children'),
 ('$17B', 'loan Anthropic is reportedly seeking to buy Nvidia chips'),
 ('$250B', 'valuation DeepSeek is reportedly aiming for when it lists')]

STORIES = [{'num': '01',
  'tag': 'INDIA · COMPETITION',
  'short': 'WhatsApp shuts out rival AI',
  'headline': 'Meta shuts rival AI out of WhatsApp, then brings its own to India',
  'body': 'On 14 December, general-purpose AI assistants from other companies, such as the agent start-up Instinct, '
          'lost access to WhatsApp in India and most other markets. Two days later, Meta launched its own agent, '
          'Muse, in India on iOS and inside WhatsApp, with nearly 20 local partners including Zomato, Swiggy, '
          'Blinkit, MakeMyTrip and Practo. On 18 December, the IT ministry said it would summon Meta to explain the '
          '“restrictive” policy. Britain’s competition regulator has already told Meta to let rival agents back in '
          'while it investigates.',
  'why': 'Whoever owns the chat app can decide which AI agents reach India’s 500 million WhatsApp users. Brands and '
         'start-ups should not build their whole customer journey on one platform they do not control.',
  'pic': {'label': 'PICTURE FOR THIS STORY',
          'desc': 'A bouncer at the WhatsApp door',
          'file': 'images/meme-bouncer.jpg',
          'alt': 'Cartoon of a rainy night outside a club with a glowing green chat-bubble sign, where a bouncer '
                 'robot with a clipboard keeps a queue of sad wet robots behind a velvet rope, one holding a sign '
                 'saying please, while waving a robot in a tuxedo through the VIP door. Caption: Rival AI, you are '
                 'not on the list.'},
  'sources': [('Reuters (via The Star)',
               'https://www.thestar.com.my/tech/tech-news/2026/12/16/meta-launches-muse-ai-agent-in-india-days-after-booting-rival-agents-off-whatsapp'),
              ('ANI',
               'https://www.aninews.in/news/business/meity-to-summon-meta-over-whatsapp-restrictions-on-rival-ai-assistants20261218204103/'),
              ('YourStory', 'https://yourstory.com/ai-story/meta-muse-ai-agent-india-shopping-task-tools')]},
 {'num': '02',
  'tag': 'AGENTS',
  'short': 'AI that clicks and calls for you',
  'headline': 'OpenAI and Google launch AI that clicks and calls for you',
  'body': 'On 14 December, OpenAI launched Skydive, which lets some paid ChatGPT users on Macs control the computer '
          'by talking to it, more than 10 times faster than its earlier tools. The same day, Google launched a free '
          'Gemini agent in four countries that can call businesses for quotes or bookings, buy with Google Pay and '
          'keep working after the phone is locked. Calls and purchases work only in the US for now.',
  'why': 'These tools now take actions such as calls and payments. Before staff use them at work, managers should '
         'decide what an agent may click, buy or say for the company, and who checks its work.',
  'pic': {'label': 'PICTURE FOR THIS STORY',
          'desc': 'An AI agent working the phones',
          'file': 'images/agent-calls.jpg',
          'alt': 'Cartoon of a panicking robot in a shirt and tie at a desk, holding red phone receivers to both '
                 'ears and in both hands with another phone on its head, next to sticky notes reading quote, booking '
                 'and in stock. Caption: Your new assistant, on hold with five shops at once.'},
  'sources': [('CNBC',
               'https://www.cnbc.com/2026/12/14/openai-rolls-out-skydive-lets-users-control-computer-by-talking-to-it.html'),
              ('Bloomberg Government',
               'https://news.bgov.com/artificial-intelligence/google-launches-gemini-ai-agent-to-compete-with-meta-openai'),
              ('VentureBeat',
               'https://venturebeat.com/technology/openai-launches-gpt-6-3-astra-with-native-audio-video-perception-and-24-hour-persistent-mode')]},
 {'num': '03',
  'tag': 'WORKPLACE',
  'short': 'Top firms use 8.1x more AI',
  'headline': 'The AI gap between leading and typical companies grew to 8.1x',
  'body': 'OpenAI’s Enterprise Signals report of 15 December says typical companies more than doubled their AI use '
          'in 2026. The top 10% pulled further ahead, though: in November their staff produced 8.1 times as much AI '
          'output per person as staff at typical firms, up from 4.9 times in May. Agents, rather than chat windows, '
          'now produce most of this work.',
  'why': 'Managers should track how much real work their teams hand to AI, as well as how many people have logins, '
         'and learn from their heaviest users.',
  'note': 'The figures cover only OpenAI’s own business customers, and they count AI output, which is a rough '
          'measure of how much work AI does.',
  'pic': {'label': 'CHART FOR THIS STORY',
          'desc': 'The gap between top and typical companies',
          'file': 'images/gap-chart.jpg',
          'alt': 'Bar chart of AI output per person at the top 10% of OpenAI’s business customers compared with '
                 'typical ones: 4.9 times in May 2026 and 8.1 times in November 2026'},
  'sources': [('OpenAI', 'https://openai.com/index/enterprise-ai-in-2027/'),
              ('OpenAI Enterprise Signals', 'https://openai.com/signals/b2b/')]},
 {'num': '04',
  'tag': 'MARKETS',
  'short': 'Nvidia’s wild week',
  'headline': 'Nvidia swings wildly as Anthropic seeks a $17B chip loan',
  'body': 'Nvidia fell to a one-year low on 16 December, then jumped almost 12% the next day, its best day since '
          'Jensen Huang returned as chief executive, after Commerce Secretary Howard Lutnick defended the '
          'government’s handling of Nvidia’s chip sales to China. Bloomberg reported that Anthropic is in early '
          'talks with Goldman Sachs, Apollo and Blackstone to borrow about $17 billion for Nvidia chips, the first '
          'deal under a $500 billion financing plan Nvidia announced in August.',
  'why': 'The AI build-out now runs on borrowed money as well as cash. Finance teams should ask who carries the loss '
         'if chips lose value faster than the loans are repaid.',
  'sources': [('Fortune',
               'https://fortune.com/2026/12/18/lutnick-jensen-huang-nvidia-rally-congress-epstein-veto-override-trump/'),
              ('CNN', 'https://edition.cnn.com/2026/12/17/investing/dow-nvidia-lutnick-stocks'),
              ('Bloomberg Government',
               'https://news.bgov.com/delaware-brief/anthropic-seeks-17-billion-debt-deal-to-buy-nvidia-chips-1')]},
 {'num': '05',
  'tag': 'LAW · PRIVACY',
  'short': 'Google’s $1B fine over kids’ AI',
  'headline': 'Google pays a record $1 billion for switching on Gemini for children',
  'body': 'On 16 December, Google agreed to pay $1 billion to settle US Federal Trade Commission charges that it '
          'turned on its Gemini chatbot by default for children under 13 without telling parents or getting their '
          'consent. It is the largest penalty ever under the US children’s privacy law. Google must also give '
          'children a version of Search without AI chat modes, and let parents and schools switch AI features off. '
          'Google did not admit wrongdoing.',
  'why': 'Switching a feature on by default is a product decision with legal risk. Product and marketing teams '
         'should check where AI is turned on for users who never asked for it, especially young users.',
  'sources': [('Fortune',
               'https://fortune.com/2026/12/16/what-is-the-google-ftc-1-billion-settlement-coppa-gemini-ai-mode-schools/'),
              ('MediaPost',
               'https://www.mediapost.com/publications/article/420161/ftc-fines-google-1b-over-gemini-chatbot-for-child.html')]},
 {'num': '06',
  'tag': 'INDIA · REGULATION',
  'short': 'India’s draft AI rules',
  'headline': 'India’s draft AI rules say companies cannot blame the machine',
  'body': 'A draft of the IT ministry’s AI consultation paper, reported by ThePrint on 11 December, sets out 15 '
          'principles for a future AI law and 34 questions for the public. It proposes protection for people who '
          'report AI risks, says companies cannot blame AI’s unpredictable nature for harm, and leaves open whether '
          'the IndiaAI Safety Institute should do more than advise. Promised in October “within a month”, the final '
          'paper is still awaited.',
  'why': 'Every company that builds or uses AI in India will be affected. Legal, risk and product teams should read '
         'the paper when it is published and send their views during the consultation.',
  'sources': [('ThePrint',
               'https://theprint.in/india/governance/draft-paper-on-ai-regulation-govt-body-may-gather-intel-firms-cant-blame-ais-probabilistic-nature/3124298/'),
              ('ThePrint (October)',
               'https://theprint.in/india/governance/india-steps-up-ai-regulation-push-with-consultation-paper-likely-next-month-deepfakes-safety-in-focus/3065386/')]},
 {'num': '07',
  'tag': 'SECURITY',
  'short': 'The best AI needs an application form',
  'headline': 'OpenAI’s most powerful new models are only for customers it approves',
  'body': 'On 21 December, OpenAI released GPT-6.2 Cyber, which it calls its strongest model for finding exploits '
          'and patching bugs, but only to customers who apply and are accepted into a selective security program, '
          'and through Amazon Bedrock. It also launched GPT-Ada, the first model in a new Voyager program for a '
          'small group of chosen companies and research groups. OpenAI told Fortune it released 51 models in 2026, '
          'almost one a week.',
  'why': 'The best AI may now go to vetted customers first. Security and IT teams should find out what access their '
         'company would qualify for, before competitors do.',
  'sources': [('Fortune',
               'https://fortune.com/2026/12/21/openai-debuts-gpt-6-2-cyber-and-gpt-ada-bringing-its-model-release-count-to-over-50-for-the-year/')]},
 {'num': '08',
  'tag': 'FINANCE',
  'short': 'DeepSeek eyes a $250B listing',
  'headline': 'China’s DeepSeek aims for a $250 billion stock-market listing',
  'body': 'DeepSeek, the Chinese AI start-up known for low-cost models, is aiming for a valuation of about $250 '
          'billion when it lists on Shanghai’s STAR Market, Reuters reported on 10 December, citing people familiar '
          'with the plan. It hopes to file by 6 February 2027 and list around mid-2027. That is almost three times '
          'the valuation of about $90 billion at which it raised money in October.',
  'why': 'With Anthropic already listed and DeepSeek next, investors will soon compare AI labs on published numbers. '
         'DeepSeek’s finances are not yet public, so watch what its filing shows.',
  'sources': [('South China Morning Post',
               'https://scmp.com/tech/article/3377612/chinese-ai-champion-deepseek-said-target-us250-billion-valuation-shanghai-ipo'),
              ('Fast Company',
               'https://fastcompany.com/91656171/deepseek-stock-listing-ipo-date-near-ai-startup-eyes-2027-report')]},
 {'num': '09',
  'tag': 'INDIA · LANGUAGES',
  'short': 'Search in 22 Indian languages',
  'headline': 'BharatGen releases a free AI search model for 22 Indian languages',
  'body': 'On 16 December, at Techfest at IIT Bombay, BharatGen released Param 2 Embedding 1B, an open model that '
          'finds text by meaning across English and all 22 scheduled Indian languages. A question typed in one '
          'language can find documents written in another. The model is free for commercial use under an open '
          'licence and small enough to run on a single GPU.',
  'why': 'Companies serving customers in Indian languages can build search, support bots and document tools without '
         'paying per query. Test it against paid tools before the next product budget.',
  'sources': [('Dataquest',
               'https://www.dqindia.com/data-and-ai/bharatgen-launches-open-weight-ai-model-for-multilingual-search-12920636'),
              ('Analytics India Magazine',
               'https://analyticsindiamag.com/ai-news/bharatgen-launches-142b-parameter-embedding-model-for-search-across-23-languages')]}]
