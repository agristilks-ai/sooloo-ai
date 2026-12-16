# Second batch of guides (Dec 2026). Original text; topics follow a common beginner→builder path.
def add(guide):
    P=lambda t:f'<span class="prompt">{t}</span>'
    T=lambda t:f'<div class="tip"><p>{t}</p></div>'
    # ---------- LEVEL 1 ----------
    guide('set-up-claude',1,'Set up Claude in 10 minutes','The few settings worth changing on a fresh account, so every answer fits you better.',5,f'''
<p>A fresh Claude account works fine, but it doesn't know anything about you. Ten minutes of setup saves you from repeating yourself in every chat.</p>
<h2>1. Tell it who you are</h2><p>In Settings you can add a few lines about yourself and how you like answers. Keep it short and practical:</p>
{P('I run a small café. I am not technical. Answer in plain words, short first, details only if I ask.')}
<h2>2. Turn on memory, if you want it</h2><p>With memory on, Claude can keep useful facts between chats, so you don't explain your business every time. You can see and edit what it keeps, and switch it off whenever you like.</p>
<h2>3. Use Projects for big topics</h2><p>A Project is a folder with its own files and instructions. Make one for each big area: "My shop", "Job search", "Wedding". Everything inside starts with the right background.</p>
<h2>4. Install the apps</h2><p>Use Claude on your phone for quick questions and on your computer for longer work. Your chats are the same everywhere.</p>
{T('Don\'t put passwords, card numbers or ID numbers into your profile, chats or files. Claude doesn\'t need them.')}''')
    guide('small-habits',1,'12 small habits of people who get great answers','Tiny changes that make Claude noticeably more useful, day to day.',8,f'''
<p>None of these need any skill. They just change how you talk to it.</p>
<ol><li><strong>Start with the goal.</strong> "I want to…" before "Write…".</li>
<li><strong>Paste the real thing.</strong> The actual email, menu or error, not your summary of it.</li>
<li><strong>Say the reader.</strong> Customer, boss, child, investor.</li>
<li><strong>Say the length.</strong> "In 5 lines" is a gift to both of you.</li>
<li><strong>Ask for options.</strong> "Give me 3 versions, different in tone."</li>
<li><strong>Pick and push.</strong> "Number 2, but warmer."</li>
<li><strong>Ask it to ask.</strong> "What do you need to know first?"</li>
<li><strong>Ask for the downside.</strong> "What could go wrong with this plan?"</li>
<li><strong>Check facts.</strong> "Where does that number come from?"</li>
<li><strong>Use voice.</strong> Talking is faster than typing for long explanations.</li>
<li><strong>Save what works.</strong> Keep your best prompts in a note and reuse them.</li>
<li><strong>New topic, new chat.</strong> Long chats get slower and hit limits sooner.</li></ol>
{T('Pick two habits this week. When they feel automatic, add two more.')}''')
    guide('free-certificate',1,'Get a free Claude certificate','Anthropic, the company behind Claude, runs free online courses with certificates.',4,f'''
<p>You don't need to pay for a course to learn Claude properly. Anthropic has its own free learning platform, called Anthropic Academy.</p>
<h2>What you get</h2><ul><li>Short, self-paced courses with videos and quizzes.</li><li>Tracks for everyone, not only programmers: from basic AI skills to building with Claude.</li><li>A certificate when you finish a course, which you can add to LinkedIn or your CV.</li></ul>
<h2>How to start</h2><ol><li>Go to <a href="https://anthropic.skilljar.com" rel="noopener">anthropic.skilljar.com</a>.</li><li>Create a free account with your email.</li><li>Start with the beginner course, then pick the track that fits you.</li></ol>
{T('A certificate is nice, but the habit is what counts. After each lesson, try the idea on one real task from your own week.')}''')
    guide('teach-someone',1,'How to teach a parent (or anyone) to use Claude','A simple way to get a non-technical person started without overwhelming them.',6,f'''
<p>The fastest way to lose someone is to explain AI. The fastest way to win them is to solve one of their real problems in front of them.</p>
<h2>Step 1: Start with their problem</h2><p>Ask what annoys them this week. A letter from the bank, a recipe for guests, a hard email to a neighbour.</p>
<h2>Step 2: Let them type (or talk)</h2><p>Install the app on their phone and let them ask in their own words. Voice input helps a lot.</p>
{P('I got this letter from my bank. Explain in simple words what they want from me and what I should do. [photo of the letter]')}
<h2>Step 3: Teach only three rules</h2><ul><li>Talk to it like a person.</li><li>If the answer is wrong, say what to change.</li><li>For money, health and legal things, double-check with a real source.</li></ul>
<h2>Step 4: Leave a note</h2><p>Write three example questions on paper next to their phone. Next week, ask what they used it for.</p>''')
    guide('claude-app-tour',1,'A tour of the Claude app','Chats, files, projects, voice and the things Claude can make for you, in one page.',7,f'''
<p>Claude is more than a chat box. Here is what the app can do, in plain words.</p>
<ul><li><strong>Chat:</strong> ask, explain, write, plan, check.</li>
<li><strong>Files and photos:</strong> drop in a PDF, a spreadsheet or a photo and ask about it.</li>
<li><strong>Projects:</strong> folders with their own files and instructions for big topics.</li>
<li><strong>Voice:</strong> talk instead of typing, handy on the go.</li>
<li><strong>Things it builds:</strong> documents, slide decks, spreadsheets, designs, small apps and dashboards you can keep, edit and share.</li>
<li><strong>Connections:</strong> link apps like your email or calendar so Claude can read what it needs (see the Connectors guide).</li>
<li><strong>Bigger tasks:</strong> Claude can work through longer jobs step by step and come back with a finished result.</li></ul>
{P('Make me a one-page plan for opening a small food stall, as a document I can share.')}
{T('Not sure if Claude can do something? Just ask it: "Can you make this as a spreadsheet?"')}''')
    guide('ask-for-more',1,'Ask for more than you think','Most people ask for too little. Eight bigger prompts to copy and try.',7,f'''
<p>People ask Claude for a sentence when it could give them a plan, a draft and a checklist at once. Be ambitious.</p>
{P('Here is my business idea. Write the one-page plan, the first 10 steps, the biggest risks, and the cheapest way to test it this month.')}
{P('Act as my editor. Rewrite this text, then list every change you made and why.')}
{P('Plan my week: here are my tasks and deadlines. Put them in order, block the time, and tell me what to drop.')}
{P('I am preparing for a job interview for [role]. Ask me the 10 hardest questions one by one and grade my answers.')}
{P('Turn these messy notes into a clean document with headings, a summary at the top and next steps at the end.')}
{P('Compare these three offers in a table: price, what is included, catches, and which you would pick for me and why.')}
{P('Teach me [topic] in 7 short lessons. Start lesson 1 now and quiz me at the end.')}
{P('Find what is missing in this plan. Be blunt.')}''')
    guide('skimmable-answers',1,'Make every answer easy to skim','Stop scrolling through walls of text. One instruction fixes it.',4,f'''
<p>Long answers are often a sign that Claude doesn't know what you need. Tell it how you like to read.</p>
<h2>Per question</h2>{P('Answer first in one sentence. Then at most 5 bullet points. Details only if I ask.')}
<h2>For every chat</h2><p>Put a short version in your profile preferences in Settings, so you don't have to repeat it:</p>
{P('Lead with the answer. Short paragraphs. Use bullet points only for lists. No filler.')}
{T('Want the opposite for a specific task? Just say "give me the full version" in that chat.')}''')
    # ---------- LEVEL 2 ----------
    guide('choose-model',2,'Which Claude model should you use?','A plain guide to picking between the bigger and the faster models.',5,f'''
<p>Claude comes in several models. You can switch between them in the app.</p>
<ul><li><strong>Opus 5.5:</strong> the strongest for hard, long or important work: plans, analysis, tricky writing, coding.</li>
<li><strong>Sonnet 5.5:</strong> a great everyday choice, fast and capable.</li>
<li><strong>Haiku 5.5:</strong> the quickest, for simple questions and short tasks.</li></ul>
<h2>A simple rule</h2><p>Start with the everyday model. If the answer feels shallow or misses the point, switch to the strongest model and ask again.</p>
{T('Which models you see depends on your plan. Model names change over time; the idea of "bigger for hard work, faster for simple work" stays.')}''')
    guide('make-designs',2,'Make posters, pages and app screens with Claude','Describe a design in words and get something you can edit and share.',6,f'''
<p>Claude can make visual designs: posters, flyers, landing pages, app screens. You describe it, Claude builds it, and you change it by asking.</p>
{P('Make a poster for a Sunday pancake brunch at my café. Warm colours, big date and time, price at the bottom. A4.')}
<h2>How to get a good design</h2><ul><li><strong>Say where it will be used:</strong> Instagram post, A4 print, phone screen.</li>
<li><strong>Give the must-haves:</strong> text, date, price, contact.</li>
<li><strong>Describe the feel:</strong> "calm and minimal", "bold and loud", "like a vintage label".</li>
<li><strong>Change one thing at a time:</strong> "bigger title", "less text", "darker background".</li></ul>
{T('Use your own logo and photos, or ask for something original. Don\'t ask it to copy another brand\'s design.')}''')
    guide('privacy',2,'Keep your chats private and safe','Simple rules for what to share, and the settings worth knowing.',6,f'''
<p>Claude is useful because you give it real information. Some information should never go in.</p>
<h2>Never paste</h2><ul><li>Passwords, PINs, one-time codes.</li><li>Full card or bank account numbers.</li><li>ID or passport numbers.</li><li>Other people's private details without a good reason.</li></ul>
<h2>Fine with a little care</h2><ul><li>Business documents: remove names or numbers that don't matter for the question.</li><li>Health or money questions: describe the situation, leave out identifiers.</li></ul>
<h2>Settings to look at</h2><p>Open the privacy and memory settings in your account. There you can see what Claude remembers, delete it, turn memory off, and check how your chats are used.</p>
{T('At work, follow your company\'s rules. If you are not sure, ask before pasting company data (see "Using Claude at work").')}''')
    guide('sound-human',2,'Make Claude sound like a person, not a robot','Fix the stiff, over-polished AI tone with a few clear instructions.',6,f'''
<p>AI text often sounds the same: big words, lots of praise, three adjectives in a row. Readers notice. You can fix most of it in one message.</p>
{P('Rewrite this the way I would say it to a friend. Short sentences. No buzzwords like "unlock", "seamless" or "game-changer". No exclamation marks.')}
<h2>Give it your own voice</h2><p>Paste two or three texts you wrote yourself and add:</p>
{P('This is how I write. Match this style: sentence length, words I use, how direct I am.')}
<h2>Cut, don't add</h2><p>Ask: "Make it 30% shorter without losing anything important." Shorter almost always sounds more human.</p>
{T('Always read it out loud before you send it. If you wouldn\'t say it, change it.')}''')
    guide('claude-skills',2,'Your first Claude Skill','Teach Claude a task once, and it does it your way every time.',6,f'''
<p>A Skill is a saved set of instructions for one kind of task: how you write invoices, how you format a weekly report, how your Instagram captions should look. Once saved, Claude uses it whenever that task comes up.</p>
<h2>The easy way to make one</h2><ol><li>Do the task with Claude once, until the result is exactly how you like it.</li><li>Then ask:</li></ol>
{P('Turn what we just did into a Skill: the steps, the rules, and an example of a good result.')}
<p>Claude writes the Skill and offers to save it. From then on, you just say "make this week's report".</p>
<h2>Good first Skills</h2><ul><li>Your email reply style.</li><li>A recipe card or menu format.</li><li>Social media captions with your hashtags and tone.</li><li>A checklist you follow every week.</li></ul>
{T('Keep each Skill to one job. Five small Skills work better than one giant one.')}''')
    # ---------- LEVEL 3 ----------
    guide('claude-explore',3,'Claude Explore and profiles','Browse tools other people built with Claude, make your own copy, and claim a profile.',6,f'''
<p>Explore is a page in Claude where you can find small apps and dashboards people built by describing them to Claude: calculators, trackers, planners.</p>
<h2>What you can do</h2><ul><li><strong>Browse:</strong> open <a href="https://claude.ai/explore" rel="noopener">claude.ai/explore</a> and look around.</li>
<li><strong>Make your own:</strong> copy something you like into your account and ask Claude to change it for you.</li>
<li><strong>Profiles:</strong> on the Ultra plan you can claim a username and a profile page that shows what you built. In some regions, such as the EU and UK, profiles can't be made public.</li></ul>
<h2>Be careful what you share</h2><p>Anything you add to a public page can be seen and copied by others, and copies can stay in their accounts even if you delete yours. Don't publish anything with private data.</p>
{T('Explore was in beta when this guide was written (December 2026), so details may change.')}''')
    guide('dashboards-and-motion',3,'Dashboards and short animations from plain words','Turn numbers into a live dashboard, or an idea into a short animated clip.',7,f'''
<p>Claude can turn data into a dashboard you can keep and share, and turn an idea into a short motion piece.</p>
<h2>Dashboards</h2><p>Give it the numbers (a spreadsheet, a CSV export, or a connected app) and say what you want to watch:</p>
{P('Here are my café sales for 3 months. Make a dashboard: daily sales, best 5 products, busiest hours, and a weekly trend.')}
<p>Then ask for changes: "add last year for comparison", "show only weekends".</p>
<h2>Short animations</h2><p>Describe the clip: length, format, what moves, what text appears and when.</p>
{P('Make a 10-second vertical animation for Instagram: our logo appears, then "Open Sundays 9–14" slides in, warm colours.')}
{T('Start small: one chart or one 10-second clip. Get it right, then add more.')}''')
    guide('connectors',3,'Connect Claude to your apps','Let Claude read your email, calendar or files, so you stop copy-pasting.',7,f'''
<p>Connectors link Claude to apps you already use, such as email, calendars, cloud drives and work tools. Then Claude can look things up itself.</p>
<h2>What it makes possible</h2>{P('What meetings do I have this week, and which emails do I still need to answer before them?')}
{P('Find the last invoice from my supplier in my email and put the amounts in a table.')}
<h2>How to start</h2><ol><li>Open the connectors or integrations area in Claude's settings.</li><li>Pick an app and sign in to it. You choose what Claude may access.</li><li>Ask a question that needs that app.</li></ol>
{T('Connect only what you need, and remove connections you no longer use. Claude should ask before it sends, deletes or posts anything for you.')}''')
    guide('switch-from-chatgpt',3,'Switch from ChatGPT to Claude without starting over','Bring what your old assistant knows about you into Claude in a few minutes.',5,f'''
<p>Claude has a memory import tool. It gives you a prompt to run in your old assistant, and you paste the answer back into Claude.</p>
<h2>Steps</h2><ol><li>In Claude, open <a href="https://claude.ai/import-memory" rel="noopener">claude.ai/import-memory</a> (or find "Import memory" in Settings → Capabilities).</li>
<li>Copy the prompt Claude shows you.</li><li>Paste it into ChatGPT (or Gemini, Copilot…) and copy the answer.</li><li>Paste that answer back into Claude and add it to memory.</li></ol>
<h2>What doesn't move by itself</h2><p>Files and folders from your old assistant's projects. Download what you need and upload it into a Claude Project.</p>
{T('Read the imported text before you save it, and delete anything you don\'t want Claude to remember.')}''')
    # ---------- LEVEL 4 ----------
    guide('claude-code-for-non-coders',4,'Claude Code for people who will never code','What Claude Code is, why non-programmers use it, and how to start safely.',8,f'''
<p>Claude Code is Claude working directly with files on a computer. You describe what you want; it creates and changes files, runs them and checks the result. You don't need to read the code.</p>
<h2>What non-coders use it for</h2><ul><li>A website for their business (this site was made this way).</li><li>Sorting, renaming and cleaning hundreds of files.</li><li>Turning spreadsheets into reports automatically.</li><li>Small tools: a price calculator, a booking page, a checklist app.</li></ul>
<h2>How to start safely</h2><ol><li>Make a new empty folder just for the project.</li><li>Start Claude Code in that folder.</li><li>Describe the result, not the code: "a one-page site for my café with menu, hours and a map".</li><li>Ask it to show you the result before you approve each step.</li></ol>
{T('Work in a dedicated folder and keep backups. Read what Claude asks permission for before you say yes.')}''')
    guide('claude-code-tips',4,'10 Claude Code tips for non-programmers','Practical habits that keep projects on track when you can\'t read the code.',9,f'''
<ol><li><strong>Start with a plan.</strong> "Before you build, write the plan and ask me questions."</li>
<li><strong>One change at a time.</strong> Small requests, check, then the next.</li>
<li><strong>Ask for screenshots.</strong> "Show me how it looks on a phone."</li>
<li><strong>Keep a project notes file.</strong> Ask Claude to write down decisions so the next session knows them.</li>
<li><strong>Use version history.</strong> Ask it to save each working step (for example with Git) so you can go back.</li>
<li><strong>Say "explain like I'm not a programmer".</strong> Understand what changed, in one paragraph.</li>
<li><strong>Ask what could break.</strong> "What could go wrong with this change?"</li>
<li><strong>Don't paste secrets into chat.</strong> Passwords and keys belong in proper settings, not messages.</li>
<li><strong>Read permission requests.</strong> If you don't understand one, ask Claude to explain before you allow it.</li>
<li><strong>Turn repeats into Skills.</strong> Anything you ask twice can become a saved Skill.</li></ol>''')
    guide('claude-at-work',4,'Using Claude at work without getting into trouble','How to use AI at your job in a way your employer will be fine with.',7,f'''
<p>Many people use their personal AI account at work. That can break company rules, especially when they paste customer or internal data.</p>
<h2>Check first</h2><ul><li>Does your company have an AI policy? Read it.</li><li>Does it provide an approved tool or a business account? Use that for work data.</li><li>Not sure? Ask your manager or IT before pasting anything internal.</li></ul>
<h2>Safe ways to use AI at work</h2><ul><li>Improve your own writing with no confidential details in it.</li><li>Learn a topic or a tool.</li><li>Draft templates and checklists with placeholders instead of real names and numbers.</li></ul>
<h2>Make the case for a work account</h2>{P('Write a short, practical proposal for my manager: how a business AI account would save our team time, with 3 concrete examples from our work and how we would keep data safe.')}''')
    guide('understand-contracts',4,'Use Claude to understand contracts and official letters','Get the plain-language meaning of legal text, and the questions to ask.',8,f'''
<p>Contracts and official letters are written to be precise, not easy. Claude is good at turning them into plain words.</p>
{P('Explain this contract in plain words: what I must do, what they must do, the money, the deadlines, how I can get out, and anything unusual. [paste or upload]')}
<h2>Good follow-ups</h2>{P('Which clauses are most risky for me, and why?')}
{P('What questions should I ask the other side before signing?')}
{P('Compare this version with the old one and list every change.')}
<h2>Know the limits</h2><ul><li>Laws differ by country; say which country applies.</li><li>Claude can miss things or be out of date.</li><li>For big money, a home, a job contract or a court matter, get a qualified opinion before you sign.</li></ul>''')
    guide('money-with-claude',4,'Use Claude to understand your money','Turn bank exports into a clear picture of where your money goes, without sharing logins.',8,f'''
<p>You don't need to give Claude access to your bank. Download your transactions as a file and let Claude sort them.</p>
<h2>Steps</h2><ol><li>In your online bank, export the last 3 months as CSV or Excel.</li><li>Remove account numbers if they appear in the file.</li><li>Upload it and ask:</li></ol>
{P('Sort these transactions into categories. Show monthly totals per category, my top 10 merchants, all subscriptions, and anything that looks unusual.')}
<h2>Then plan</h2>{P('Based on this, suggest 5 realistic ways to save money each month. Show the amount for each.')}
{T('Never share passwords, PINs or one-time codes. Claude doesn\'t need them, and real banks never ask for them in a chat.')}''')
