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
    ("<0.5 cm", "3D position error tracking firebrands at 10 Hz"),
]

DOCS = [
    ("Research Portfolio", "12 pages: thesis, firebrand tracking, VIO, ACT, control", "/docs/Divam_Trivedi_Research_Portfolio.pdf"),
    ("M.S. Thesis (WPI)", "Autonomous Perception for a Mobile Manipulator Nursing Robot, 2026", "https://digital.wpi.edu/concern/etds/qf85ng84b"),
    ("B.E. Thesis (RVCE)", "SfM-based 3D reconstruction using robotic perception, 2024", "/docs/BE_Thesis.pdf"),
    ("Résumé", "PDF", "/docs/Divam_Trivedi_Resume.pdf"),
]

# group: research | industry.  page: slug of a case study (or None)
EXPERIENCE = [
    dict(group="research", org="Master's Thesis · HiRO Lab, WPI", role="Autonomous Perception for a Bi-Manual Nursing Robot (IONA)",
         when="Jan 2025 – May 2026", where="Worcester, MA", page="nursing-robot",
         pts=["Owned all software: perception, navigation, task execution, and the ROS1–ROS2 TCP/UDP bridge.",
              "Two pose estimators (PoseMate, LazyPose) chosen per object; 179/200 pick-and-place and 24/30 navigation trials in a mock hospital."]),
    dict(group="research", org="Fire Protection Engineering, WPI", role="Research Intern · Stereo Vision for 3D Firebrand Tracking",
         when="Oct 2025 – Apr 2026", where="Worcester, MA", page="firebrand-tracking",
         pts=["Calibrated stereo pipeline with two hardware-triggered Basler ace2 cameras; <0.5 cm 3D position error at 10 Hz.",
              "Two-color ratio pyrometry calibration for 600–1100 °C objects from a single camera."]),
    dict(group="research", org="Indian Institute of Science (IISc)", role="Research Intern · AI & Robotics Lab",
         when="Nov 2023 – Jun 2024", where="Bangalore, India", page="sfm-reconstruction",
         pts=["Camera–LiDAR fusion and calibration on a Jetson Nano; autonomous 360° capture with LiDAR-visual SLAM relocalization at 10 Hz.",
              "Cut depth-fusion and reconstruction latency by 15%. This became my B.E. thesis."]),
    dict(group="research", org="DRDO (LRDE) · RV College of Engineering", role="Research Student · Irregular-Subarray Adaptive Beamforming",
         when="2022 – 2024", where="Bangalore, India", page="beamforming",
         pts=["Funded by LRDE, DRDO Bangalore. Irregular polyomino-tiled subarrays cut the peak sidelobe from −12.8 to −23 dB with ≈40 dB jammer nulls on a 1536-element array.",
              "Built an SMI beamformer in VHDL on a custom 20-bit floating-point library (Kintex-7); under 0.5% weight error against MATLAB."]),
    dict(group="industry", org="Nokia", role="Machine Learning Intern", when="Oct 2023 – Feb 2024", where="Bangalore, India",
         pts=["Real-time inference pipelines for a 5G/6G digital twin framework; about 20% better anomaly detection and handover accuracy.",
              "Low-latency KPI monitoring dashboards with live model inference, validated against ground-truth network logs."]),
    dict(group="industry", org="Hewlett Packard Enterprise", role="Software Engineering Intern (Project Lead)", when="Feb 2023 – Jun 2023", where="Bangalore, India",
         link=("GitHub", "https://github.com/Divam-Trivedi/Kubernetes-Threat-Identification-Framework.git"),
         pts=["Led 5 interns through requirements, sprint planning and code review.",
              "Fixed 15+ runtime vulnerabilities across 3 Kubernetes clusters; cut mean time to anomaly detection by 25% with Falco, Cilium and Prometheus."]),
]

