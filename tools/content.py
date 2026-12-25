# All site content lives here. Edit, then run:  python3 tools/build.py
# Text fields may contain simple HTML (<b>, <a>, <code>).

SITE = dict(
    url="https://divamtrivedi.com", name="Divam Trivedi", role="Robotics Engineer",
    location="Boston, MA", status="Authorized to work in the US",
    email="divam.trivedi@gmail.com",
    github="https://github.com/Divam-Trivedi",
    linkedin="https://www.linkedin.com/in/divam-trivedi-62615516b/",
    instagram="https://instagram.com/pixelated_brains",
    formspree="https://formspree.io/f/mrbnywrd",
    ga="G-SSMPVZ1XWN",
    headline="I build robots that <em>perceive, decide and act</em>, then measure how well they do.",
    summary=("I'm a robotics engineer with an M.S. from WPI. For my thesis I wrote the full software stack for a two-armed nursing robot "
             "(perception, navigation and manipulation) and tested it over 200 pick-and-place trials. My work centres on perception and "
             "state estimation, from visual-inertial odometry and stereo vision to imitation learning, and I'm most interested in robots "
             "that can handle things they have never seen."),
    desc="Divam Trivedi, robotics engineer. Perception-driven autonomy, visual-inertial state estimation and full-stack ROS2 systems. M.S. Robotics, WPI.",
)

NEXT = dict(
    title="Where I'm headed: removing per-object and per-task setup",
    body=("My thesis robot completed 179 of 200 pick-and-place trials, but every new object still needs a scanned mesh and a "
          "trained detector, and every task a hand-written script. I want robots that can act on things they have never "
          "seen, and know when to trust their own perception."),
)

STATS = [
    ("179/200", "pick-and-place trials on the nursing robot"),
    ("24/30", "autonomous navigation trials in a mock hospital"),
    ("30 Hz", "C++ MSCKF visual-inertial odometry on a laptop CPU"),
    ("&lt;0.5 cm", "3D position error tracking firebrands at 10 Hz"),
]

DOCS = [
    ("Research Portfolio", "12 pages: thesis, firebrand tracking, VIO, ACT, control", "/docs/Divam_Trivedi_Research_Portfolio.pdf"),
    ("M.S. Thesis (WPI)", "Autonomous Perception for a Mobile Manipulator Nursing Robot, 2026", "https://digital.wpi.edu/concern/etds/qf85ng84b"),
    ("B.E. Thesis (RVCE)", "SfM-based 3D reconstruction using robotic perception, 2024", "/BE_Thesis.pdf"),
    ("Résumé", "PDF", "/docs/Divam_Trivedi_Resume.pdf"),
]

# group: research | industry.  page: slug of a case study (or None)
EXPERIENCE = [
    dict(group="research", org="Master's Thesis · HiRo Lab, WPI", role="Autonomous Perception for a Bi-Manual Nursing Robot (IONA)",
         when="Jan 2025 – May 2026", where="Worcester, MA", page="nursing-robot",
         pts=["Owned all software: perception, navigation, task execution, and the ROS1–ROS2 TCP/UDP bridge.",
              "Two pose estimators (PoseMate, LazyPose) chosen per object; 179/200 pick-and-place and 24/30 navigation trials in a mock hospital."]),
    dict(group="research", org="Fire Protection Engineering, WPI", role="Research Intern · Stereo Vision for 3D Firebrand Tracking",
         when="Oct 2025 – Apr 2026", where="Worcester, MA", page="firebrand-tracking",
         pts=["Calibrated stereo pipeline with two hardware-triggered Basler ace2 cameras; &lt;0.5 cm 3D position error at 10 Hz.",
              "Two-color ratio pyrometry calibration for 600–1100 °C objects from a single camera.",
              'Python and LabVIEW software for <a href="/projects/cone-calorimeter/">cone calorimeter</a> experiments: 14+ sensor channels, live heat release rate.']),
    dict(group="research", org="Indian Institute of Science (IISc)", role="Research Intern · AI & Robotics Lab",
         when="Oct 2023 – Jun 2024", where="Bangalore, India", page="sfm-reconstruction",
         pts=["Camera–LiDAR fusion and calibration on a Jetson Nano; autonomous 360° capture with LiDAR-visual SLAM relocalization at 10 Hz.",
              "Cut depth-fusion and reconstruction latency by 15%. This became my B.E. thesis."]),
    dict(group="research", org="DRDO (LRDE) · RV College of Engineering", role="Research Student · Irregular-Subarray Adaptive Beamforming",
         when="2022 – 2024", where="Bangalore, India", page="beamforming",
         pts=["Funded by LRDE, DRDO Bangalore. Irregular polyomino-tiled subarrays cut the peak sidelobe from −12.8 to −23 dB with ≈40 dB jammer nulls on a 1536-element array.",
              "Built an SMI beamformer in VHDL on a custom 20-bit floating-point library (Kintex-7); under 0.5% weight error against MATLAB."]),
    dict(group="industry", org="Nokia", role="Machine Learning Intern", when="Dec 2022 – Dec 2023", where="Bangalore, India",
         pts=["Built a parameterized digital twin of a 4G LTE network that reproduces RACH and handover behavior, so changes can be tested without touching a live network.",
              "Trained a model that predicts whether a cell-ID (PCI) change will help or harm the network; 20% better than analytical methods against simulated ground truth."]),
    dict(group="industry", org="Hewlett Packard Enterprise", role="Software Engineering Intern (Project Lead)", when="Feb 2023 – Jun 2023", where="Bangalore, India",
         link=("GitHub", "https://github.com/Divam-Trivedi/Kubernetes-Threat-Identification-Framework.git"),
         pts=["Led 5 interns through requirements, sprint planning and code review.",
              "Fixed 15+ runtime vulnerabilities across 3 Kubernetes clusters; cut mean time to anomaly detection by 25% with Falco, Cilium and Prometheus."]),
]

SERVICE = [
    ("Spring 2025", "Grader, RBE 2001 and RBE 2002", "WPI Robotics Engineering"),
    ("Summer 2023", "Instructor, Python and ML course", ""),
    ("2022 – 2024", "Head of Machine Learning", "CIRQuIT, quantum computing research group, RVCE"),
    ("2022 – 2023", "President, Coding Club", "RV College of Engineering"),
    ("2023 – 2024", "Student Placement Coordinator, Batch of 2024", "RVCE. Liaison between students, companies and faculty; organized placement events"),
    ("2021 – 2023", "Member, Astra Robotics", "RV College of Engineering"),
]

PUBS = ["K. A. Nethravathi, S. Vadada, D. Trivedi, A. P. Jayanthi. “Comparison of collision avoidance and path planning algorithms for unmanned surface vehicle.” <i>ICT for Sustainable Development</i>, Springer Nature, 2023, pp. 309–323."]
AWARDS = ["Dr. Glenn Yee Graduate Student Tuition Award, WPI Robotics Engineering (Spring 2026)",
          "3rd place, Precision Neuroscience Brain-Computer Interface Hackathon (Jan 2026)",
          "Best Outstanding Extracurriculars Award, RV College of Engineering (2024)"]

