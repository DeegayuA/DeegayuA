<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Deeghayu Adhikari, AI and industrial IoT tech lead. A line diagram of a microgrid: solar, batteries, wind, the grid and a standby generator feed three metered loads. Readings flow to an AI energy manager that forecasts 48 hours ahead. What comes back is advice only; people do the switching.">
</picture>

I lead projects that connect factory and power-plant equipment to AI, and to screens people can trust. Controllers, meters and cameras go in at one end. Clear decisions come out at the other.

R&D engineer at Alta Vision PLC, Sri Lanka. Tech lead and architect on the systems below.

**[Portfolio](https://deeghayu.netlify.app)** | [CV](https://deeghayu.netlify.app/cv/Deeghayu_Adhikari_CV.pdf) | [LinkedIn](https://www.linkedin.com/in/deeghayu-adhikari-1994051a3/) | [Email](mailto:deeghayuadhikari01@gmail.com)

Open to interesting conversations and selected freelance projects.

## Rajarata University microgrid

<img src="assets/microgrid.webp" width="100%" alt="3D model of the campus energy yard with solar panels, battery building and wind turbine, and live reading cards floating above the equipment">

**Live at the plant.** One control screen for solar, batteries, a wind turbine, the grid and a diesel generator on a working campus. It talks to a Siemens PLC over S7 and to nine three-phase meters over MQTT, and draws the plant as a live diagram and a 3D campus. A switching command needs the right role, a PIN and a confirmation, and wherever the plant can report the new position, only that report counts as done.

### The AI energy manager inside it

<img src="assets/energy-manager.webp" width="100%" alt="AI energy manager screen with solar and load for the day, the forecast after now, and shaded bands for the likely range">

**Live, advice only.** Every 15 minutes it forecasts solar and load for the next 48 hours with a likely range, weighs possible power cuts, and plans the next six hours with a stochastic mixed-integer solver (HiGHS). Each plan is signed, and operators see the reason for each step.

It switches nothing yet, on purpose. A LightGBM model is trained every night, but it may only be used once it beats the simpler forecast, and so far it has not.

## IESL digital platform

<img src="assets/iesl.webp" width="100%" alt="Diagram of the plan: a website, mobile apps and a member information system above one shared backend that holds identity, services and records">

**In progress.** I am tech lead for the new website, mobile apps and Member Information System of the Institution of Engineers Sri Lanka, the country's professional body for engineers. Three products, one member behind all of them.

A website prototype runs today. For the member system the team started with the work itself: how the institution's departments do things now, written down for IESL to correct before any screen is designed.

## More of what I lead

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://deeghayu.netlify.app/work/ppe-safety-platform"><img src="assets/camera-safety.webp" width="100%" alt="Workers in a photo outlined by the software, each with the protective equipment it found"></a>
      <h3>PPE and camera safety platform</h3>
      <p>Watches the cameras a site already has, follows each person and checks the protective equipment their zone needs. One offline server, no cloud, and one base for several products: 14 apps today. The first version, for a battery maker overseas, is built; the acceptance test is next.</p>
      <p><a href="https://deeghayu.netlify.app/work/ppe-safety-platform">Walkthrough</a> | <a href="https://sgx-ppe.netlify.app/">Demo</a></p>
    </td>
    <td width="50%" valign="top">
      <img src="assets/coconut-counting.webp" width="100%" alt="Conveyor counting screen with boxes around items and a count line, sample data">
      <h3>Coconut counting on live conveyors</h3>
      <p>Live at a Sri Lankan coconut exporter since December 2026. Counts each coconut once and shows the batch on the operator's touchscreen over Modbus TCP. On two recorded clips: 153 of 155 and 854 of 857. A second line with conveyor control is in planning.</p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/nn-auto-car.webp" width="100%" alt="Driving simulator: a blue car with five distance beams on a real Sri Lankan road map">
      <h3>NN-Auto-Car, master's capstone</h3>
      <p>Completed December 2026. A small network evolves its own driving on 231 km of real Sri Lankan road map. Plain JavaScript, no ML framework, no game engine. Tested against seven other drivers on 40 unseen starts.</p>
      <p><a href="https://auto-car-demo.netlify.app/">Demo</a> | <a href="https://github.com/DeegayuA/NN-Auto-Car_simulator">Code</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://deeghayu.netlify.app/work/fleet-flow"><img src="assets/fleet-flow.webp" width="100%" alt="3D view of a truck yard with loading bays, demo data"></a>
      <h3>Fleet Flow</h3>
      <p>Live. Shows a high-volume consumer goods site which truck is at which loading bay, and how long each bay stands empty. Cameras at ten bays read a code on each truck; the platform turns the reads into a live board and reports. I led it as architect and project manager, site work included: cameras, network, on-site server and remote access.</p>
      <p><a href="https://deeghayu.netlify.app/work/fleet-flow">Walkthrough</a></p>
    </td>
  </tr>
</table>

| Also in my care | What it does | State |
| --- | --- | --- |
| Oversight | Award-winning energy platform built by the Syntax Genie engineering team since 2022; I have led it since October 2026 | In progress |
| EV charger load balancing | An MQTT energy meter tells simple OCPP chargers how much power is left | Research |
| Solar sales and service | Leads, quotations, field service and finance; one deployment for Sri Lanka and the UK | [Live](https://solar.altavision.lk) |
| ProjectHub | Tender projects and payments; whoever starts a payment cannot confirm it | [Live](https://power.altavision.lk) |
| Workforce attendance | Attendance and leave for several organisations from one deployment, each with its own data | [Live](https://attendance.altavision.lk) |
| Energy meter dashboard | Electricity use for homes and apartments over MQTT, at close to no running cost | Working |
| AmpereArc website | Catalogue, serial check, partner API and 3D-print quotes worked out in the browser | [Live](https://amperearc.com) |
| [LogPup](https://deeghayu.netlify.app/work/logpup) | My own tool for running my team: workload, sprints, meeting notes in English and Sinhala | [Live](https://log-pup.vercel.app/), [code](https://github.com/DeegayuA/LogPup) |

## Calls I would make again

- **Show nothing before showing something wrong.** On the microgrid, a lost reading appears as missing. It never becomes a zero, and controls lock when data is old.
- **Make the AI earn its place.** The trained forecast has to beat a plain statistical one on most days before it goes live. It has not yet, so operators see the plain one.
- **Keep people on the switch.** The energy manager plans, 17 checks stand in front of every proposed switch, and the write path stays locked in code until there is evidence to open it.
- **One base, many products.** PPE checks and coconut counting share the same cameras, detection, events and updates, and Fleet Flow is moving onto them. Each product keeps its own rules and screens.
- **One server on site before any cloud.** Counting, safety checks and plant control keep working when the internet does not, and there is no monthly bill for video.
- **Say when the simple answer wins.** My capstone's evolved driver scored no better than a well-tuned rule-based one. The report says so.

## How I work

- **AI agents write, evidence decides.** I set the specification, the acceptance test and the review. My own Claude Code skill gives each task to the cheapest model that can do it, pauses before usage limits and accepts nothing without proof.
- **Mini PCs that never sleep.** A tool I built prepares small Linux machines over SSH and keeps a session running for each project, so long jobs finish overnight.
- **Uptime on a budget.** Offline first, helper servers that can share the cameras, a local language model on the same box, and an error page that tells people in plain words what happened.
- **Hands on the hardware.** Home automation with Home Assistant, CCTV installation and network set-up at more than ten sites, including a hospital. It keeps the software honest.
- **Play at home, too.** My hobby projects are a home server cluster and open-source AI agents such as Hermes Agent and OpenClaw. Hermes runs all day on one of my mini PCs.
- **Teach it forward.** Visiting lecturer in web, mobile and AI until October 2026, teaching assistant before that, and mentor to interns now.

## From the field up

| Layer | What I use |
| --- | --- |
| Field | Siemens S7, MQTT, Modbus TCP and RTU, OPC UA, OCPP 1.6J, RTSP and ONVIF cameras, ESP32 |
| Servers and network | Linux, Windows, Docker, Caddy, mutual TLS, SSH, VPN, on-site servers with cloud where it pays |
| AI | ONNX Runtime, PyTorch, D-FINE, YOLO, ByteTrack, LightGBM, HiGHS, llama.cpp |
| Data | PostgreSQL, TimescaleDB, InfluxDB, Redis, SQLite, Firebase |
| Apps | TypeScript, Next.js, React, Node.js, Bun, Python, FastAPI, Three.js |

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

Smaller and older work: [PPE Guard](https://github.com/DeegayuA/PPE-demo) (one-command PPE detection prototype), [SnapLearn](https://github.com/DeegayuA/SnapLearn) (Android assignment helper), [hospital asset management](https://github.com/DeegayuA/asset-management-system), GreenWing (drone-assisted irrigation) and a patient queue system.

Screens marked sample or demo data do not show a client's figures. If something here helped you, you can [buy me a coffee](https://buymeacoffee.com/deeghayu).