SERVICE = [
    ("Spring 2025", "Grader, RBE 2001 and RBE 2002", "WPI Robotics Engineering", "Teaching"),
    ("Summer 2023", "Instructor, Python and ML course", "", "Teaching"),
    ("2022 – 2024", "Head of Machine Learning", "CIRQuIT, quantum computing research group, RVCE", "Leadership"),
    ("2022 – 2023", "President, Coding Club", "RV College of Engineering", "Leadership"),
    ("2023 – 2024", "Student Placement Coordinator, Batch of 2024", "RVCE. Liaison between students, companies and faculty; organized placement events", "Leadership"),
    ("2021 – 2023", "Member, Astra Robotics", "RV College of Engineering", "Team"),
]

PUBS = ["K. A. Nethravathi, S. Vadada, D. Trivedi, A. P. Jayanthi. “Comparison of collision avoidance and path planning algorithms for unmanned surface vehicle.” <i>ICT for Sustainable Development</i>, Springer Nature, 2023, pp. 309–323."]
AWARDS = ["Dr. Glenn Yee Graduate Student Tuition Award, WPI Robotics Engineering (Spring 2026)",
          "3rd place, Precision Neuroscience Brain-Computer Interface Hackathon (Jan 2026)",
          "Best Outstanding Extracurriculars Award, RV College of Engineering (2024)"]

EDUCATION = [
    ("2024 – 2026", "Worcester Polytechnic Institute", "M.S. Robotics · GPA 3.90 / 4.00. Coursework: Foundations of Robotics, Robot Controls, Robot Dynamics, Computer Vision, Machine Learning for Robotics, Human-Robot Interaction"),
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
    ("nursing-robot", "Master's Thesis: Autonomy for a Bi-Manual Nursing Robot", "RTAB-Map navigation, hybrid 6-DoF pose estimation, MoveIt manipulation and a human-proximity safety stop.", "179/200 pick-and-place · 24/30 navigation", "2025–26", None),
    ("beamforming", "Irregular-Subarray Beamforming for DRDO", "Polyomino-tiled subarrays and an SMI beamformer built in VHDL on a Kintex-7 FPGA.", "−23 dB sidelobes · ≈40 dB nulls", "2022–24", "/assets/img/drdo/tiling-12cell.jpg"),
    ("sfm-reconstruction", "SfM-Based 3D Reconstruction (B.E. Thesis)", "A mobile robot fuses camera and LiDAR, circles an object on its own and reconstructs it in 3D.", "~3 cm calibration at 3 m · −15% latency", "2023–24", None),
    ("firebrand-tracking", "Stereo Vision for 3D Firebrand Tracking", "Calibrated stereo triangulation plus two-color pyrometry for burning embers.", "<0.5 cm at 10 Hz", "2025–26", None),
    ("vio", "Visual-Inertial Odometry: Classical vs. Learned", "C++ MSCKF and a learned fusion model on a 10,000-frame Blender dataset.", "5.14 m ATE · 30 Hz", "2024–25", None),
    ("act-imitation", "Imitation Learning for Peg Insertion", "ACT on a UR10 in MuJoCo, plus DDPG and A3C from scratch.", "Coverage beats count", "2025", None),
    ("crazyflie", "CrazyFlie Control, Sim-to-Real", "Cascaded PD and LQR with polynomial trajectories, no motion capture.", "Real flights, 9 cm RMSE", "2024–25", None),
    (None, "AI Orchestrator: Multi-Provider LLM App", "Switch between OpenAI, Anthropic, Gemini, DeepSeek and Ollama mid-chat. Desktop app built with Tauri.", "6 providers · macOS, Windows, Linux", "2026", None),
]
CASE_HREF_EXTERNAL = {"AI Orchestrator: Multi-Provider LLM App": "/Projects_html/project-ai-orchestrator.html"}