EDUCATION = [
    ("2024 – 2026", "Worcester Polytechnic Institute", "M.S. Robotics · GPA 3.90 / 4.00<br>Coursework: Foundations of Robotics, Robot Controls, Robot Dynamics, Computer Vision, Machine Learning for Robotics, Human-Robot Interaction"),
    ("2020 – 2024", "RV College of Engineering", "B.Eng. Electronics &amp; Communication · GPA 8.90 / 10 (≈ 3.85 / 4.00 on the US scale)"),
]

SKILLS = {
    "Perception & state estimation": "Visual SLAM (RTAB-Map) · VIO (MSCKF/EKF) · 6-DoF pose estimation · Camera–LiDAR fusion · Structure-from-Motion · Bundle adjustment · Point clouds · OpenCV · Eigen",
    "Robotics & control": "ROS2 Humble / ROS1 Noetic · rclcpp · TF2 · MoveIt · URDF · PD / LQR · Trajectory planning · Gazebo · MuJoCo · Isaac Sim (basic)",
    "ML & vision": "PyTorch · TensorFlow · YOLO · RAFT · Detectron2 · Transformers (ACT, ViT) · Open3D · TensorRT (basic)",
    "Systems": "C++17 · Python · Bash · Linux · Docker · Git and CI/CD · AWS (EC2, S3, Firehose, EventBridge) · Snowflake",
    "Hardware": "Jetson Nano · RealSense D435 · Fetch Freight 100 · Kinova Gen3 · UR10 · Velodyne VLP-32 · CrazyFlie · Basler ace2",
}

# Case-study cards on the home page, in order. href is absolute.
CASES = [
    ("nursing-robot", "Master's Thesis: Autonomy for a Bi-Manual Nursing Robot", "RTAB-Map navigation, hybrid 6-DoF pose estimation, MoveIt manipulation and a human-proximity safety stop.", "179/200 pick-and-place · 24/30 navigation", "2025–26", "/assets/video/iona-pick.jpg"),
    ("firebrand-tracking", "Stereo Vision for 3D Firebrand Tracking", "Calibrated stereo triangulation plus two-color pyrometry for burning embers.", "&lt;0.5 cm at 10 Hz", "2025–26", "/assets/img/firebrand/stereo.svg"),
    ("vio", "Visual-Inertial Odometry: Classical vs. Learned", "A stereo MSCKF in C++ and a learned fusion model on a 10,000-frame Blender dataset.", "30 Hz · fusion 31–34% better than vision", "2025", "/assets/img/vio/blender.jpg"),
    ("einstein-vision", "Einstein Vision: Autonomous Driving Perception", "Dashcam video from a Tesla turned into a 3D scene of cars, lanes, signs and pedestrians.", "13 sequences · 12 FPS overlay", "2025", "/assets/img/einstein/highway.jpg"),
    ("sfm-reconstruction", "SfM-Based 3D Reconstruction (B.E. Thesis)", "A mobile robot fuses camera and LiDAR, circles an object on its own and reconstructs it in 3D.", "~3 cm calibration at 3 m · −15% latency", "2023–24", "/assets/img/sfm-recon/synthetic-recon.jpg"),
    ("sfm-nerf", "Structure from Motion and NeRF", "Camera poses and 3D points from five photos, written from scratch, then neural view synthesis.", "3.51 → 1.92 px reprojection error", "2025", "/assets/img/sfm-nerf/ransac.jpg"),
    ("act-imitation", "Reinforcement and Imitation Learning", "ACT for peg insertion on a UR10, and DDPG and A3C for picking with a Kuka arm.", "Coverage beats count", "2025", "/assets/img/act/mujoco.jpg"),
    ("beamforming", "Irregular-Subarray Beamforming for DRDO", "Polyomino-tiled subarrays and an SMI beamformer built in VHDL on a Kintex-7 FPGA.", "−23 dB sidelobes · ≈40 dB nulls", "2022–24", "/assets/img/drdo/tiling-12cell.jpg"),
    ("crazyflie", "CrazyFlie Control, Sim-to-Real", "Cascaded PD and LQR with polynomial trajectories, no motion capture.", "Real flights, 9 cm RMSE", "2025", "/assets/img/crazyflie/crazyflie2.jpg"),
    ("ai-orchestrator", "AI Orchestrator: Multi-Provider LLM App", "Switch between OpenAI, Anthropic, Gemini, DeepSeek and local models mid-chat.", "25 early users · macOS, Windows, Linux", "2026", "/assets/img/ai-orchestrator/app.jpg"),
]

# Other projects: (year, title, one-liner, metric, tags, page slug)
OTHER = [
    ("2026", "FleetPulse: Robot Fleet Telemetry", "A simulated robot fleet streaming through AWS into Snowflake, with failure prediction and alerts.", "1.6M records", "systems ml", "fleetpulse"),
    ("2026", "Job Tracker", "Reads job emails through the Gmail API, classifies them with an LLM and tracks every application.", "4 LLM providers", "systems ml", "job-tracker"),
    ("2026", "BCI Hackathon: Edge ML (3rd place)", "CNN-LSTM quantized and pruned to classify brain signals on an ESP32.", "85% · &lt;32 ms · 140 KB", "ml", "bci-edge-ml"),
    ("2025", "Cone Calorimeter Software", "Sensor calibration and live heat release rate for fire experiments.", "14+ channels", "systems", "cone-calorimeter"),
    ("2025", "Learning Kinematics and Push Dynamics", "Physics integrator vs. MLP vs. a hybrid network that uses both.", "hybrid lowest MSE", "ml robotics", "push-dynamics"),
    ("2025", "Panorama Stitching and Deep Homography", "A classical stitching pipeline against supervised and unsupervised networks.", "classical won", "perception ml", "autopano"),
    ("2025", "Boundary Detection and Image Classification", "Pb-lite edges from scratch, and five CNNs compared on CIFAR-10.", "91.3% ResNet-18", "perception ml", "boundary-detection"),
    ("2024", "Gestura: Gesture-Controlled Robot", "Hand gestures mapped to ROS2 motion and gripper commands, for accessibility.", "90% · 30 Hz", "robotics", "gestura"),
    ("2024", "OpenManipulator X: Planning and Control", "LSPB trajectories, PD and impedance control, and forces estimated from motor current.", "&lt;5% error", "robotics", "openmanipulator"),
    ("2023", "Quadruped Gait Planning and Control", "Per-leg inverse kinematics and an adaptive trot on a Raspberry Pi.", "−30% stability violations", "robotics", "quadruped"),
]

# ---------------------------------------------------------------- case studies
GH = "https://github.com/Divam-Trivedi"
PAGES = {}

