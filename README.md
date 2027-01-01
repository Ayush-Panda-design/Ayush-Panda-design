<!-- ═══════════════════════════ HEADER ═══════════════════════════ -->

<a href="https://ayushdev-five.vercel.app/"><img src="https://capsule-render.vercel.app/api?type=waving&height=230&color=0:1a1410,55:7a2a0c,100:c8430f&text=Ayush%20Panda&fontColor=ffffff&fontSize=62&fontAlignY=36&desc=Full-Stack%20Developer&descSize=20&descAlignY=57&animation=fadeIn" width="100%" alt="Ayush Panda, Full-Stack Developer" /></a>

<div align="center">

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&duration=3200&pause=900&color=C8430F&center=true&vCenter=true&width=700&height=45&lines=I+ship+things+that+actually+run.;Data+model+%E2%86%92+API+%E2%86%92+frontend+%E2%86%92+infra.;Building+AI-powered+product+workflows.;Open+to+internships+%26+freelance+work." alt="I ship things that actually run." />

<br/>

<a href="https://ayushdev-five.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-c8430f?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>
<a href="https://ayushdev-five.vercel.app/resume/Ayush_Panda_Resume.pdf"><img src="https://img.shields.io/badge/Resume-c8430f?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Resume" /></a>
<a href="https://www.linkedin.com/in/ayush-panda-a04280215/"><img src="https://img.shields.io/badge/LinkedIn-1a1410?style=for-the-badge" alt="LinkedIn" /></a>
<a href="https://x.com/AyushPanda85699"><img src="https://img.shields.io/badge/Twitter-1a1410?style=for-the-badge&logo=x&logoColor=white" alt="X / Twitter" /></a>
<a href="https://hashnode.com/@Ayush-Panda"><img src="https://img.shields.io/badge/Hashnode-1a1410?style=for-the-badge&logo=hashnode&logoColor=white" alt="Hashnode" /></a>
<a href="mailto:pandaayush25305@gmail.com"><img src="https://img.shields.io/badge/Email-1a1410?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>

<br/>