# Other projects: (year, title, one-liner, metric, tags, link)
OTHER = [
    ("2026", "Fleet Telemetry & Failure Prediction", "100+ simulated robots through EC2, Firehose and S3 into Snowflake, with EventBridge alerts.", "serverless", "systems", "https://github.com/Divam-Trivedi/fleetpulse.git"),
    ("2026", "Job Tracker: System 1 / System 2 Inference", "Gmail ingestion, PII redaction and multi-LLM classification with typed outputs.", "cron + override", "systems ml", "https://github.com/Divam-Trivedi/job-tracker.git"),
    ("2026", "BCI Hackathon: Edge ML (3rd place)", "CNN-LSTM quantized and pruned to run on a microcontroller.", "85% · &lt;32 ms · 140 KB", "ml", None),
    ("2025", "Autonomous Driving Perception Dashboard", "YOLO, RAFT and tracking with collision-risk logic (ISO 26262 / SOTIF aware).", "12 FPS · ~1 m error", "perception ml", "https://youtu.be/0MoT-nZ4I08"),
    ("2025", "Physics-Informed NN for Push Dynamics", "Physics integrator vs MLP vs hybrid PINN on UR10 pushing.", "hybrid lowest MSE", "ml", None),
    ("2024", "3D Reconstruction & Multi-View Geometry", "C++ SfM with Gauss–Newton bundle adjustment; NeRF view synthesis for low-overlap regions.", "−15% time", "perception", None),
    ("2024", "Gesture-Controlled Accessibility Robot", "MediaPipe gestures to ROS2 motion and gripper commands, Gazebo mobile manipulator.", "90% · 30 Hz", "robotics", "https://github.com/Divam-Trivedi/Gestura.git"),
    ("2024", "OpenManipulator X Dynamic Control", "LSPB trajectories, PD joint control, torque estimation from motor current.", "&lt;5% error", "robotics", None),
    ("2023", "Quadruped Gait Planning & Control", "3-DOF inverse kinematics and an adaptive trot gait on a Raspberry Pi.", "+30% stability", "robotics", None),
]

# ---------------------------------------------------------------- case studies
GH = "https://github.com/Divam-Trivedi"
PAGES = {}

PAGES["nursing-robot"] = dict(
    title="Autonomy for a Bi-Manual Nursing Robot", sub="Master's thesis: an end-to-end perception, navigation and manipulation stack for IONA, the Intelligent rObotics Nursing Assistant.",
    desc="M.S. thesis on perception-driven autonomy for a bi-manual mobile nursing robot: hybrid 6-DoF pose estimation, RTAB-Map navigation and human-aware manipulation.",
    facts=[("When", "Jan 2025 – May 2026"), ("Where", "HiRO Lab, WPI"), ("Advisor", "Prof. Jane Li"), ("My role", "All software"), ("Hardware", "Fetch Freight 100, 2× Kinova Gen3, 4× RealSense")],
    links=[("Thesis (WPI Digital)", "https://digital.wpi.edu/concern/etds/qf85ng84b"), ("Defense slides", "https://www.canva.com/design/DAHHO9A5Co4/F7GTm5tFmh6Uon5VDwj4wQ/view"), ("Research portfolio (PDF)", "/docs/Divam_Trivedi_Research_Portfolio.pdf")],
    blocks=[
     ("Motivation", [("p", "Nursing work is full of repetitive but critical tasks: delivering food, organizing supplies, adjusting devices. Existing robots either need constant teleoperation or rely on data-hungry learning that is slow to retrain. I wanted task-level autonomy that stays modular and easy to extend to new objects."),
                     ("todo", "Photo: IONA platform (front and side views)")]),
     ("What I built", [("p", "IONA combines a Fetch Freight 100 base, two Kinova Gen3 7-DoF arms with Robotiq grippers and four RealSense cameras. I wrote all of the software: perception, navigation, task execution and the TCP/UDP link between the ROS Noetic robot computer and a ROS2 Humble workstation (RTX 3080, later ported to a Jetson AGX Orin)."),
                       ("ul", ["<b>Perception:</b> Detectron2 segmentation on a custom 18-object dataset (about 1,200 annotated images).",
                               "<b>Pose estimation:</b> two estimators, chosen per object (below).",
                               "<b>Navigation:</b> RTAB-Map visual SLAM with <code>move_base</code>, maps built once by teleoperation.",
                               "<b>Manipulation:</b> MoveIt and OMPL, with ArUco markers for tables and shelves.",
                               "<b>Safety:</b> MMPose tracks people at about 15 Hz; the arms pause and retract when a person moves quickly nearby."]),
                       ("iona3d",),
                       ("todo", "Diagram: system architecture (perception, planning, control, hardware)")]),
     ("Two pose estimators, one precise and one fast", [
        ("table", ["", "PoseMate", "LazyPose"], [
            ["Built on", "NVIDIA FoundationPose", "Median mask pixel + depth, PCA on the mask"],
            ["Inputs", "RGB-D, mask, scanned mesh", "RGB-D, mask"],
            ["Output", "Full 6-DoF pose", "3D position + planar yaw"],
            ["Speed", "10 s for one object, ~3.5 s per extra", "about 4 Hz"],
            ["Accuracy", "X &lt;0.65, Y &lt;0.6, Z &lt;1.15 cm; rotation &lt;5°", "Planar &lt;1 cm, depth &lt;2.5 cm, yaw &lt;3°"],
            ["Limit", "Needs a mesh", "Needs a dominant axis; weak under occlusion"]]),
        ("p", "Estimates are averaged over five frames. PoseMate discards any pose that fails depth or mesh-overlap checks; if LazyPose's estimates disagree by more than 0.5 cm or 5°, it falls back to PoseMate."),
        ("todo", "Figure: PoseMate vs LazyPose example outputs")]),
     ("Results", [("p", "Tested in a mock hospital environment. Numbers are from my trial logs."),
                  ("table", ["Task", "What the robot does", "Result"], [
                      ["Pick-and-place", "Scan, pick food and medical items, place in a tray", "179 / 200 trials, 18 objects"],
                      ["Navigation", "Point-to-point goals in a mapped room", "24 / 30 trials"],
                      ["Human-aware stop", "Pause and retract near fast-moving people", "Demonstrated"],
                      ["Shelf organization", "Move a glove box to a marked location", "Demonstrated"],
                      ["Device manipulation", "Turn a suction regulator knob", "Demonstrated"]]),
                  ("p", "Failures: of 21 pick-and-place failures, 10 were perception, 6 manipulation and 5 system. Of 6 navigation failures, 3 had the wrong orientation, 2 the wrong location and 1 an unresolved path."),
                  ("todo", "Video or photo strip: pick-and-place, shelf organization, suction regulator")]),
     ("What it costs, honestly", [("ul", ["Every object needs a scanned mesh and a trained detector (about 25 minutes per new object).", "Every task needs a hand-written action script.", "Navigation was tested in one mapped room.", "Deformable objects such as the glove box break the rigid-object assumption.", "No nurse usability study yet."]),
                                  ("callout", "Removing the per-object and per-task setup is the problem I want to work on next: first-encounter pick-and-place with no mesh, and a planner that composes actions from the robot's primitives.")]),
    ])