PAGES["nursing-robot"] = dict(
    title="Autonomy for a Bi-Manual Nursing Robot", sub="Master's thesis: an end-to-end perception, navigation and manipulation stack for IONA, the Intelligent rObotics Nursing Assistant.",
    desc="M.S. thesis on perception-driven autonomy for a bi-manual mobile nursing robot: hybrid 6-DoF pose estimation, RTAB-Map navigation and human-aware manipulation.",
    facts=[("When", "Jan 2025 – May 2026"), ("Where", "HiRo Lab, WPI"), ("Advisor", "Prof. Jane Li")],
    links=[("Thesis (WPI Digital)", "https://digital.wpi.edu/concern/etds/qf85ng84b"), ("Defense slides", "https://www.canva.com/design/DAHHO9A5Co4/F7GTm5tFmh6Uon5VDwj4wQ/view")],
    blocks=[
     ("Motivation", [("p", "Nursing work is full of repetitive but critical tasks: delivering food, organizing supplies, adjusting devices. Existing robots either need constant teleoperation or rely on data-hungry learning that is slow to retrain. I wanted task-level autonomy that stays modular and easy to extend to new objects."),
                     ("fig", "/assets/img/iona/labelled.jpg", "IONA, the Intelligent rObotics Nursing Assistant, and where its cameras sit")]),
     ("What I built", [("p", "IONA combines a Fetch Freight 100 base, two Kinova Gen3 7-DoF arms with Robotiq grippers and four RealSense cameras. I wrote all of the software: perception, navigation, task execution and the TCP/UDP link between the ROS Noetic robot computer and a ROS2 Humble workstation (RTX 3080, later ported to a Jetson AGX Orin)."),
                       ("ul", ["<b>Perception:</b> Detectron2 segmentation on a custom 18-object dataset (about 1,200 annotated images).",
                               "<b>Pose estimation:</b> two estimators, chosen per object (below).",
                               "<b>Navigation:</b> RTAB-Map visual SLAM with <code>move_base</code>, maps built once by teleoperation.",
                               "<b>Manipulation:</b> MoveIt and OMPL, with ArUco markers for tables and shelves.",
                               "<b>Safety:</b> MMPose tracks people at about 15 Hz; the arms pause and retract when a person moves quickly nearby."]),
                       ("iona3d",),
                       ("fig", "/assets/img/iona/architecture.jpg", "Software stack: perception runs off-board, navigation and manipulation run on the robot"),
                       ("figs", [("/assets/img/iona/objects.jpg", "The 18 food and medical objects the detector was trained on"), ("/assets/img/iona/map.jpg", "The lab and its RTAB-Map reconstruction")])]),
     ("Two pose estimators, one precise and one fast", [
        ("table", ["", "PoseMate", "LazyPose"], [
            ["Built on", "NVIDIA FoundationPose", "Median mask pixel + depth, PCA on the mask"],
            ["Inputs", "RGB-D, mask, scanned mesh", "RGB-D, mask"],
            ["Output", "Full 6-DoF pose", "3D position + planar yaw"],
            ["Speed", "10 s for one object (down from 30 s), ~3.5 s per extra", "~4 Hz"],
            ["Mean error per axis", "X &lt;0.7 cm, Y &lt;0.65 cm, Z &lt;1.2 cm", "X &lt;0.8 cm, Y &lt;1 cm, Z &lt;2 cm"],
            ["Mean 3D error", "&lt;1.5 cm", "&lt;2.3 cm"],
            ["Angular error", "&lt;5° in roll, pitch and yaw", "&lt;3° yaw"],
            ["Limit", "Needs a mesh", "Needs a dominant axis; weak under occlusion"]]),
        ("p", "Estimates are averaged over five frames. PoseMate discards any pose that fails its depth-error or mesh-overlap (IoU) checks; if LazyPose's estimates disagree by more than 0.5 cm or 5°, it falls back to PoseMate."),
        ("figs", [("/assets/img/iona/posemate.jpg", "PoseMate: full 6-DoF poses with the mesh overlaid"), ("/assets/img/iona/lazypose.jpg", "LazyPose: position and dominant-axis yaw on the same scene")])]),
     ("Results", [("p", "Tested in a mock hospital environment. Numbers are from my trial logs."),
                  ("table", ["Task", "What the robot does", "Result"], [
                      ["Pick-and-place", "Scan, pick food and medical items, place in a tray", "179 / 200 trials, 18 objects"],
                      ["Navigation", "Point-to-point goals in a mapped room", "24 / 30 trials"],
                      ["Human-aware stop", "Pause and retract near fast-moving people", "Demonstrated"],
                      ["Shelf organization", "Move a glove box to a marked location", "Demonstrated"],
                      ["Device manipulation", "Turn a suction regulator knob", "Demonstrated"]]),
                  ("p", "Failures: of 21 pick-and-place failures, 10 were perception, 6 manipulation and 5 system. Of 6 navigation failures, 3 had the wrong orientation, 2 the wrong location and 1 an unresolved path."),
                  ("videos", [("iona-pick", "Pick-and-place of medical items (sped up)"), ("iona-shelf", "Shelf organization: moving a glove box (sped up)"), ("iona-regulator", "Turning a suction regulator knob (sped up)"), ("iona-nav", "Navigating the mock hospital room (sped up)")])]),
     ("What it costs, honestly", [("ul", ["Every object needs a scanned mesh and a trained detector (about 25 minutes per new object).", "Every task needs a hand-written action script.", "Navigation was tested in one mapped room.", "Deformable objects such as the glove box break the rigid-object assumption.", "No nurse usability study yet."]),
                                  ("callout", "Removing the per-object and per-task setup is the problem I want to work on next: first-encounter pick-and-place with no mesh, and a planner that composes actions from the robot's primitives.")]),
    ])