**[About](#about-me)** &nbsp;•&nbsp; **[Projects](#featured-projects)** &nbsp;•&nbsp; **[More Builds](#more-builds)** &nbsp;•&nbsp; **[Stack](#tech-stack)** &nbsp;•&nbsp; **[Highlights](#highlights)** &nbsp;•&nbsp; **[Writing](#writing)** &nbsp;•&nbsp; **[GitHub](#github-activity)** &nbsp;•&nbsp; **[Hire Me](#work-with-me)**

</div>

<br/>

<!-- ═══════════════════════════ ABOUT ═══════════════════════════ -->

## About Me

<table>
<tr>
<td align="center" width="25%"><h3>4</h3>Products in production</td>
<td align="center" width="25%"><h3>23+</h3>Projects built</td>
<td align="center" width="25%"><h3>8.27</h3>CGPA</td>
<td align="center" width="25%"><h3>5th sem</h3>CS at VSSUT, Burla</td>
</tr>
<tr>
<td colspan="2" width="50%" valign="top">

**I build products end to end, from the data model to the deploy.**

- 🏗️ Shipped auth flows, WebSocket sync, GitHub App integrations and background job pipelines
- 🤖 Building RAG, agentic review pipelines, and email and calendar copilots
- 🗄️ Comfortable in both **PostgreSQL** and **MongoDB**; I pick what fits the data
- 🧠 Strong fundamentals in DSA, system design and clean architecture
- ✍️ I write about what I build on [Hashnode](https://hashnode.com/@Ayush-Panda)

</td>
<td colspan="2" width="50%" valign="top">

```ts
const ayush = {
  role: "Full-Stack Developer",
  college: "VSSUT, Burla",
  approach: "End-to-end builder",
  philosophy: "Type-safety first",
  exploring: [
    "Generative AI",
    "Agentic workflows",
    "System Design",
  ],
  funFact: "I read API docs for fun",
};
```

</td>
</tr>
</table>

<br/>

<!-- ═══════════════════════════ PROJECTS ═══════════════════════════ -->

## Featured Projects

<!-- ─────────── ShipFlow AI ─────────── -->

<table>
<tr>
<td width="50%" valign="middle">
<a href="https://ayushdev-five.vercel.app/projects/shipflow"><img src="https://ayushdev-five.vercel.app/projects/shipflow-landing.png" width="100%" alt="ShipFlow AI landing page" /></a>
</td>
<td width="50%" valign="top">

### ⚙️ ShipFlow AI

**From customer idea to shipped code**

An agentic delivery pipeline that keeps each feature request on one thread, from intake to a human-approved release.

`Next.js 16` `TypeScript` `tRPC` `Prisma` `PostgreSQL` `Inngest` `Turborepo`

<a href="https://shipflowai.in"><img src="https://img.shields.io/badge/Live-c8430f?style=for-the-badge" alt="Live site" /></a>
<a href="https://ayushdev-five.vercel.app/projects/shipflow"><img src="https://img.shields.io/badge/Case_Study-1a1410?style=for-the-badge" alt="Case study" /></a>
<a href="https://github.com/Ayush-Panda-design/ShipFlowAI"><img src="https://img.shields.io/badge/Code-1a1410?style=for-the-badge&logo=github&logoColor=white" alt="Source code" /></a>

</td>
</tr>
</table>

```mermaid
%%{init: {"flowchart": {"rankSpacing": 22, "nodeSpacing": 10, "padding": 10}, "themeVariables": {"fontSize": "18px"}}}%%
flowchart LR
    A(["Feature<br/>request"]) --> B["AI<br/>clarify"]
    B --> C["Specs<br/>+ tasks"]
    C --> D["Plan<br/>approval"]
    D --> E["GitHub<br/>PR"]
    E --> F["AI<br/>review"]
    F --> G["Human<br/>approval"]
    G --> H(["Shipped"])

    classDef step fill:#1a1410,stroke:#c8430f,color:#ffffff
    classDef gate fill:#c8430f,stroke:#1a1410,color:#ffffff
    class A,B,C,E,F,H step
    class D,G gate
```

<details>
<summary><b>What's inside ShipFlow AI</b></summary>
<br/>

| Feature | How it works |
| :--- | :--- |
| **Clarification agent** | Asks follow-up questions, flags duplicates and uses repo context |
| **Requirements and tasks** | Turns approved requirements into a kanban-ready task breakdown |
| **PR review against the spec** | Compares diffs with the original requirements; posts blocking and non-blocking findings as inline comments, plus a GitHub Check |
| **Human-gated release** | Nothing ships without explicit approval; approved PRs can auto-merge |
| **GitHub-native** | Installable GitHub App for repo and webhook access, with separate OAuth sign-in |
| **Background jobs** | Inngest runs PR review, release readiness, stale-PR nudges and subscription expiry |
| **Billing** | Optional Razorpay monthly Pro plan with automatic downgrade on expiry |

[Watch the demo video](https://ayushdev-five.vercel.app/videos/shipflow-demo.mp4) · [Alternate demo](https://ai-powered-code-review-web.vercel.app)

</details>

<br/>

<!-- ─────────── Relvion AI ─────────── -->

<table>
<tr>
<td width="50%" valign="top">

### ⚡ Relvion AI

**Keyboard-first email and calendar client**

A Superhuman-style workspace for Gmail and Google Calendar, with AI triage, fast search and an agent that acts for you.

`Next.js` `TypeScript` `PostgreSQL` `pgvector` `Gemini 2.5 Flash` `Corsair MCP`

<a href="https://relvion-ai.vercel.app/"><img src="https://img.shields.io/badge/Live-c8430f?style=for-the-badge" alt="Live site" /></a>
<a href="https://ayushdev-five.vercel.app/projects/relvion"><img src="https://img.shields.io/badge/Case_Study-1a1410?style=for-the-badge" alt="Case study" /></a>
<a href="https://github.com/Ayush-Panda-design/Relvion-AI"><img src="https://img.shields.io/badge/Code-1a1410?style=for-the-badge&logo=github&logoColor=white" alt="Source code" /></a>

</td>
<td width="50%" valign="middle">
<a href="https://ayushdev-five.vercel.app/projects/relvion"><img src="https://ayushdev-five.vercel.app/projects/relvion-landing.png" width="100%" alt="Relvion AI landing page" /></a>
</td>
</tr>
</table>

<details>
<summary><b>What's inside Relvion AI</b></summary>
<br/>

| Feature | How it works |
| :--- | :--- |
| **One-click summaries** | AI email summaries instead of reading full threads |
| **Chat scheduling** | Book meetings by message instead of clicking through a calendar |
| **Priority inbox** | AI sorts incoming mail by importance |
| **Sub-second search** | Local pgvector search instead of slow remote lookups |
| **MCP agent** | Reads, drafts, sends and schedules through Corsair MCP |
| **Real-time sync** | Gmail and Calendar updates arrive through Corsair webhooks |
| **Keyboard-first** | Shortcuts and a command palette throughout |

[Watch the demo video](https://ayushdev-five.vercel.app/videos/relvion-demo.mp4)

</details>

<br/>

<!-- ─────────── EdinForm ─────────── -->

<table>
<tr>
<td width="50%" valign="middle">
<a href="https://ayushdev-five.vercel.app/projects/edinform"><img src="https://ayushdev-five.vercel.app/projects/edinform-landing.png" width="100%" alt="EdinForm landing page" /></a>
</td>
<td width="50%" valign="top">

### 🧩 EdinForm

**Typeform-style form builder SaaS**

Build, publish, share and analyze multi-step forms, on a type-safe Turborepo monorepo.

`Next.js` `TypeScript` `tRPC` `Zod` `Drizzle ORM` `PostgreSQL` `Redis`

<a href="https://edinform.in"><img src="https://img.shields.io/badge/Live-c8430f?style=for-the-badge" alt="Live site" /></a>
<a href="https://ayushdev-five.vercel.app/projects/edinform"><img src="https://img.shields.io/badge/Case_Study-1a1410?style=for-the-badge" alt="Case study" /></a>
<a href="https://github.com/Ayush-Panda-design/EdinForm11"><img src="https://img.shields.io/badge/Code-1a1410?style=for-the-badge&logo=github&logoColor=white" alt="Source code" /></a>

</td>
</tr>
</table>

<details>
<summary><b>What's inside EdinForm</b></summary>
<br/>

| Feature | How it works |
| :--- | :--- |
| **Form builder** | 9 field types with conditional logic |
| **Respondent view** | Multi-step, Typeform-style interface |
| **Sharing and export** | QR code sharing and CSV export |
| **Analytics** | Response dashboards built with Recharts |
| **Limits** | Response caps, form expiry and rate limiting |
| **API docs** | Full Scalar reference |

[Watch the demo video](https://ayushdev-five.vercel.app/videos/edinform-demo.mp4) · [API docs](https://edinform11-2.onrender.com/docs)

</details>

<br/>

<!-- ─────────── Votora ─────────── -->

<table>
<tr>
<td width="50%" valign="top">

### 📊 Votora

**Real-time polling and live feedback**

Synchronized polls and quizzes for live events, with an anti-cheat engine and MongoDB aggregation analytics.

`React` `Redux` `Node.js` `Express` `MongoDB` `Socket.io`

<a href="https://votora-client-jaam.vercel.app/"><img src="https://img.shields.io/badge/Live-c8430f?style=for-the-badge" alt="Live site" /></a>
<a href="https://ayushdev-five.vercel.app/projects/votora"><img src="https://img.shields.io/badge/Case_Study-1a1410?style=for-the-badge" alt="Case study" /></a>
<a href="https://github.com/Ayush-Panda-design/Votora-Real-Time-Polling-Platform"><img src="https://img.shields.io/badge/Code-1a1410?style=for-the-badge&logo=github&logoColor=white" alt="Source code" /></a>

</td>
<td width="50%" valign="middle">
<a href="https://ayushdev-five.vercel.app/projects/votora"><img src="https://ayushdev-five.vercel.app/projects/votora-create-poll.png" width="100%" alt="Votora poll creation screen" /></a>
</td>
</tr>
</table>

<details>
<summary><b>What's inside Votora</b></summary>
<br/>

| Feature | How it works |
| :--- | :--- |
| **Live vote sync** | Results update over WebSockets, with no refresh |
| **Quiz mode** | Anti-cheat checks and dual timers |
| **Presentation mode** | Built-in mode for presenting polls live |
| **Auth** | Google OAuth and httpOnly JWT cookies |
| **Data and safety** | CSV export and rate limiting |

[Watch the demo video](https://ayushdev-five.vercel.app/videos/votora-demo.mp4) · [Try a sample poll](https://votora-client-jaam.vercel.app/poll/43039481)

</details>

<br/>

<!-- ═══════════════════════════ MORE BUILDS ═══════════════════════════ -->

## More Builds

Alongside the four products above, I keep a practice trail of **19+ smaller, concept-first builds** covering UI and CSS, React, APIs, Firebase, backend, realtime and data modeling.

<table>
<tr>
<td width="33%" valign="top">

**🏢 PORTL**

Society management app for residents, guards and admins: visitor approvals, QR gate passes, polls and amenity booking.

`Expo` `React Native` `Supabase`

[Code](https://github.com/Ayush-Panda-design/PORTL-Society-Management-App)

</td>
<td width="33%" valign="top">

**🖱️ Cursor AI Clone**

Marketing page recreation, built to practice structure, typography and responsive CSS.

`Responsive CSS`

[Code](https://github.com/Ayush-Panda-design/Cursor-AI-Clone) · [Demo](https://cursor-ai-clone.vercel.app)

</td>
<td width="33%" valign="top">

**🏡 Airbnb UI**

Spotlight and beam effects, filters, wishlist and listing detail in an Aceternity-style build.

`UI practice`

[All repositories](https://github.com/Ayush-Panda-design?tab=repositories)

</td>
</tr>
</table>

<br/>

<!-- ═══════════════════════════ STACK ═══════════════════════════ -->

## Tech Stack

<table>
<tr>
<td width="22%"><b>Fundamentals</b></td>
<td><img src="https://skillicons.dev/icons?i=html,css,js,ts,git,github&theme=dark" height="42" alt="HTML, CSS, JavaScript, TypeScript, Git, GitHub" /></td>
</tr>
<tr>
<td><b>Frontend</b></td>
<td>
<img src="https://skillicons.dev/icons?i=react,nextjs,tailwind,redux&theme=dark" height="42" alt="React, Next.js, Tailwind CSS, Redux" />
<br/>
<img src="https://img.shields.io/badge/Expo-1a1410?style=for-the-badge&logo=expo&logoColor=white" alt="Expo" />
<img src="https://img.shields.io/badge/Framer_Motion-1a1410?style=for-the-badge&logo=framer&logoColor=white" alt="Framer Motion" />
</td>
</tr>
<tr>
<td><b>Backend</b></td>
<td>
<img src="https://skillicons.dev/icons?i=nodejs,express,kafka&theme=dark" height="42" alt="Node.js, Express, Kafka" />
<br/>
<img src="https://img.shields.io/badge/tRPC-1a1410?style=for-the-badge&logo=trpc&logoColor=white" alt="tRPC" />
<img src="https://img.shields.io/badge/WebSockets-1a1410?style=for-the-badge&logo=socketdotio&logoColor=white" alt="WebSockets" />
<img src="https://img.shields.io/badge/REST_API-1a1410?style=for-the-badge" alt="REST API" />
<img src="https://img.shields.io/badge/JWT-1a1410?style=for-the-badge&logo=jsonwebtokens&logoColor=white" alt="JWT" />
</td>
</tr>
<tr>
<td><b>Data</b></td>
<td>
<img src="https://skillicons.dev/icons?i=postgres,mongodb,redis,sqlite,firebase,prisma&theme=dark" height="42" alt="PostgreSQL, MongoDB, Redis, SQLite, Firebase, Prisma" />
<br/>
<img src="https://img.shields.io/badge/Drizzle_ORM-1a1410?style=for-the-badge&logo=drizzle&logoColor=white" alt="Drizzle ORM" />
<img src="https://img.shields.io/badge/pgvector-1a1410?style=for-the-badge&logo=postgresql&logoColor=white" alt="pgvector" />
</td>
</tr>
<tr>
<td><b>AI</b></td>
<td>
<img src="https://img.shields.io/badge/OpenAI_API-c8430f?style=for-the-badge" alt="OpenAI API" />
<img src="https://img.shields.io/badge/Claude_API-c8430f?style=for-the-badge&logo=claude&logoColor=white" alt="Claude API" />
<img src="https://img.shields.io/badge/Gemini_API-c8430f?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini API" />
<img src="https://img.shields.io/badge/RAG_Pipelines-c8430f?style=for-the-badge" alt="RAG pipelines" />
<img src="https://img.shields.io/badge/Inngest-c8430f?style=for-the-badge" alt="Inngest" />
</td>
</tr>
<tr>
<td><b>DevOps</b></td>
<td>
<img src="https://skillicons.dev/icons?i=docker,githubactions,vercel&theme=dark" height="42" alt="Docker, GitHub Actions, Vercel" />
<br/>
<img src="https://img.shields.io/badge/Turborepo-1a1410?style=for-the-badge&logo=turborepo&logoColor=white" alt="Turborepo" />
<img src="https://img.shields.io/badge/Render-1a1410?style=for-the-badge&logo=render&logoColor=white" alt="Render" />
<img src="https://img.shields.io/badge/Railway-1a1410?style=for-the-badge&logo=railway&logoColor=white" alt="Railway" />
</td>
</tr>
</table>

<br/>

<!-- ═══════════════════════════ HIGHLIGHTS ═══════════════════════════ -->

## Highlights

| Highlight | Details |
| :--- | :--- |
| 🌟 **Featured by ChaiCode** | Highlighted as a standout student on its X and LinkedIn pages ([see the post](https://lnkd.in/p/dwBfJ5tH)) |
| 🛠️ **ChaiCode hackathon** | Built **ShipFlow AI** for "Builder Mode On", iPhone Giveaway edition |
| 🛠️ **Corsair hackathon** | Built **Relvion AI** for "Builder Mode On", MacBook Giveaway edition |
| 🤝 **Freelance** | Delivered projects end to end, from requirements to deploy |

<br/>

<!-- ═══════════════════════════ WRITING ═══════════════════════════ -->

## Writing

| Article | Topic |
| :--- | :--- |
| [Sessions vs JWT vs Cookies: Understanding Authentication Approaches](https://sesca.hashnode.dev/sessions-vs-jwt-vs-cookies-understanding-authentication-approaches) | Auth |
| [JWT Authentication in Node.js Explained Simply](https://jwtauthndjs.hashnode.dev/jwt-authentication-in-node-js-explained-simply) | Auth |
| [Setting Up Your First Node.js Application Step-by-Step](https://stngndjs.hashnode.dev/setting-up-your-first-node-js-application-step-by-step) | Node.js |
| [Understanding Callback Functions in JavaScript](https://cbijs.hashnode.dev/understanding-callback-functions-in-javascript-a-complete-beginner-guide/) | JavaScript |

**[Read more on Hashnode →](https://hashnode.com/@Ayush-Panda)**

<br/>

<!-- ═══════════════════════════ GITHUB ═══════════════════════════ -->

## GitHub Activity

<div align="center">

<img src="https://streak-stats.demolab.com?user=Ayush-Panda-design&hide_border=true&border_radius=8&background=1A1410&ring=C8430F&fire=C8430F&currStreakLabel=C8430F&currStreakNum=FFFFFF&sideNums=FFFFFF&sideLabels=E8D9CC&dates=A89888&stroke=3A2C22" width="70%" alt="GitHub streak" />

<img src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=Ayush-Panda-design&theme=gruvbox" width="49%" alt="GitHub stats" />
<img src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=Ayush-Panda-design&theme=gruvbox" width="49%" alt="Top languages by commit" />

<img src="https://github-readme-activity-graph.vercel.app/graph?username=Ayush-Panda-design&bg_color=1A1410&color=E8D9CC&title_color=C8430F&line=C8430F&point=ffffff&area=true&area_color=C8430F&hide_border=true&radius=8" width="100%" alt="Contribution graph" />

</div>

<br/>

<!-- ═══════════════════════════ HIRE ME ═══════════════════════════ -->

## Work With Me

<table>
<tr>
<td align="center" width="33%" valign="top">
<h3>💼 Internships</h3>
Software development roles where I can contribute to real codebases
</td>
<td align="center" width="33%" valign="top">
<h3>🤝 Freelance</h3>
Full-stack builds, API integrations and AI-powered features
</td>
<td align="center" width="33%" valign="top">
<h3>🌍 Open Source</h3>
Always happy to collaborate on interesting projects
</td>
</tr>
</table>

<div align="center">

<br/>

**Have a role, a project or an interesting problem? I usually reply fast.**

<a href="mailto:pandaayush25305@gmail.com"><img src="https://img.shields.io/badge/Email_Me-c8430f?style=for-the-badge&logo=gmail&logoColor=white" alt="Email me" /></a>
<a href="https://www.linkedin.com/in/ayush-panda-a04280215/"><img src="https://img.shields.io/badge/Connect_on_LinkedIn-1a1410?style=for-the-badge" alt="Connect on LinkedIn" /></a>

<br/>

*"Building real software, not just side projects."*

<img src="https://visitor-badge.laobi.icu/badge?page_id=Ayush-Panda-design.Ayush-Panda-design&left_color=1a1410&right_color=c8430f&left_text=Profile%20Views" alt="Profile views" />

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&section=footer&height=110&color=0:1a1410,55:7a2a0c,100:c8430f" width="100%" alt="" />