PAGES["sfm-reconstruction"] = dict(
    title="SfM-Based 3D Reconstruction Using Robotic Perception", sub="My B.E. thesis, done at IISc: a mobile robot that fuses camera and LiDAR, drives to an object, circles it and reconstructs it in 3D on its own.",
    desc="B.E. thesis at IISc: camera-LiDAR fusion and LiDAR-visual SLAM on a mobile robot for autonomous 3D reconstruction.",
    facts=[("When", "Nov 2023 – Jun 2024"), ("Where", "AI & Robotics Lab, IISc Bangalore"), ("Supervisor", "Prof. Suresh Sundaram"), ("B.E. guide", "Dr. Rajani Katiyar, RVCE"), ("Hardware", "FLIR camera, Velodyne VLP-32, BotSync Copernicus base, Jetson Nano")],
    links=[("B.E. thesis (PDF)", "/docs/BE_Thesis.pdf"), ("IISc internship report", "https://drive.google.com/file/d/1gv3Jq74dP7yHyACX2JX-Noy7Lm084s9o/view?usp=sharing"), ("Research portfolio (PDF)", "/docs/Divam_Trivedi_Research_Portfolio.pdf")],
    blocks=[
     ("What the robot does", [("p", "The whole inspection runs without a person in the loop:"),
                              ("ul", ["Navigate to a target object.", "Circle it for a full 360°, capturing 120 images.", "Relocalize with LiDAR-visual SLAM at 10 Hz.", "Reposition, then run dense 3D reconstruction."]),
                              ("todo", "Photo: the robot with the fixture, and the scene it scanned")]),
     ("Sensors and calibration", [("p", "I designed a custom fixture that mounts a FLIR monocular camera and a Velodyne VLP-32 LiDAR on a BotSync Copernicus base. Camera–LiDAR extrinsic calibration reached about 3 cm of alignment error at 3 m, and fusion runs at about 10 Hz on a Jetson Nano.")]),
     ("Reconstruction", [("p", "A Structure-from-Motion pipeline (COLMAP) produces the sparse model, followed by a dense reconstruction. I optimized the multi-threaded depth-fusion and reconstruction modules, cutting processing latency by 15% and reaching near real-time throughput on the Jetson."),
                         ("todo", "Figures: sparse reconstruction and dense reconstruction")]),
     ("Why it matters to me", [("p", "This was my first perception work on a mobile robot. It set up the questions I kept returning to at WPI: calibration, sensor fusion, and running perception on embedded hardware.")]),
    ])