PAGES["sfm-reconstruction"] = dict(
    title="SfM-Based 3D Reconstruction Using Robotic Perception", sub="My B.E. thesis, done at IISc: a mobile robot that fuses camera and LiDAR, drives to an object, circles it and reconstructs it in 3D on its own.",
    desc="B.E. thesis at IISc: camera-LiDAR fusion and LiDAR-visual SLAM on a mobile robot for autonomous 3D reconstruction.",
    facts=[("When", "Oct 2023 – Jun 2024"), ("Where", "AI & Robotics Lab, IISc Bangalore"), ("Supervisor", "Prof. Suresh Sundaram"), ("B.E. guide", "Dr. Rajani Katiyar, RVCE")],
    links=[("B.E. thesis (PDF)", "/BE_Thesis.pdf")],
    blocks=[
     ("What the robot does", [("p", "The whole inspection runs without a person in the loop:"),
                              ("ul", ["Navigate to a target object.", "Circle it for a full 360°, capturing 120 images.", "Relocalize with LiDAR-visual SLAM at 10 Hz.", "Reposition, then run dense 3D reconstruction."]),
                              ("figs", [("/assets/img/sfm-recon/robot.jpg", "The Copernicus robot in the lab"), ("/assets/img/sfm-recon/scene.jpg", "One of the real scenes in the dataset")])]),
     ("Sensors and calibration", [("p", "I designed a custom fixture that mounts a FLIR monocular camera and a Velodyne VLP-32 LiDAR on a BotSync Copernicus base. Camera–LiDAR extrinsic calibration reached about 3 cm of alignment error at 3 m, and fusion runs at about 10 Hz on a Jetson Nano.")]),
     ("Reconstruction", [("p", "A Structure-from-Motion pipeline (COLMAP) produces the sparse model, followed by a dense reconstruction. I optimized the multi-threaded depth-fusion and reconstruction modules, cutting processing latency by 15% and reaching near real-time throughput on the Jetson."),
                         ("figs", [("/assets/img/sfm-recon/cameras.jpg", "Recovered camera poses around the target"), ("/assets/img/sfm-recon/sparse.jpg", "Sparse point cloud of the crate scene")]),
                         ("figs", [("/assets/img/sfm-recon/sparse2.jpg", "Sparse reconstruction of a second target"), ("/assets/img/sfm-recon/dense.jpg", "Dense reconstruction of the same target")])]),
     ("Real, aerial and synthetic data", [("p", "I compared COLMAP and Meshroom on images from ground robots, drones and synthetic Unreal Engine scenes, using both known and SfM-estimated camera poses. SfM alone has no metric scale, so I recovered scale and alignment from known camera positions and checked the trajectories in Blender. On an indoor site that improved scale and orientation accuracy by up to 35%."),
                         ("figs", [("/assets/img/sfm-recon/synthetic.jpg", "Synthetic scene built in Unreal Engine"), ("/assets/img/sfm-recon/synthetic-recon.jpg", "Its reconstruction, with the ring of camera poses")])]),
     ("Why it matters to me", [("p", "This was my first perception work on a mobile robot. It set up the questions I kept returning to at WPI: calibration, sensor fusion, and running perception on embedded hardware.")]),
    ])

PAGES["beamforming"] = dict(
    title="Irregular-Subarray Adaptive Beamforming", sub="Removing grating lobes from large phased arrays with polyomino-tiled subarrays, and building the adaptive beamformer on an FPGA.",
    desc="DRDO (LRDE) funded research: irregular polyomino subarrays and an SMI adaptive beamformer in VHDL on a Kintex-7 FPGA.",
    facts=[("When", "2022 – 2024"), ("Funding", "LRDE, DRDO Bangalore (CARS-87/RIV/2021)"), ("PI", "Dr. Nethravathi K A, RVCE"), ("DRDO", "Mr. Bhishm Tripathi, Sc E")],
    links=[],
    blocks=[
     ("The problem", [("p", "In a large planar phased array, feeding one receiver per regular subarray creates grating lobes. The goal was to keep one receiver per subarray, remove the grating lobes, and pick an adaptive algorithm that nulls jammers well enough to build in hardware.")]),
     ("Approach", [("ul", ["<b>Irregular subarrays.</b> The aperture is a binary matrix and each subarray a 12-cell polyomino. Binary integer linear programming finds exact non-overlapping covers, so phase centres leave the regular grid and the grating lobes break up.",
                           "<b>Algorithm choice.</b> LMS, RLS, CGM, K-LMS, SMI, LSMI and a hybrid were compared on a 10×10 array. SMI converged fastest with ≈80 dB nulls; diagonal loading (LSMI) deepened them to ≈85 dB.",
                           "<b>Hardware.</b> The SMI engine is written in VHDL on a custom 20-bit floating-point library (7-bit exponent, 13-bit mantissa): covariance by matrix multiply, Gauss–Jordan inverse, then complex division. It runs on a Kintex-7 KC705 at 10 MHz and is checked against MATLAB."]),
                    ("figs", [("/assets/img/drdo/tiling-12cell.jpg", "Irregular 12-cell tiling of a 1536-element array (128 subarrays)"), ("/assets/img/drdo/circle-12cell.jpg", "Circular aperture with 12-cell subarrays")])]),
     ("Results (1536 elements, SMI, broadside)", [
        ("table", ["Design", "Beam half-width", "Peak sidelobe", "Null depth (±1°)"], [
            ["Rectangle, 12-cell", "2.5°", "−12.8 dB", "41 dB"], ["Circle, 12-cell", "3.0°", "−16.5 dB", "39 dB"], ["Circle + taper", "4.0°", "−23.0 dB", "40 dB"]]),
        ("p", "Random element spacing narrowed the beam by 25–40% but did not improve the peak sidelobe and made far sidelobes 3–10 dB worse, so uniform λ/2 spacing was kept."),
        ("figs", [("/assets/img/drdo/taper-azimuth.jpg", "Azimuth cut with taper"), ("/assets/img/drdo/jammer-null.jpg", "Null on a 70 dB jammer at 20° azimuth"), ("/assets/img/drdo/array-120el.jpg", "Hardware-scale 120-element array")]),
        ]),
     ("FPGA implementation", [("ul", ["Precision study: FP32 is accurate but costly; FP16 uses about a quarter of the resources but loses accuracy at large sample counts; FP20 was the trade-off.",
                                      "Weight error under 0.5% against MATLAB for 10 subarrays × 100 samples. Verified with a VHDL testbench and Python-generated vectors.",
                                      "10 × 100 configuration: 174,994 LUTs (85.9%) and 196,725 flip-flops (48.3%)."]),
                               ("fig", "/assets/img/drdo/kc705.jpg", "Xilinx Kintex-7 KC705 evaluation board (vendor photo)")]),
     ("Outcome", [("p", "Two technical reports were delivered to DRDO.")]),
    ])

PAGES["firebrand-tracking"] = dict(
    title="Stereo Vision for 3D Firebrand Tracking", sub="Tracking burning embers in 3D at 10 Hz, and estimating their temperature from a single camera.",
    desc="Calibrated stereo pipeline and two-color ratio pyrometry for firebrand tracking, Fire Protection Engineering, WPI.",
    facts=[("When", "Oct 2025 – Apr 2026"), ("Where", "Fire Protection Engineering, WPI"), ("Supervisor", "Prof. James Urban"), ("Tools", "Python, OpenCV, MATLAB, Pylon SDK")],
    links=[],
    blocks=[
     ("Pipeline", [("p", "Two Basler ace2 cameras are triggered together with GigE Vision action commands. Intrinsics and stereo extrinsics are calibrated from about 20 checkerboard images per camera and 20 synchronized pairs. Firebrands are found with background subtraction and contour detection, matched across the pair and triangulated. A kinematic model then gives velocity and acceleration."),
                   ("ul", ["3D position error under 0.5 cm at 10 Hz against manually annotated ground truth.", "Validated with free-falling balls: a quadratic fit gave g = 9.78 m/s² against 9.81 m/s²."]),
                   ("fig", "/assets/img/firebrand/stereo.svg", "How it works (schematic): both cameras see the ember, and the two rays meet at its 3D position")]),
     ("Two-color ratio pyrometry", [("p", "To get temperature from one camera, I imaged a blackbody source across an exposure sweep and found the range where the Bayer green-to-red ratio stays stable. Raw 12-bit frames were captured with the Pylon SDK and demosaiced with no gamma or color correction. A lookup table maps the ratio to temperature for objects between 600 and 1100 °C.")]),
     ("Also at this lab", [("p", 'I built the calibration and live-monitoring software for the lab&#8217;s <a href="/projects/cone-calorimeter/">cone calorimeter</a>.')]),
    ])

