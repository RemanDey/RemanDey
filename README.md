<div align="center">

<img src="assets/header.svg" width="100%" alt="Reman Dey. Engineering Physics at IIT Mandi, software for the Team Deimos Mars rover, and autonomous drones." />

[![Portfolio](https://img.shields.io/badge/Portfolio-e06c3b?style=for-the-badge)](https://remandey.github.io/my-portfolio)
[![Resume](https://img.shields.io/badge/Resume-1f3a5f?style=for-the-badge)](resume.pdf)
[![YouTube](https://img.shields.io/badge/YouTube-c4302b?style=for-the-badge)](https://www.youtube.com/@reman_dey)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0a66c2?style=for-the-badge)](https://linkedin.com/in/remandey)
[![Email](https://img.shields.io/badge/Email-30363d?style=for-the-badge)](mailto:reman.airport@gmail.com)

</div>

Hi, I'm Reman! I study Engineering Physics at **IIT Mandi** and write robot autonomy software: ROS 2 navigation, perception, and the glue that holds them together. I build for **[Team Deimos](https://github.com/Team-Deimos-IIT-Mandi)**, our Mars rover team, and for the **[Robotronics Club](https://github.com/the-robotronics-club)**'s drones.

## What I do

| | |
|:--|:--|
| **Robot autonomy** | Navigation, path planning and mission state machines with ROS 2 Humble, Nav2 and TF2 |
| **Perception** | Detection, segmentation and 3D semantic mapping with PyTorch, OpenCV, YOLO and SAM 2 |
| **Drones and simulation** | GPS-denied flight with PX4, ArduPilot and Gazebo |
| **Embedded** | Motor control and sensors on STM32, ESP32, ESP8266, Arduino and Raspberry Pi; PCB prototyping |
| **Machine learning and apps** | scikit-learn, CatBoost, RAG and the Gemini API, served with FastAPI, Flask and React |
| **Languages and tools** | Python · C++ · C · JavaScript · HTML/CSS · Docker · Git · Linux |

## Code I build with other people

| Project | What it is | My part |
|:--|:--|:--|
| [**gps-denied-vtol**](https://github.com/DEEPAKSINGLA-byte/gps-denied-vtol) | Autonomous quadrotor that flies without GPS (MIT licensed) | Co-developer |
| [**rovercore**](https://github.com/Team-Deimos-IIT-Mandi/rovercore) | Team Deimos's ROS 2 autonomy stack | Trail follower ([#1](https://github.com/Team-Deimos-IIT-Mandi/rovercore/pull/1)), project documentation ([#4](https://github.com/Team-Deimos-IIT-Mandi/rovercore/pull/4)) |
| [**Quadcopter**](https://github.com/the-robotronics-club/Quadcopter) | The Robotronics Club's ROS 2 and PX4 stack for indoor flight | Top contributor by commits, in a team of five |
| [**Semantic mapping**](https://github.com/RemanDey/interiit-robotics-practice) | A TurtleBot 4 that maps objects in 3D, then drives to the one you pick | Main developer, in a team of three |

## Mission: Mars rover

You can't joystick a rover on Mars, so ours has to think for itself. My share of [**rovercore**](https://github.com/Team-Deimos-IIT-Mandi/rovercore), the team's ROS 2 autonomy stack:

- **Fuel-trail follower:** fits a polynomial to the trail, so the rover looks ahead instead of staring at its own wheels
- **Artificial Potential Field planner:** Nav2 was too heavy for our onboard computer, so I wrote something that wasn't
- **Hill-peak detection:** finds the top of the hill inside a geofence, to within 0.5 m
- **Basalt-rock detection model:** 76% accurate. The other 24% keeps me humble
- [**Night mission pipeline**](https://github.com/RemanDey/arc-night-mission): five autonomous tasks, one state machine, and a web dashboard for the nervous humans

## Featured: a drone that never asks for directions

A VTOL quadrotor that finds its way and dodges obstacles **without GPS**, co-developed for our Design Practicum course. It streams LiDAR and camera data to a laptop, where Nav2 plans the path and YOLOv8 + SAM 2.1 work out what everything is (32 ms per frame on a laptop GPU). [**See the code →**](https://github.com/DEEPAKSINGLA-byte/gps-denied-vtol)

| Autonomous flight | Simulation | Camera segmentation |
|:--:|:--:|:--:|
| [![Autonomous flight video](https://img.youtube.com/vi/y1GYuHiDs4U/mqdefault.jpg)](https://youtu.be/y1GYuHiDs4U) | [![Simulation video](https://img.youtube.com/vi/bwV-gUs8EIc/mqdefault.jpg)](https://youtu.be/bwV-gUs8EIc) | [![Segmentation video](https://img.youtube.com/vi/XxDwwBQxVR0/mqdefault.jpg)](https://youtu.be/XxDwwBQxVR0) |

- Flew a square path among trees, outdoors, at night, with nobody touching the sticks
- Drifted 1.6 m in a 7-minute hover without GPS. The target was 5 cm, so we're not done yet
- Flew 26 times in simulation, where crashing is free. We took full advantage

## From lasers to Mars rovers

<img src="assets/timeline.svg" width="100%" alt="Project timeline: Laser transceiver (2016), Hovercraft (2018), Tesla turbine (2020), 6-DOF robot arm (Apr 2026), Mars rover (May 2026), Wavefront sensing (Jun 2026), Semantic mapping (Sep 2026), GPS-denied drone (Aug–Dec 2026)" />

## Research

- **Weather models for the Himalayan region**, IIT Mandi (May to July 2026, under Prof. Sarita Azad): trained a physics-informed neural network to predict temperature
- **Centre for Human-Computer Interaction**, IIT Mandi (June to July 2026): classified hand gestures from EMG signals to drive a mobile rover

## Please press the buttons

These are live. Try to break them, and tell me if you do.

| | Project | What it does |
|:--|:--|:--|
| [**▶&nbsp;Open**](https://remandey-segmentation.hf.space) | [**Segment by description**](https://github.com/RemanDey/interiit-kp-practice) | Ctrl+F for photos: describe a thing, get a pixel mask of every match. YOLO-World + SAM 2, no training needed. |
| [**▶&nbsp;Open**](https://chatbot-josaa-iitmandi-mirror.onrender.com/) | [**JoSAA RAG chatbot**](https://github.com/RemanDey/chatbot-josaa-backend-api) | Reads the official IIT Mandi admission documents so you don't have to. Hybrid search and reranking. |
| [**▶&nbsp;Open**](https://docu-quiz.onrender.com/) | [**DocuQuiz**](https://github.com/RemanDey/pdf-question-generator) | Turns your PDF into a quiz at three difficulty levels. Your notes, but they fight back. |
| [**▶&nbsp;Open**](https://cardisoft.vercel.app) | **Cardisoft** | Predicts coronary artery disease and explains its reasoning. A research prototype, not your doctor. |

<sub>Some of these live on free hosting and nap between visitors. Give them a minute to wake up.</sub>

## Demo reel

Proof that it all worked at least once, with the camera on.

| Drone explores a maze and finds people | Mars rover finds and maps tools | Robot navigates by object |
|:--:|:--:|:--:|
| [![Maze exploration drone video](https://img.youtube.com/vi/QCpkPOnU6uw/mqdefault.jpg)](https://youtu.be/QCpkPOnU6uw) | [![Mars rover tool mapping video](https://img.youtube.com/vi/vFaJKrA662Q/mqdefault.jpg)](https://youtu.be/vFaJKrA662Q) | [![Semantic navigation video](https://img.youtube.com/vi/6GfZZ-54O8o/mqdefault.jpg)](https://youtu.be/6GfZZ-54O8o) |
| Better at mazes than I am. Simulated, with human detection and live mapping | Never loses a wrench. Swerve drive in simulation, with YOLO + SAM | Ask for a chair and it drives to the chair, using its own [semantic map](https://github.com/RemanDey/interiit-robotics-practice) |

<details>
<summary><b>More videos (the deleted scenes)</b></summary>
<br/>

| Drone delivery fleet | Segment anything you describe | Cardisoft walkthrough |
|:--:|:--:|:--:|
| [![Drone fleet simulator video](https://img.youtube.com/vi/_6_5bGKiucE/mqdefault.jpg)](https://youtu.be/_6_5bGKiucE) | [![Text-based segmentation video](https://img.youtube.com/vi/Y62N2Kmhm80/mqdefault.jpg)](https://youtu.be/Y62N2Kmhm80) | [![Cardisoft video](https://img.youtube.com/vi/PAXuFJdadwM/mqdefault.jpg)](https://youtu.be/PAXuFJdadwM) |
| Ten simulated drones, one live dashboard, zero tips expected | You type it, the model finds it | Machine learning with a lot of heart. In 3D |

**Fresh off the channel**

<!-- VIDEOS:START -->
- [Autonomous UAV Maze Exploration with Human Mapping](https://youtu.be/QCpkPOnU6uw) (16 Dec 2026)
- [Autonomous Rover(Swerve Drive) \| YOLO + SAM Based Object Detection &amp; Spatial Mapping in ROS 2](https://youtu.be/vFaJKrA662Q) (23 Nov 2026)
- [Real-Time Autonomous Outdoor Drone Exploration &amp; Mapping \| ROS 2 + Explore Lite](https://youtu.be/y1GYuHiDs4U) (21 Nov 2026)
<!-- VIDEOS:END -->

**Rovers and navigation**
- [Building a semantic map in Gazebo](https://youtu.be/hlkvebxDmKA)
- [Testing rover navigation scripts on a TurtleBot 4 with Nav2](https://youtu.be/fMdsssxtPl4)
- [Nav2 and SLAM Toolbox with TurtleBot 4](https://youtu.be/967AlS-ijd4)
- [Live segmentation on a TurtleBot 4](https://youtu.be/uJdJFCeqA0Y)
- [Hill climbing in ROS 2 and Gazebo](https://youtu.be/BiaeZvCNqRc)
- [Basic rover package with Nav2](https://youtu.be/aeHT0lYgHI8)
- TurtleBot in a custom world: [part 1](https://youtu.be/m50MzOIWM-4), [part 2](https://youtu.be/MjLfsCv8QuE)

**Drones**
- [Drone fleet telemetry and simulation, version 1](https://youtu.be/Uo0r4DJiyb4)
- [PX4 takeoff and landing in Gazebo](https://youtu.be/llQ6FosUVVo)
- [Hybrid VTOL takeoff in PX4](https://youtu.be/8UNI8khIg1E)

**Perception**
- [Custom YOLO11s-seg model trained on COCO and ADE20K](https://youtu.be/yKyAMs5Lchg)
- [SAM 3D demo](https://youtu.be/3fwZb0jhs1U)
- [Point cloud generation](https://youtu.be/7-MWoL8VDtM)

**Hardware and arms**
- [Custom C++ hardware abstraction layer over CAN and UART](https://youtu.be/Mngrw9pWEhQ)
- [Pick and place with a robot arm in simulation](https://youtu.be/I548Vjt7d7I)
- [Inverse kinematics with IKPy](https://youtu.be/3yz5Bckiil8)

</details>

## Achievements

- 🥈 **2nd place**, Zentej Hackathon (AI/ML track), for detecting AI-generated faces
- ✈️ **14th of 200** selected candidates, IIT Bombay Techfest theoretical submission on Aircraft Details
- ☀️ **0.69 Dice score**, [Solar Flare Filament Segmentation](https://www.kaggle.com/competitions/filament-segmentation-2026) on Kaggle

## More

<details>
<summary><b>Hardware and physics builds (things you can trip over)</b></summary>
<br/>

| Project | What it is |
|:--|:--|
| [**Micro-rover**](https://github.com/RemanDey/micro-rover) | Low-cost ESP8266 rover driven from a browser over Wi-Fi, with full build documentation |
| [**6-DOF arm control**](https://github.com/RemanDey/team-deimos-arm-control-track-c) | STM32F407 joint control. Every encoder wanted the same I²C address, so a multiplexer keeps the peace |
| [**Wavefront sensing**](https://github.com/RemanDey/bah2026) | Shack-Hartmann adaptive optics simulator, built for ISRO's Bharatiya Antariksh Hackathon |
| [**Line-following robot**](https://github.com/RemanDey/line-following-robot) | Arduino, five IR sensors, a PID loop and exactly one job |
| [**IMU mouse**](https://github.com/RemanDey/imu-mouse) | Turns a phone's gyroscope into an air mouse, for when the desk is too far away |
| **Tesla turbine** (2020) | A turbine with no blades. Viscosity and the boundary layer do all the work |
| **Hovercraft** (2018) | Working hovercraft designed from fluid dynamics first principles |
| **Laser transceiver** (2016) | Free-space optical link between a laser transmitter and receiver |

</details>

<details>
<summary><b>Recently pushed</b></summary>
<br/>

Updated daily by a script, because of course I automated it.

<!-- RECENT:START -->
| Project | What it is | Language | Last push |
|:--|:--|:--|:--|
| [**my-portfolio**](https://github.com/RemanDey/my-portfolio) | My own portfolio | HTML | 27&nbsp;Sep&nbsp;2026 |
| [**problem-library**](https://github.com/RemanDey/problem-library) | A lightweight static problem repository built with HTML, CSS, JavaScript, and MathJax for hosting structured… | HTML | 23&nbsp;Sep&nbsp;2026 |
| [**xpecto-27**](https://github.com/RemanDey/xpecto-27) | The repository for xpecto 27. IT is made in RUST and html, css, js for pure speed | HTML | 3&nbsp;Sep&nbsp;2026 |
| [**vector**](https://github.com/RemanDey/vector) | A personal tracking dashboard designed to keep your workflow on track and your commits consistent. | HTML | 21&nbsp;Aug&nbsp;2026 |
| [**predicting-smartphone-addiction**](https://github.com/RemanDey/predicting-smartphone-addiction) | Predicting smartphone addiction thorigh machine learning | Jupyter Notebook | 5&nbsp;Aug&nbsp;2026 |
<!-- RECENT:END -->

</details>

## Telemetry

All systems nominal. The snake is fed daily.

<img src="assets/telemetry.svg" width="100%" alt="GitHub activity: contributions per week, streaks, public projects, and the languages used most" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RemanDey/RemanDey/output/github-contribution-grid-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/RemanDey/RemanDey/output/github-contribution-grid-snake.svg" width="100%" alt="Snake eating the contribution graph" />
</picture>

---

<div align="center">

Building robots, bending light or teaching machines to see? **[Let's talk.](mailto:reman.airport@gmail.com)**

*"The universe is my playground. I just happen to build in it."*

</div>