PAGES["beamforming"] = dict(
    title="Irregular-Subarray Adaptive Beamforming", sub="Removing grating lobes from large phased arrays with polyomino-tiled subarrays, and building the adaptive beamformer on an FPGA.",
    desc="DRDO (LRDE) funded research: irregular polyomino subarrays and an SMI adaptive beamformer in VHDL on a Kintex-7 FPGA.",
    facts=[("When", "2022 – 2024"), ("Funding", "LRDE, DRDO Bangalore (CARS-87/RIV/2021)"), ("PI", "Dr. Nethravathi K A, RVCE"), ("DRDO", "Mr. Bhishm Tripathi, Sc E"), ("My batch", "2024")],
    links=[("Research portfolio (PDF)", "/docs/Divam_Trivedi_Research_Portfolio.pdf")],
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
     ("Outcome", [("p", "Two technical reports were delivered to DRDO and an FPGA paper was drafted. The project students went on to MS programs and now work at Samsung R&amp;D and Synopsys.")]),
    ])

PAGES["firebrand-tracking"] = dict(
    title="Stereo Vision for 3D Firebrand Tracking", sub="Tracking burning embers in 3D at 10 Hz, and estimating their temperature from a single camera.",
    desc="Calibrated stereo pipeline and two-color ratio pyrometry for firebrand tracking, Fire Protection Engineering, WPI.",
    facts=[("When", "Oct 2025 – Apr 2026"), ("Where", "Fire Protection Engineering, WPI"), ("Supervisor", "Prof. James Urban"), ("Tools", "Python, OpenCV, MATLAB, Pylon SDK")],
    links=[("Research portfolio (PDF)", "/docs/Divam_Trivedi_Research_Portfolio.pdf")],
    blocks=[
     ("Pipeline", [("p", "Two Basler ace2 cameras are triggered together with GigE Vision action commands. Intrinsics and stereo extrinsics are calibrated from about 20 checkerboard images per camera and 20 synchronized pairs. Firebrands are found with background subtraction and contour detection, matched across the pair and triangulated. A kinematic model then gives velocity and acceleration."),
                   ("ul", ["3D position error under 0.5 cm at 10 Hz against manually annotated ground truth.", "Validated with free-falling balls: a quadratic fit gave g = 9.78 m/s² against 9.81 m/s²."]),
                   ("todo", "Photo of the stereo rig, and a 3D trajectory plot")]),
     ("Two-color ratio pyrometry", [("p", "To get temperature from one camera, I imaged a blackbody source across an exposure sweep and found the range where the Bayer green-to-red ratio stays stable. Raw 12-bit frames were captured with the Pylon SDK and demosaiced with no gamma or color correction. A lookup table maps the ratio to temperature for objects between 600 and 1100 °C."),
                                    ("todo", "Figure: ratio calibration curve")]),
    ])