PAGES["vio"] = dict(
    title="Visual-Inertial Odometry: Classical vs. Learned", sub="Do more sensors always help? A stereo MSCKF, and a learned fusion model benchmarked against single-sensor baselines.",
    desc="Stereo MSCKF visual-inertial odometry in C++ and Python, and a learned vision+IMU fusion model trained on a synthetic Blender dataset.",
    facts=[("When", "Jul – Aug 2025"), ("Classical", "C++, Python"), ("Learned", "PyTorch, Blender"), ("Benchmark", "EuRoC MH_01_easy, EVO")],
    links=[("GitHub", GH + "/Deep_Undeep_VIO")],
    blocks=[
     ("Classical", [("p", "I implemented the core of a stereo MSCKF (Multi-State Constraint Kalman Filter), first in Python and then in C++:"),
                    ("ul", ["Gravity and gyroscope-bias initialization.", "RK4 propagation of 200 Hz IMU data with error-state Jacobians.", "Camera state augmentation at 20 Hz.", "Feature updates gated by a Mahalanobis test."]),
                    ("p", "It reaches 5.14 m RMSE ATE on EuRoC MH_01_easy after SE(3) alignment. The C++ version runs at 30 Hz on a laptop CPU, 18% faster than the Python prototype."),
                    ("video", "msckf", "The filter on EuRoC MH_01_easy: camera view (inset) and estimated trajectory (sped up)")]),
     ("Learned", [("p", "I generated a dataset of more than 10,000 frames in Blender: synchronized 100 Hz images and 1000 Hz simulated IMU data for a drone over a textured plane, with six training and three held-out trajectories."),
                  ("fig", "/assets/img/vio/blender.jpg", "The Blender scene: a drone over a textured aerial image"),
                  ("figs", [("/assets/img/vio/train.jpg", "Training trajectories"), ("/assets/img/vio/test.jpg", "Held-out trajectories: random, spiral, infinity")]),
                  ("table", ["Method", "Input", "Model"], [["Vision-only", "Camera images", "CNN predicting relative 6-DoF pose"], ["IMU-only", "IMU, 10-frame window", "Bidirectional LSTM"], ["Visual-inertial", "Both", "Features from both, fused with self-attention"]])]),
     ("The finding", [("table", ["RMSE ATE (cm)", "Vision-only", "IMU-only", "Fused"], [["Infinity", "17.93", "8.91", "12.17"], ["Random", "31.50", "9.50", "20.81"], ["Spiral", "15.98", "7.91", "10.98"]]),
                      ("callout", "Fusion cut the error by 31–34% against vision alone on every held-out path. The IMU-only model still beat the fused model on all three."),
                      ("p", "I trace that to the texture domain gap, limited motion diversity and overfitting in the vision branch: when one input is unreliable, adding it can hurt. The next step is uncertainty-aware fusion, where the model learns when to trust each sensor.")]),
    ])

PAGES["einstein-vision"] = dict(
    title="Einstein Vision: Autonomous Driving Perception", sub="One forward camera on a Tesla Model S in, a 3D scene of the road out: cars, lanes, signs, signals and pedestrians.",
    desc="Monocular perception for autonomous driving: Detic, YOLO3D, Mask R-CNN, MiDaS, RAFT and OSX combined into 3D scene reconstructions in Blender.",
    facts=[("When", "Apr – Jun 2025"), ("Input", "13 Tesla Model S driving sequences"), ("Tools", "Python, PyTorch, Blender")],
    links=[("Demo video", "https://youtu.be/0MoT-nZ4I08")],
    blocks=[
     ("What it does", [("p", "A driver needs to see what the car sees. The system takes monocular dashcam video, detects what is on the road, works out where each thing is in 3D, and rebuilds the scene in Blender."),
                       ("video", "einstein-highway", "Highway: input, detections, and the reconstructed scene"),
                       ("video", "einstein-night", "The same pipeline at night")]),
     ("Pipeline", [("table", ["Task", "Method"], [
                      ["Vehicles, signs, cones, trash cans", "Detic, open-vocabulary detection"],
                      ["Vehicle orientation", "YOLO3D for yaw"],
                      ["Lanes and road arrows", "Mask R-CNN, contours projected to the ground"],
                      ["Pedestrians", "OSX, a full 3D body mesh"],
                      ["Depth", "MiDaS with pinhole back-projection"],
                      ["Moving or parked", "RAFT optical flow with road segmentation"],
                      ["Rendering", "Blender&#8217;s Python API, automated per frame"]]),
                   ("figs", [("/assets/img/einstein/yaw.jpg", "3D boxes and yaw for each vehicle"), ("/assets/img/einstein/flow.jpg", "RAFT optical flow, used to find what is moving")]),
                   ("fig", "/assets/img/einstein/pedestrian.jpg", "Pedestrians become posed 3D meshes"),
                   ("fig", "/assets/img/einstein/lanes.jpg", "Lane lines and turn arrows carried into the scene")]),
     ("What I added later", [("p", "After the reconstruction pipeline I turned it into a live dashboard: overlays at 12 FPS, objects tracked from frame to frame, and collision-risk logic designed with ISO 26262 and SOTIF in mind. Position error is about 1 m.")]),
     ("Where it fails", [("p", "The motion labels are the weakest part. Optical flow confuses parked and moving cars in near-static scenes, and reflections and water on the lens cause false detections. Speed-limit signs were not read reliably.")]),
    ])

