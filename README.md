<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/typing-dark.svg">
  <img src="assets/typing-light.svg" alt="AI + Industrial IoT Tech Lead. R&amp;D Engineer @ Alta Vision PLC. Full-stack + AI/ML + Embedded IoT. From silicon to interface.">
</picture>

# Deeghayu Suwahas Adhikari

**දීඝායු සුවහස් අධිකාරි**

I lead teams that connect the machines in factories and power plants to AI, and turn the result into screens people can rely on.

[![Portfolio](https://img.shields.io/badge/Portfolio-deeghayu.netlify.app-1F2328?style=for-the-badge&logo=googlechrome&logoColor=white)](https://deeghayu.netlify.app) [![CV](https://img.shields.io/badge/CV-PDF-0E7490?style=for-the-badge&logo=readthedocs&logoColor=white)](https://deeghayu.netlify.app/cv/Deeghayu_Adhikari_CV.pdf) [![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCI+PHBhdGggZmlsbD0iI2ZmZiIgZD0iTTIwLjQ0NyAyMC40NTJoLTMuNTU0di01LjU2OWMwLTEuMzI4LS4wMjctMy4wMzctMS44NTItMy4wMzctMS44NTMgMC0yLjEzNiAxLjQ0NS0yLjEzNiAyLjkzOXY1LjY2N0g5LjM1MVY5aDMuNDE0djEuNTYxaC4wNDZjLjQ3Ny0uOSAxLjYzNy0xLjg1IDMuMzctMS44NSAzLjYwMSAwIDQuMjY3IDIuMzcgNC4yNjcgNS40NTV2Ni4yODZ6TTUuMzM3IDcuNDMzYy0xLjE0NCAwLTIuMDYzLS45MjYtMi4wNjMtMi4wNjUgMC0xLjEzOC45Mi0yLjA2MyAyLjA2My0yLjA2MyAxLjE0IDAgMi4wNjQuOTI1IDIuMDY0IDIuMDYzIDAgMS4xMzktLjkyNSAyLjA2NS0yLjA2NCAyLjA2NXptMS43ODIgMTMuMDE5SDMuNTU1VjloMy41NjR2MTEuNDUyek0yMi4yMjUgMEgxLjc3MUMuNzkyIDAgMCAuNzc0IDAgMS43Mjl2MjAuNTQyQzAgMjMuMjI3Ljc5MiAyNCAxLjc3MSAyNGgyMC40NTFDMjMuMiAyNCAyNCAyMy4yMjcgMjQgMjIuMjcxVjEuNzI5QzI0IC43NzQgMjMuMiAwIDIyLjIyMiAwaC4wMDN6Ii8+PC9zdmc+)](https://www.linkedin.com/in/deeghayu-adhikari-1994051a3/) [![X](https://img.shields.io/badge/X-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/DeegayuA) [![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/_mr.drac_/) [![Facebook](https://img.shields.io/badge/Facebook-1877F2?style=for-the-badge&logo=facebook&logoColor=white)](https://www.facebook.com/Deeghayuadhikari) [![Email](https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:deeghayuadhikari01@gmail.com)

Open to interesting conversations and selected freelance projects.

</div>

## Tech stack

<div align="center">

**AI / ML and embedded**

<img src="assets/stack-ai.svg" alt="Python, PyTorch, TensorFlow, OpenCV, scikit-learn, FastAPI, C++, Arduino, Raspberry Pi">

**Web and apps**

<img src="assets/stack-web.svg" alt="TypeScript, JavaScript, React, Next.js, Tailwind CSS, Node.js, Bun, Three.js, PHP, Kotlin">

**Data, servers and tools**

<img src="assets/stack-data.svg" alt="PostgreSQL, MySQL, SQLite, Redis, Firebase, Docker, Linux, Git, VS Code, Figma">

<sub><b>Industrial:</b> Siemens S7 · MQTT · Modbus TCP and RTU · OPC UA · OCPP 1.6J · RTSP and ONVIF cameras · ESP32 · Home Assistant</sub><br>
<sub><b>AI:</b> ONNX Runtime · YOLO · D-FINE · ByteTrack · LightGBM · HiGHS · llama.cpp</sub><br>
<sub><b>Data and network:</b> TimescaleDB · InfluxDB · Caddy · mutual TLS · SSH · VPN · on-site servers</sub>

</div>

## What I lead

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Line diagram of a microgrid: solar, batteries, wind, the grid and a standby generator feed three metered loads. Readings flow to an AI energy manager that forecasts 48 hours ahead. What comes back is advice only; people do the switching.">
</picture>

I work in research and development at Alta Vision PLC in Sri Lanka. These are the projects I lead there, plus a few of my own.

### Rajarata University microgrid

<img src="assets/microgrid.webp" width="100%" alt="3D model of the campus energy yard with solar panels, battery building and wind turbine, and live reading cards floating above the equipment">

**Running at the plant today.** The campus runs on solar panels, batteries, a wind turbine, the grid and a diesel generator. We built the control room screen that brings them all together, as a live diagram and as a 3D model of the campus.

Switching something on or off takes the right role, a PIN and a confirmation. Where the plant can report back, the screen waits for that report before it says the job is done.

<sub>Siemens S7 PLC · MQTT energy meters · Next.js · Three.js · TimescaleDB · InfluxDB</sub>

#### The AI energy manager inside it

<img src="assets/energy-manager.webp" width="100%" alt="AI energy manager screen with solar and load for the day, the forecast after now, and shaded bands for the likely range">

**Running, but it only gives advice.** Every 15 minutes it looks 48 hours ahead: how much sun there will be, how much power the campus will need, and what happens if the grid goes down. Then it plans the next six hours and tells the operator why.

It does not switch anything yet, and that is on purpose. A machine-learning forecast also trains every night, but it only gets the job once it beats the simpler one. So far it has not.

<sub>LightGBM · P10, P50 and P90 forecasts · stochastic mixed-integer planning with HiGHS · signed plans</sub>

### IESL digital platform

<img src="assets/iesl.webp" width="100%" alt="Diagram of the plan: a website, mobile apps and a member information system above one shared backend that holds identity, services and records">

**In progress.** The Institution of Engineers Sri Lanka is the professional body for the country's engineers. I am the tech lead for its new website, mobile apps and member system. The idea is simple: one member, one account, whichever of the three they open.

A website prototype is running. For the member system we first wrote down how IESL's departments work today, so that IESL can correct us before we design a single screen.

<sub>Next.js · React · TypeScript · Tailwind CSS</sub>

### More projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://deeghayu.netlify.app/work/ppe-safety-platform"><img src="assets/camera-safety.webp" width="100%" alt="Workers in a photo outlined by the software, each with the protective equipment it found"></a>
      <h3>PPE and camera safety platform</h3>
      <p>Uses the cameras a site already has to check that people wear the right safety gear. Everything runs on one server inside the site, with no cloud. The same base now carries 14 apps. The first version, for a battery maker overseas, is built and waiting for its acceptance test.</p>
      <p><a href="https://deeghayu.netlify.app/work/ppe-safety-platform">Read the full story</a> | <a href="https://sgx-ppe.netlify.app/">Demo</a></p>
    </td>
    <td width="50%" valign="top">
      <img src="assets/coconut-counting.webp" width="100%" alt="Conveyor counting screen with boxes around items and a count line, sample data">
      <h3>Coconut counting on live conveyors</h3>
      <p>Counts each coconut on a moving belt once and shows the total on the operator's touchscreen. Live at a Sri Lankan exporter since December 2026. On two recorded clips it counted 153 of 155 and 854 of 857. A second line, with control of the conveyor itself, is being planned.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/nn-auto-car.webp" width="100%" alt="Driving simulator: a blue car with five distance beams on a real Sri Lankan road map">
      <h3>NN-Auto-Car, my master's capstone</h3>
      <p>A small neural network learns to drive on a map of 231 km of real Sri Lankan roads, right in your browser. I trained it with a genetic algorithm (GA): many drivers try, the best ones are mixed and changed a little, and the next generation begins. No ML framework and no game engine, just JavaScript. On 40 starting points it had never seen, my improved GA doubled the distance, from 514 m to 1,051 m. A well-tuned rule-based driver reached 1,009 m.</p>
      <p><a href="https://auto-car-demo.netlify.app/">Try it</a> | <a href="https://github.com/DeegayuA/NN-Auto-Car_simulator">Code</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://deeghayu.netlify.app/work/fleet-flow"><img src="assets/fleet-flow.webp" width="100%" alt="3D view of a truck yard with loading bays, demo data"></a>
      <h3>Fleet Flow</h3>
      <p>Live. Shows a busy consumer goods site which truck is at which loading bay, and how long each bay stands empty. Cameras at ten bays read a code on every truck. I am the tech lead and project manager, and I looked after the site work too: cameras, network, on-site server and remote access. Another member of the team develops the software.</p>
      <p><a href="https://deeghayu.netlify.app/work/fleet-flow">Read the full story</a></p>
    </td>
  </tr>
</table>

| Also mine to look after | What it does | Where it stands |
| --- | --- | --- |
| Oversight | An award-winning energy platform that Syntax Genie's engineers have built since 2022. I took over as project lead in October 2026 | In progress |
| EV charger load balancing | Helps simple car chargers share the power a building has left, using one energy meter | Research |
| Solar sales and service | Runs a solar business from the first phone call to the service visit, in Sri Lanka and the UK | [Live](https://solar.altavision.lk) |
| ProjectHub | Tender projects and payments. Whoever starts a payment cannot be the one who confirms it | [Live](https://power.altavision.lk) |
| Workforce attendance | Attendance and leave. One system can serve several organisations and keeps their data apart | [Live](https://attendance.altavision.lk) |
| Energy meter dashboard | Shows homes and apartments how much electricity they use, and costs almost nothing to run | Working |
| AmpereArc website | Product catalogue, serial number check, and instant prices for 3D prints | [Live](https://amperearc.com) |
| [LogPup](https://deeghayu.netlify.app/work/logpup) | The tool I made to run my own team: workload, sprints, and meeting notes in English and Sinhala | [Live](https://log-pup.vercel.app/), [code](https://github.com/DeegayuA/LogPup) |

## Decisions I would make again

- **If a reading is missing, say it is missing.** On the microgrid a lost reading never turns into a zero. When the data gets old, the controls lock.
- **New AI has to beat the old way first.** The trained forecast must win on most days before anyone relies on it. It has not yet, so operators see the simple one.
- **People do the switching.** The AI suggests, a person decides. Each suggested switch goes through 17 checks, and the part that could control the plant is still locked in the code.
- **Build the base once.** PPE checks and coconut counting share the same cameras, detection and updates. Fleet Flow is moving onto it too, with its own screens.
- **Put the server on site.** Counting, safety checks and plant control keep working when the internet does not, and nobody pays a monthly cloud bill for video.
- **Test it against the simple answer.** My capstone driver is a neural network trained with a genetic algorithm (GA). My improved GA doubled its distance, from 514 m to 1,051 m. A well-tuned rule-based driver reached 1,009 m, so I call that a tie. Trained for longer, the GA reached 1,216 m, which is promising.

## How I work

- **AI writes a lot of the code. I decide what ships.** I write the specification and the acceptance tests, and nothing goes in without proof that it works. I also made a Claude Code skill that gives each task to the cheapest model that can do it well.
- **Mini PCs take the night shift.** I built a tool that sets up small Linux machines over SSH and keeps a session open for each project. Long jobs finish while I sleep.
- **I think about cost and uptime from the start.** Things should keep working on the day the internet fails. If a site is down, visitors get a page that explains what happened in plain words.
- **I like the hands-on part.** I have set up CCTV, networks and home automation at more than ten sites, including a hospital.
- **My hobby looks like my job.** At home I run a small server cluster and play with AI agents such as Hermes Agent and OpenClaw.
- **I enjoy teaching.** I was a visiting lecturer until October 2026 and a teaching assistant before that. Now I mentor interns at work.

## Background

| When | What | Where |
| --- | --- | --- |
| Apr 2025 to now | Research and Development Engineer, tech lead | Alta Vision PLC |
| Sep 2025 to Oct 2026 | Visiting Lecturer: web, mobile and AI | Gampaha Wickramarachchi University of Indigenous Medicine |
| Jul 2024 to Mar 2025 | Graduate Teaching Assistant | Physics and Electronics, University of Kelaniya |
| Apr 2025 to now | Master of Data Science & AI, capstone finished | University of Moratuwa |
| Aug 2024 to Nov 2025 | Master of Information Technology, graduated | University of Kelaniya |
| 2021 to 2024 | BSc in Physical Science: computing, electronics, physics | University of Kelaniya |

<details>
<summary><b>Competitions, conference abstracts and certifications</b></summary>

### Competitions

- Second Runner-Up, Sky of Icarus custom-drone competition, by IESL (Institution of Engineers Sri Lanka)
- Merit, Open Day Robotic Competition, by NERDC (National Engineering Research and Development Centre)
- Participant, Robot Battles, by Uva Wellassa University

### Conference abstracts ([Google Scholar](https://scholar.google.com/citations?user=O4WlC5IAAAAJ))

- **Autonomous quadcopter-based intelligent irrigation system for enhancing crop care.** Vimansa, Adhikari, Rathnayaka, Dilshan, Attanayake et al. ICAPS 2024, University of Kelaniya.
- **A cost-effective and adaptable queue management system to increase efficiency in patient queue management.** Adhikari, Gunarathna, Bandara, Gunawardana et al. ICAPS 2024, University of Kelaniya.
- **Wireless pager system for enhancing emergency communication in hospital environment.** Gunarathna, Adhikari, Bandara, Gunawardana et al. ICAPS 2024, University of Kelaniya.

### Certifications

- **NVIDIA:** [Fundamentals of Deep Learning](https://learn.nvidia.com/certificates?id=1tO0Ys3ITkGJkXM3sgBKrQ) (2025), [Fundamentals of Accelerated Data Science](https://learn.nvidia.com/certificates?id=P7Hq1rEUS6OwvnVGGaNDow) (2025)
- **AWS Academy:** Machine Learning for Natural Language Processing (2025), Generative AI Foundations (2025), Data Engineering (2025)
- **freeCodeCamp:** [JavaScript Algorithms and Data Structures](https://www.freecodecamp.org/certification/deeghayu_adhikari/javascript-algorithms-and-data-structures-v8) (2024), [Machine Learning with Python](https://www.freecodecamp.org/certification/deeghayu_adhikari/machine-learning-with-python-v7) (2023), [Responsive Web Design](https://www.freecodecamp.org/certification/deeghayu_adhikari/responsive-web-design) (2023)

</details>

Smaller and older work: [PPE Guard](https://github.com/DeegayuA/PPE-demo) (one-command PPE detection prototype), [SnapLearn](https://github.com/DeegayuA/SnapLearn) (Android assignment helper), [hospital asset management](https://github.com/DeegayuA/asset-management-system), solar plant SCADA (where the microgrid platform started), AmpereArc factory ERP (first version), Solar Battery Solucion (bilingual product site), LifeSight (camera assistant for low vision), GreenWing (drone-assisted irrigation) and a patient queue system.

Pictures marked sample or demo data do not show real client numbers. If something here helped you, you can [buy me a coffee](https://buymeacoffee.com/deeghayu).