PAGES["vio"] = dict(
    title="Visual-Inertial Odometry: Classical vs. Learned", sub="Do more sensors and more data always help? A C++ MSCKF and a learned fusion model, benchmarked against single-sensor baselines.",
    desc="MSCKF visual-inertial odometry in C++ and a learned vision+IMU fusion model trained on a synthetic Blender dataset.",
    facts=[("When", "Dec 2024 – Jan 2025"), ("Language", "C++ (MSCKF), Python (learning)"), ("Benchmark", "EuRoC MH_01_easy")],
    links=[("GitHub", GH + "/Deep_Undeep_VIO.git")],
    blocks=[
     ("Classical", [("p", "An MSCKF filter in C++ with analytic Jacobians for state linearization and covariance propagation. It reaches 5.14 m RMSE ATE on EuRoC MH_01_easy and runs stably at 30 Hz on a laptop CPU, 18% faster than my Python prototype.")]),
     ("Learned", [("p", "I synthesized a 10,000+ frame vision+IMU dataset in Blender (a textured planar surface with simulated camera and IMU) over six training and three held-out trajectories, and trained three models."),
                  ("table", ["Method", "Input", "Model"], [["Vision-only", "Camera images", "CNN predicting relative pose"], ["IMU-only", "IMU, 10-frame window", "BiLSTM"], ["Visual-inertial", "Both", "Fused network"]]),
                  ("todo", "Figure: training and test trajectories, and the Blender scene")]),
     ("The finding", [("callout", "The learned fusion model beat vision-only (17.92 m to 12.17 m RMSE ATE on the infinity trajectory), but the IMU-only model beat the fused model on every held-out trajectory (8.91 m)."),
                      ("p", "Naive concatenation of modalities can hurt. That points to uncertainty-aware fusion, where the model learns when to trust each sensor, as the next step.")]),
    ])

PAGES["act-imitation"] = dict(
    title="Imitation Learning for Peg Insertion", sub="Action Chunking Transformers on a UR10 in MuJoCo: shape coverage mattered more than the number of demonstrations.",
    desc="ACT imitation learning for peg insertion on a UR10 in MuJoCo, plus DDPG and A3C implemented from scratch.",
    facts=[("When", "Feb – May 2025"), ("Robot", "UR10, MuJoCo"), ("Methods", "ACT, DDPG, A3C (PyTorch)")],
    links=[],
    blocks=[
     ("Setup", [("p", "The task is to insert a peg into a cube-shaped or tetrahedron-shaped hole with 1 cm randomization of the starting position. Demonstrations come from a scripted policy, and each policy is tested on repeated trials."),
                ("p", "Before this I implemented DDPG and A3C from scratch to train UR10 pick-and-place policies, reaching about 85% success in simulation. Tuning reward shaping and observations roughly halved policy variance across randomized object placements."),
                ("todo", "Photo or GIF: UR10 in MuJoCo performing the insertion")]),
     ("Results", [("table", ["Training demonstrations", "Total", "Tetrahedron test", "Cube test"], [
                    ["50 cube", "50", "0 / 15", "11 / 15"], ["100 cube", "100", "4 / 15", "13 / 15"], ["50 cube + 50 tetrahedron", "100", "10 / 15", "12 / 15"]]),
                  ("callout", "Doubling cube-only demonstrations barely helped the tetrahedron. Adding tetrahedron demonstrations did, with the same total. Shape coverage, not demonstration count, was what was missing.")]),
    ])

PAGES["crazyflie"] = dict(
    title="CrazyFlie 2.0 Control, Sim-to-Real", sub="Cascaded PD and LQR control with polynomial trajectories, flown on a real quadrotor without motion capture.",
    desc="Cascaded PD and LQR controllers for a CrazyFlie 2.0 quadrotor, validated in simulation and on hardware using only onboard sensing.",
    facts=[("When", "Dec 2024 – Feb 2025"), ("Control", "PD attitude, LQR position"), ("Sensing", "Onboard IMU + optical flow")],
    links=[],
    blocks=[
     ("What I built", [("p", "Cascaded PD attitude and infinite-horizon LQR position controllers with polynomial trajectory generation. State feedback comes from the onboard IMU and optical flow, so the vehicle flies stable hover and figure-8 trajectories with no external motion capture."),
                       ("table", ["", "Simulation", "Physical drone"], [["Tracking error", "3 cm", "9 cm"], ["Overall RMSE", "—", "0.09 m (x 0.01, y 0.01, z 0.09)"], ["Trajectory error (mean / max / final)", "—", "0.09 / 0.14 / 0.05 m"]]),
                       ("p", "Most of the physical error is in height (z), which is where optical-flow-based estimation is weakest."),
                       ("todo", "Video: figure-8 flight, sim and real")]),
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