PAGES["sfm-nerf"] = dict(
    title="Structure from Motion and NeRF", sub="Two ways to get 3D from photos: solve the geometry by hand, or let a network learn the scene.",
    desc="Incremental structure from motion written from scratch in Python and C++, and a NeRF implementation in PyTorch.",
    facts=[("When", "Feb – Apr 2025"), ("SfM", "Python, C++"), ("NeRF", "PyTorch")],
    links=[],
    blocks=[
     ("Structure from motion", [("p", "An incremental pipeline from scratch, tested on five photos of a campus building:"),
                                ("ul", ["Normalized eight-point algorithm and RANSAC with Sampson distance.", "Essential matrix decomposition, with a cheirality check to pick the right camera pose.", "Linear, then nonlinear triangulation.", "PnP with RANSAC to add each new camera.", "Sparse bundle adjustment over all views."]),
                                ("figs", [("/assets/img/sfm-nerf/matches.jpg", "Raw feature matches"), ("/assets/img/sfm-nerf/ransac.jpg", "After RANSAC")]),
                                ("p", "I later rewrote the pipeline in C++ using only math libraries, with my own Gauss–Newton bundle adjustment.")]),
     ("What refinement buys", [("table", ["Mean reprojection error (px)", "Before", "After"], [["Nonlinear triangulation, ten image pairs", "4.8 – 45.9", "1.3 – 2.8"], ["Bundle adjustment, 3 views", "4.67", "2.94"], ["Bundle adjustment, 4 views", "4.20", "2.07"], ["Bundle adjustment, 5 views", "3.51", "1.92"]]),
                               ("figs", [("/assets/img/sfm-nerf/no-ba.jpg", "Top view without bundle adjustment"), ("/assets/img/sfm-nerf/ba.jpg", "With it: the two walls of the building line up")])]),
     ("NeRF", [("p", "A neural radiance field with positional encoding, coarse and fine networks, and volume rendering, trained on the standard synthetic scenes."),
               ("table", ["Scene", "PSNR", "SSIM"], [["Lego", "24.3 dB", "0.90"], ["Ship", "27.2 dB", "0.78"]]),
               ("videos", [("nerf-lego", "Novel views, Lego"), ("nerf-ship", "Novel views, Ship")]),
               ("fig", "/assets/img/sfm-nerf/lego-iterations.jpg", "The same view at 1,000 to 200,000 iterations, next to ground truth")]),
    ])

PAGES["act-imitation"] = dict(
    title="Reinforcement and Imitation Learning for Manipulation", sub="Teaching arms to pick and insert. The main lesson: shape coverage mattered more than the number of demonstrations.",
    desc="Action Chunking Transformers for peg insertion on a UR10 in MuJoCo, and DDPG and A3C for picking with a Kuka arm in PyBullet.",
    facts=[("When", "Jul – Sep 2025"), ("Imitation", "ACT, MuJoCo"), ("Reinforcement", "DDPG and A3C, PyBullet"), ("Framework", "PyTorch")],
    links=[],
    blocks=[
     ("Imitation learning: peg insertion", [("p", "An Action Chunking Transformer controls a UR10 from three camera views and the robot state. The task is to insert a peg into a cube-shaped or tetrahedron-shaped hole, with 1 cm randomization of the starting position. Demonstrations come from a scripted policy."),
                ("figs", [("/assets/img/act/mujoco.jpg", "The simulated workspace"), ("/assets/img/act/insert.jpg", "Insertion in MuJoCo"), ("/assets/img/act/real.jpg", "The real setup")])]),
     ("Results", [("table", ["Training demonstrations", "Total", "Tetrahedron test", "Cube test"], [
                    ["50 cube", "50", "0 / 15", "11 / 15"], ["100 cube", "100", "4 / 15", "13 / 15"], ["50 cube + 50 tetrahedron", "100", "10 / 15", "12 / 15"]]),
                  ("callout", "Doubling cube-only demonstrations barely helped the tetrahedron. Adding tetrahedron demonstrations did, with the same total. Shape coverage, not demonstration count, was what was missing.")]),
     ("Reinforcement learning: picking", [("p", "I implemented DDPG and A3C to train a Kuka arm to pick up objects in PyBullet. The trained policies reached about 65% success on objects seen in training, over 40 trials.")]),
    ])

PAGES["crazyflie"] = dict(
    title="CrazyFlie 2.0 Control, Sim-to-Real", sub="Cascaded PD and LQR control with polynomial trajectories, flown on a real quadrotor without motion capture.",
    desc="Cascaded PD and LQR controllers for a CrazyFlie 2.0 quadrotor, validated in simulation and on hardware using only onboard sensing.",
    facts=[("When", "Nov – Dec 2025"), ("Control", "PD attitude, LQR position"), ("Tools", "Python, MATLAB")],
    links=[],
    blocks=[
     ("What I built", [("p", "Cascaded PD attitude and infinite-horizon LQR position controllers with polynomial trajectory generation. State feedback comes from the onboard IMU and optical flow, so the vehicle flies stable hover, circle and figure-8 trajectories with no external motion capture."),
                       ("figs", [("/assets/img/crazyflie/crazyflie2.jpg", 'The CrazyFlie 2.0. Photo: <a href="https://www.bitcraze.io/products/old-products/crazyflie-2-0/">Bitcraze</a>, <a href="https://creativecommons.org/licenses/by/3.0/">CC BY 3.0</a>'), ("/assets/img/crazyflie/trajectory.jpg", "Desired and flown circle trajectory on the real drone")])]),
     ("Results", [("table", ["", "Simulation", "Physical drone"], [["Tracking error", "3 cm", "9 cm"], ["Overall RMSE", "—", "0.09 m (x 0.01, y 0.01, z 0.09)"], ["Trajectory error (mean / max / final)", "—", "0.09 / 0.14 / 0.05 m"]]),
                  ("fig", "/assets/img/crazyflie/error.jpg", "Position error over the real flight"),
                  ("p", "Most of the physical error is in height (z), which is where optical-flow-based estimation is weakest.")]),
    ])

PAGES["autopano"] = dict(
    title="Panorama Stitching and Deep Homography", sub="A classical stitching pipeline against two neural networks, on the same scenes.",
    desc="Multi-image panorama stitching from Harris corners to RANSAC and blending, compared with supervised and unsupervised homography networks.",
    facts=[("When", "Jan – Feb 2025"), ("Classical", "Python, OpenCV, CUDA"), ("Learned", "PyTorch, MSCOCO")],
    links=[("GitHub", GH + "/AutoPano")],
    blocks=[
     ("Classical", [("p", "Harris corners are thinned with adaptive non-maximal suppression so they spread evenly, described with small patches, matched with a ratio test, filtered with a RANSAC homography and alpha blended. Matching can run on a GPU."),
                    ("figs", [("/assets/img/autopano/anms.jpg", "Corners after non-maximal suppression"), ("/assets/img/autopano/ransac.jpg", "RANSAC inliers between two views")]),
                    ("figs", [("/assets/img/autopano/pano-dusk.jpg", "Finished panorama, dusk"), ("/assets/img/autopano/pano-night.jpg", "Finished panorama, night")])]),
     ("Learned", [("ul", ["<b>Supervised:</b> a CNN regresses the four-point homography from synthetically warped 128×128 MSCOCO patches.", "<b>Unsupervised:</b> a second network combines TensorDLT, differentiable warping, and photometric and corner losses."])]),
     ("Which one won", [("callout", "The supervised network handled low-feature patches better than SIFT, but the classical pipeline still made the better final panoramas.")]),
    ])

