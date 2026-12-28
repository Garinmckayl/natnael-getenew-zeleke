profiles = {
    "GitHub": "https://github.com/Garinmckayl",
    "LinkedIn": "https://www.linkedin.com/in/natnael-getenew",
    "Devpost": "https://devpost.com/Garinmckayl",
    "AWS Builder Center": "https://builder.aws.com/community/@aiet",
}
aws = "https://builder.aws.com/content/3D5gTWIjP2zvKncBZBCs849xRqn/aws-10000-aideas-competition-meet-the-winners"
ivy = "https://builder.aws.com/content/3CQJ9SY2gNvSZKWd3tEq8ny7kSr/aideas-finalist-ivy-the-worlds-first-offline-capable-proactive-ai-tutoring-agent"
demo = "https://www.youtube.com/watch?v=zMH36rFo3JQ"
nova = "https://amazon-nova.devpost.com/updates/41602-announcing-the-amazon-nova-hackathon-winners"
title = "https://devpost.com/software/title-ai"
anima = profiles["GitHub"] + "/anima"
agntor = profiles["GitHub"] + "/agntor-synthesis"
home = "https://www.hypepotamus.com/homestand-ai-decodes-hoa-rules/"
dev = "https://dev.to/devteam/congrats-to-the-github-copilot-cli-challenge-winners-2240"
bbc = "https://www.bbc.com/audio/play/w3ct8jxv"
archive = "https://web.archive.org/web/20260915112904/" + bbc

work = [
    (
        "ivy",
        "Ivy",
        "Co-founder & CEO",
        "I learned to code on paper at 14. Years later, I kept coming back to the same question: what can a student learn when the internet goes out? Ivy is a multilingual AI tutor that runs on budget Android phones.",
        "On 32-bit ARM and ARM64 devices, I work with PrismML’s 1-bit Bonsai models, including the 1.7B model. On supported hardware, Gemma 4 E4B handles vision. When a connection is available, the Amazon Bedrock backend adds Claude Sonnet 4, 21 ReAct tools, Nova Sonic voice and a five-table DynamoDB knowledge graph.",
        {"Engineering article": ivy, "AWS award": aws, "re:Invent demo": demo},
    ),
    (
        "anima",
        "Anima / Anilogy",
        "Creator & lead engineer",
        "Anima turns scientific explanations into interactive figures with sources. A reader can change the amount of light hitting a sunflower seedling and see how the stem responds. I built it as an MIT-licensed Claude Code skill and a hosted platform.",
        "Anima has passed 500 GitHub stars and 20,000 cumulative installs. Dr. Stephen Decker of the University of Utah built anima-pub and contributed publication exports (SVG and 300 DPI PNG) and Protein Data Bank rendering upstream. The sunflower example uses BendLab’s model.",
        {
            "Anilogy": "https://anilogy.gg/",
            "GitHub": anima,
            "Live figure": "https://anilogy.gg/examples/sunflower-bend/sunflower-bend.html",
            "Export PR": anima + "/pull/16",
            "PDB PR": anima + "/pull/17",
            "BendLab": "https://github.com/Yash-Tripath1/Bendlab",
        },
    ),
    (
        "title-ai",
        "Title AI",
        "Creator",
        "County property records are spread across portals with different search forms. Title AI uses Amazon Nova Act to navigate them and collect the deeds and liens needed for a US title examination.",
        "The system covers more than 110 counties across 22 states. Reviewers can watch the search through live screenshots streamed over server-sent events, then trace findings in an ALTA-style title report back to the original records.",
        {"Devpost project": title, "Nova award": nova},
    ),
    (
        "homestand",
        "HomeStand AI",
        "Co-founder & CTO",
        "HomeStand helps US homeowners find the rules that apply to their property. Our system maps more than 115,000 community records and 12,000 governance documents.",
        "AWS Textract extracts text from association documents. HomeStand uses those records for Freedom Scores and Praetor, an AI assistant for questions about HOA rules.",
        {"HomeStand": "https://www.homestandai.com/", "Hypepotamus": home},
    ),
    (
        "arcumet",
        "Arcumet",
        "Founder",
        "I founded Arcumet, a Delaware venture studio and NVIDIA Inception member. Our tools review code and visual design, help teams harden applications and provide hosted MCP infrastructure.",
        "Guardian adds real-time checks while coding agents work.",
        {"Arcumet": "https://www.arcumet.com/"},
    ),
    (
        "nul",
        "NUL Systems",
        "CTO",
        "I lead the architecture of a System 1 decision engine on Cloudflare and work with organizations piloting it, including Butler School.",
        "",
        {},
    ),
    (
        "salim",
        "Salim",
        "Co-founder",
        "A voice-first real estate platform for the UAE and GCC. Agents work in Arabic, English, Russian and Mandarin to retrieve Dubai land records, run compliance checks, prepare RERA contracts and reconcile escrow payments.",
        "",
        {},
    ),
    (
        "agntor",
        "Agntor",
        "Creator",
        "I built infrastructure for trust and payments between autonomous agents. The Synthesis project adds a command-line tool for reviewing agent activity and explaining risks.",
        "",
        {"Hackathon code": agntor, "Documentation": "https://docs.agntor.com/"},
    ),
    (
        "check-the-cap",
        "Check the Cap",
        "Creator",
        "I launched Check the Cap on the web and Google Play in December 2026 to help people spot signs of AI-generated media and beauty filters.",
        "",
        {"Try the app": "https://checkthecap.com/"},
    ),
    (
        "pledgeswarm",
        "PledgeSwarm",
        "Creator",
        "An open-source platform where people pool funding for software tasks and put up bounties for AI coding agents.",
        "",
        {"PledgeSwarm": "https://pledgeswarm.com/"},
    ),
    (
        "legalmindz",
        "LegalMindz",
        "Earlier work",
        "An AI legal and compliance platform with Amharic voice consultations and retrieval over Ethiopian law. The project joined Microsoft for Startups and received a Devpost AWS credit bonus for a technical blog post.",
        "",
        {"Code": profiles["GitHub"] + "/legalmindznova"},
    ),
    (
        "archive",
        "Earlier builds",
        "Project archive",
        "I built Nura for the GitHub Copilot CLI Challenge, explored AI agent creation and trading with DoctusAI, and worked on decentralized finance projects ZeroBridge and Kokoro 心.",
        "",
        {
            "Nura": profiles["GitHub"] + "/nura",
            "Kokoro": profiles["GitHub"] + "/KoKoRo",
        },
    ),
]