PAGES["boundary-detection"] = dict(
    title="Boundary Detection and Image Classification", sub="Edges from filter banks written by hand, then five CNNs compared on CIFAR-10.",
    desc="Pb-lite boundary detection from scratch and a comparison of five CNNs on CIFAR-10.",
    facts=[("When", "Jan 2025"), ("Tools", "Python, OpenCV, PyTorch")],
    links=[],
    blocks=[
     ("Pb-lite boundaries", [("p", "Canny and Sobel only look at intensity. Pb-lite (probability of boundary) also asks whether texture, brightness and color change across a line. I built it from scratch with derivative-of-Gaussian, Leung–Malik and Gabor filter banks and half-disc masks. It suppressed many of the false edges Canny finds in textured regions."),
                             ("figs", [("/assets/img/boundary/lm-filters.jpg", "Leung–Malik filter bank"), ("/assets/img/boundary/half-discs.jpg", "Half-disc masks, used to compare the two sides of a line")]),
                             ("fig", "/assets/img/boundary/maps.jpg", "Texture, brightness and color maps for one image"),
                             ("fig", "/assets/img/boundary/gradients.jpg", "The gradients computed from those maps")]),
     ("CIFAR-10 classifiers", [("table", ["Model", "Test accuracy"], [["ResNet-18", "91.3%"], ["ResNeXt", "85.5%"], ["DenseNet", "83.7%"], ["Custom CNN + batch norm and dropout", "76.2%"], ["Custom CNN", "50.0%"]]),
                               ("fig", "/assets/img/boundary/resnet-confusion.jpg", "ResNet-18 test confusion matrix. Cats (3) and dogs (5) are the hardest pair")]),
    ])

PAGES["push-dynamics"] = dict(
    title="Learning Kinematics and Push Dynamics", sub="When is it better to learn a model, write down the physics, or do both?",
    desc="Learned forward kinematics for a UR10 and a hybrid physics-informed network for push dynamics.",
    facts=[("When", "Feb – Jun 2025"), ("Tools", "Python, PyTorch")],
    links=[],
    blocks=[
     ("Forward kinematics", [("p", "I learned the UR10&#8217;s forward kinematics from 100,000 joint-pose samples, comparing closed-form and SGD linear regression written from scratch with an MLP on engineered features.")]),
     ("Push dynamics", [("p", "Three models predict how an object moves when it is pushed:"),
                        ("table", ["Model", "What it uses"], [["Physics", "A numerical integrator, no learning"], ["MLP", "Data only"], ["Hybrid", "A network that takes the physics prediction as an input"]]),
                        ("callout", "The hybrid had the lowest error. The physics gives it a good first guess, and the network only has to learn what the physics misses.")]),
    ])

PAGES["bci-edge-ml"] = dict(
    title="Brain-Computer Interface: Edge ML", sub="3rd place at the Precision Neuroscience hackathon: a brain-signal classifier small enough for an ESP32.",
    desc="A quantized and pruned CNN-LSTM that classifies brain signals on an ESP32 microcontroller. 3rd place, Precision Neuroscience BCI Hackathon.",
    facts=[("When", "Jan 2026"), ("Result", "3rd place"), ("Tools", "PyTorch, ONNX")],
    links=[],
    blocks=[
     ("The task", [("p", "Classify a brain signal as hungry or not hungry, on a microcontroller, with a 1 MB limit on the model.")]),
     ("What I built", [("p", "A hybrid CNN-LSTM: the convolutions pick out local patterns and the LSTM follows them over time. I then quantized and pruned it, exported it to ONNX and benchmarked accuracy against latency and size."),
                       ("table", ["Metric", "Result"], [["Accuracy", "85%"], ["Latency", "under 32 ms"], ["Model size", "140 KB of the 1 MB allowed"]])]),
    ])

PAGES["cone-calorimeter"] = dict(
    title="Cone Calorimeter Software", sub="Calibration and live heat release rate for fire experiments.",
    desc="Python and LabVIEW software for cone calorimeter experiments: sensor calibration and live heat release rate from oxygen consumption.",
    facts=[("When", "Oct 2025 – Apr 2026"), ("Where", "Fire Protection Engineering, WPI"), ("Supervisor", "Prof. James Urban"), ("Tools", "Python, LabVIEW")],
    links=[],
    blocks=[
     ("What it does", [("p", "A cone calorimeter burns a small sample under controlled heat and measures how much energy it releases. The software calibrates the instruments and computes the heat release rate from oxygen consumption while the experiment runs."),
                       ("ul", ["Calibrates 14+ sensor channels: thermocouples, heat flux gauges and gas analyzers.", "Corrects baseline offset and drift automatically, cutting calibration time per experiment by over 30%.", "Shows the readings live, so a bad sensor is caught during a test."])]),
     ("Related", [("p", 'This was part of the same internship as <a href="/projects/firebrand-tracking/">3D firebrand tracking</a>.')]),
    ])

PAGES["openmanipulator"] = dict(
    title="OpenManipulator X: Planning, Control and Teleoperation", sub="Planning motion for a small arm, and using its motor currents to feel what it is holding.",
    desc="LSPB trajectory planning, PD and impedance control, and wrench estimation from motor current on an OpenManipulator X.",
    facts=[("When", "Oct – Dec 2024"), ("Tools", "MATLAB, ROS2")],
    links=[],
    blocks=[
     ("Motion", [("p", "The OpenManipulator X is a small arm with 4 degrees of freedom and a gripper. Trajectories use linear segments with parabolic blends (LSPB) through waypoints, tracked with PD joint control and impedance control. Path tracking error stayed below 5% across all tested joint configurations. I also wrote teleoperation and pick-and-place routines."),
                 ("figs", [("/assets/img/openmanipulator/arm.jpg", "The arm, with its joints and motors labelled"), ("/assets/img/openmanipulator/lspb.jpg", "Joint positions through a waypoint at 10 s")])]),
     ("Force from motor current", [("p", "The arm has no force sensor. I estimated joint torques from motor current and mapped them through the Jacobian to a wrench at the gripper; estimated and measured wrenches agreed within about 5%. As a check, I hung a 200 g phone from the gripper and the arm measured 2.03 N, about 207 g."),
                                   ("fig", "/assets/img/openmanipulator/current.jpg", "Joint 2 current for the same move at 40, 60, 80 and 100% speed")]),
    ])