awards = [
    (
        "Apr 2026",
        "AWS 10,000 AIdeas · Innovation Award",
        "Ivy was one of ten Innovation Award winners across the world, representing EMEA. The competition drew submissions from 115 countries. The award included $10,000 and $1,000 in AWS credits.",
        {"AWS winners": aws},
    ),
    (
        "Apr 2026",
        "Amazon Nova · Best of UI Automation",
        "Title AI won first place in the UI Automation category of the Amazon Nova AI Hackathon. Our team received $3,000 and $5,000 in AWS credits.",
        {"Official results": nova, "Project": title},
    ),
    (
        "2026",
        "AWS re:Invent · Las Vegas",
        "AWS Builder Engagement selected Ivy for an interactive video showcase in the Builder Zone and Builder Loft.",
        {"Watch the demo": demo},
    ),
    (
        "2026",
        "AWS Builder Center · No. 1 trending",
        "My technical account of building Ivy held the top trending spot globally for five consecutive days, reaching over 12,000 reads, 1,500 likes and 350 comments.",
        {"Read the article": ivy},
    ),
    (
        "Sep 2026",
        "Africa Compute Fund",
        "Monarch Compute allocated GPU resources for my work fine-tuning Qwen for Amharic.",
        {},
    ),
    (
        "Mar 2026",
        "GitHub Copilot CLI Challenge",
        "My project Nura was a runner-up in the DEV and Major League Hacking challenge.",
        {"Winners post": dev},
    ),
    (
        "2026",
        "Synthesis Hackathon",
        "I placed third overall with Agntor, my project for autonomous agent infrastructure.",
        {"Project repository": agntor},
    ),
    (
        "Age 20",
        "Thiel Fellowship shortlist",
        "At 20, I was shortlisted for the Thiel Fellowship.",
        {},
    ),
    (
        "Earlier work",
        "Grants & startup programs",
        "ZeroBridge won an Algorand Supa Grant. Kokoro 心 made the top five DeFi apps in the Sirius Labs VC × Chia program. Arcumet joined NVIDIA Inception and LegalMindz joined Microsoft for Startups.",
        {},
    ),
]

talks = [
    (
        "Nov 2026",
        "Aboa Mare · Turku, Finland",
        "I built a maritime education AI prototype and demonstrated it to instructors and campus staff during my visit to Finland for the Since AI Hackathon.",
        {},
    ),
    (
        "31 Oct 2026",
        "AASTU AWS Community Day",
        "As a technical judge at Addis Ababa Science and Technology University, I evaluated five finalist teams on a three-person hackathon panel.",
        {},
    ),
    (
        "6 Sep 2026",
        "AWS Community Day · Addis Ababa",
        "My keynote, “State of Multi Agent Architecture 2026,” used Title AI as a production case study. More than 400 people registered for the event.",
        {
            "AWS recap": "https://builder.aws.com/content/3J2tWzP5es54Yun02pGczMpBoup",
            "Program": "https://www.linkedin.com/feed/update/urn:li:activity:7500187360928878592/",
            "Photos": "https://www.linkedin.com/feed/update/urn:li:activity:7503042071553802240/",
        },
    ),
    (
        "20 Jun 2026",
        "AWS Student Community Day · ALX Ethiopia",
        "I spoke about engineering Ivy and Title AI at CAPSTONE ALX Tech Hub.",
        {
            "Program": "https://www.linkedin.com/feed/update/urn:li:activity:7473115993070993409/",
            "Photos": "https://www.linkedin.com/feed/update/urn:li:activity:7475938380963569664/",
        },
    ),
]

press = [
    (
        "Dec 2026",
        "DW Amharic",
        "A report on AI, robotics and digital sovereignty in Ethiopia, with commentary from Betelhem Dessie and me.",
        {"Watch the report": "https://web.facebook.com/reel/2833619183747745"},
    ),
    (
        "16 Nov 2026",
        "Maailman Kuvalehti",
        "A Finnish profile tracing my path from learning to code with a book at 14 to running AI without an internet connection.",
        {
            "Read in Finnish": "https://maailmankuvalehti.fi/2026/vain-verkossa/globaali-kehitys/natnael-getenew-zeleke-oppi-koodaamaan-14-vuotiaana-tekoaly/"
        },
    ),
    (
        "6 Nov 2026",
        "Teddy Guday",
        "A personal account of our meeting in Helsinki and my first steps as an entrepreneur at 17.",
        {
            "Read the profile": "https://teddyguday.com/2026/11/06/a-remarkable-young-ethiopian-innovator-my-encounter-with-natnael-getenew-zeleke/"
        },
    ),
    (
        "Jul 2026",
        "What’s Out Addis",
        "A look at how students can use Ivy on ordinary phones, also published on page seven of the July issue.",
        {
            "Read the feature": "https://www.whatsoutaddis.com/24-year-old-ethiopian-engineer-makes-global-impact-with-offline-ai-education-system/"
        },
    ),
    (
        "15 May 2026",
        "iAfrica",
        "Reporting on the AWS competition and what it takes to run a tutor on a low-cost device.",
        {
            "Read the article": "https://iafrica.com/ethiopian-self-taught-developer-wins-global-amazon-ai-competition-with-offline-education-app/"
        },
    ),
    (
        "14 May 2026",
        "Addis Insight",
        "How the cost of mobile data and unreliable connectivity shaped Ivy’s design.",
        {
            "Read the article": "https://addisinsight.net/2026/05/14/why-amazon-just-named-an-ethiopian-students-ai-the-best-in-the-world/"
        },
    ),
    (
        "13 May 2026",
        "Deutsche Welle · DW Amharic",
        "A 10-minute interview about Ivy and the AWS competition, plus a short video demonstrating the app offline.",
        {
            "Listen in Amharic": "https://p.dw.com/p/5Dgfv",
            "Video demo": "https://vt.tiktok.com/ZSsubawmQ/",
        },
    ),
    (
        "10 May 2026",
        "Seifu on EBS",
        "A 25-minute Ethiopian television interview about my early years writing code and building Ivy. The interview has passed 251,000 views.",
        {"Watch on YouTube": "https://www.youtube.com/watch?v=HxKE3DhxNf4&t=40s"},
    ),
    (
        "25 Jan 2026",
        "Teknovation.biz",
        "How I met my HomeStand AI co-founder on Reddit and joined the effort to make HOA rules easier to understand.",
        {
            "Read the profile": "https://www.teknovation.biz/meet-the-startup-tackling-neighborhood-regulations-one-hoa-at-a-time/"
        },
    ),
    (
        "30 Dec 2025",
        "Hypepotamus",
        "A profile of HomeStand AI in Chattanooga and my role as co-founder and CTO.",
        {"Read the profile": home},
    ),
]