PAGES["gestura"] = dict(
    title="Gestura: Gesture-Controlled Robot", sub="Drive a robot with hand gestures that each user defines for themselves.",
    desc="A MediaPipe hand-gesture classifier mapped to ROS2 motion and gripper commands, tested in Gazebo.",
    facts=[("When", "Nov – Dec 2024"), ("Tools", "Python, ROS2, MediaPipe, OpenCV, Gazebo")],
    links=[("GitHub", GH + "/Gestura")],
    blocks=[
     ("What it does", [("p", "A 30 Hz classifier maps more than ten hand gestures to ROS2 motion and gripper commands, with 90% recognition accuracy. It is meant for people who cannot easily use a joystick or keyboard."),
                       ("fig", "/assets/img/gestura/gestures.jpg", "Hand landmarks and the commands they map to")]),
     ("Your gestures, not mine", [("p", "Users can register their own gestures instead of learning a fixed set. In an informal trial with four people, that cut onboarding time by 40%.")]),
     ("Testing", [("p", "I modeled a four-wheeled mobile manipulator with a 2-DoF arm in Gazebo to test the command mappings. This is a proof of concept in simulation."),
                  ("fig", "/assets/img/gestura/gazebo.jpg", "The simulated robot in a Gazebo warehouse")]),
    ])

PAGES["quadruped"] = dict(
    title="Quadruped Gait Planning and Control", sub="A trot that adapts its steps to what the feet feel.",
    desc="Inverse kinematics and an adaptive trot controller for a quadruped robot on a Raspberry Pi.",
    facts=[("When", "Jun – Oct 2023"), ("Tools", "Python, ROS2, PyBullet")],
    links=[],
    blocks=[
     ("What I built", [("p", "Each leg has its own 3-DoF inverse kinematics. An adaptive trot controller sits on top and adjusts step phase and step height from foot-contact sensing.")]),
     ("Results", [("ul", ["30% fewer stability-margin violations than the stock controller, on a sloped, turning course.", "Recovered balance within two steps after a lateral push.", "Step position error under 5%."])]),
    ])

PAGES["fleetpulse"] = dict(
    title="FleetPulse: Robot Fleet Telemetry and Failure Prediction", sub="Spotting a failing robot before it stops, from its telemetry.",
    desc="A serverless telemetry pipeline on AWS and Snowflake with robot failure prediction and alerts.",
    facts=[("When", "Aug – Nov 2026"), ("Cloud", "AWS, Snowflake, Terraform"), ("Tools", "Python, Snowpark, GitHub Actions")],
    links=[("GitHub", GH + "/fleetpulse")],
    blocks=[
     ("Pipeline", [("p", "A configurable simulator stands in for the robot fleet. Telemetry flows through Firehose and S3 into Snowflake (Snowpipe and dynamic tables). It processed about 1.6 million records with zero drops in locally launched runs."),
                   ("p", "At-risk robots trigger email alerts through EventBridge, Lambda and SNS. The infrastructure is defined in Terraform and tested in CI."),
                   ("video", "fleetpulse-pipeline", "How a reading travels from robot to email alert (animated, not to scale; the counters are illustrative)"),
                   ("fig", "/assets/img/fleetpulse/dashboard.jpg", "The dashboard during a live run with 20 simulated robots")]),
     ("Prediction", [("p", "A logistic regression model, scored in SQL, watches 180 simulated robots."),
                     ("table", ["Measure", "Result"], [["Failing robots flagged", "27 of 27"], ["Median warning time", "20 minutes"], ["False alarms", "2 of 153 healthy robots"]]),
                     ("callout", "I also benchmarked it against fixed temperature rules, and they performed similarly. On this data the simple rule is nearly as good as the model.")]),
    ])

PAGES["ai-orchestrator"] = dict(
    title="AI Orchestrator: Multi-Provider LLM App", sub="Every model in one app, on your own computer, with your own keys.",
    desc="A local-first desktop app that switches between OpenAI, Anthropic, Gemini, DeepSeek, Ollama and custom models mid-chat.",
    facts=[("When", "Jul – Sep 2026"), ("Users", "25 early users"), ("Platforms", "macOS, Windows, Linux"), ("Tools", "Python, FastAPI, JavaScript")],
    links=[("Website and downloads", "/Projects_html/project-ai-orchestrator.html")],
    blocks=[
     ("What it does", [("p", "Switch between OpenAI, Anthropic, Gemini, DeepSeek, Ollama and custom local models in the middle of a chat, and keep the context."),
                       ("ul", ["Voice input.", "Document processing for 45+ formats, including OCR and PDF parsing.", "Prompt caching.", "Chats and API keys stay on your machine."]),
                       ("fig", "/assets/img/ai-orchestrator/app.jpg", "Illustration from the app&#8217;s website")]),
    ])

PAGES["job-tracker"] = dict(
    title="Job Tracker", sub="My inbox already knows where every application stands. This reads it.",
    desc="A desktop tool that reads job emails through the Gmail API, classifies them with an LLM and tracks application status.",
    facts=[("When", "Jul – Aug 2026"), ("Tools", "Python, Gmail API, SQLite, JavaScript")],
    links=[("GitHub", GH + "/job-tracker")],
    blocks=[
     ("What it does", [("ul", ["Reads job emails through the Gmail API.", "Classifies each one with an LLM: OpenAI, Anthropic, Gemini or a local Ollama model.", "Tracks every application&#8217;s status in SQLite, with a manual override when the model gets it wrong."])]),
    ])

# ---------------------------------------------------------------- certifications
CERTS = [
 ("Cloud & DevOps", [
  ("aws-simulearn-networking-concepts", "AWS SimuLearn: Networking Concepts", "AWS", "July 2026"),
  ("aws-simulearn-cloud-first-steps", "AWS SimuLearn: Cloud First Steps", "AWS", "July 2026"),
  ("aws-simulearn-cloud-computing-essentials", "AWS SimuLearn: Cloud Computing Essentials", "AWS", "July 2026"),
  ("aws-solutions-architect-fundamentals-of-architecting-on-aws", "AWS Solutions Architect: Fundamentals of Architecting on AWS", "AWS", "July 2026")]),
 ("Machine learning & AI", [
  ("divam-trivedi-computer-vision", "Computer Vision", "Kaggle", "January 2025"),
  ("divam-trivedi-intro-to-game-ai-and-reinforcement-learning", "Intro to Game AI & Reinforcement Learning", "Kaggle", "January 2025"),
  ("divam-trivedi-intermediate-machine-learning", "Intermediate Machine Learning", "Kaggle", "March 2024"),
  ("divam-trivedi-intro-to-machine-learning", "Intro to Machine Learning", "Kaggle", "August 2021")]),
 ("Programming", [
  ("hackerrank-sql-basic", "SQL (Basic)", "HackerRank", "November 2022"),
  ("hackerrank-python-basic", "Python (Basic)", "HackerRank", "July 2021"),
  ("divam-trivedi-python", "Python", "Kaggle", "July 2021"),
  ("sololearn-c", "C++", "Sololearn", "October 2019"),
  ("sololearn-swift4", "Swift 4", "Sololearn", "August 2018")]),
 ("Foundations", [
  ("divam-trivedi-intro-to-programming", "Intro to Programming", "Kaggle", "April 2023"),
  ("iitk-logo", "Basics of Python Programming", "IIT Kharagpur", "January 2021")]),
]
