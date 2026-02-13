# ⚡ ResiliNet 6G Social Protocol

### AI-Driven Network Optimization with Web3 Incentives

ResiliNet is a futuristic Software-Defined Network (SDN) simulation designed for the YANTRA 26 Hackathon. It solves the problem of network congestion in critical infrastructure (hospitals, schools) by combining AI-based Deep Packet Inspection with Web3 Financial Incentives.

Instead of static throttling, ResiliNet creates a Bandwidth Marketplace where an AI Guardian negotiates with users to voluntarily yield bandwidth during emergencies in exchange for crypto tokens ($RNET).

---

## 🚀 Key Features

### 1. 🤖 Autonomous AI Guardian (Live Mode)

 Real-Time Simulation Synchronized with IST (Indian Standard Time). Traffic curves follow realistic physics (MorningEvening peaks).
 Self-Healing Network The AI automatically detects latency spikes at critical nodes (e.g., VIT Health Centre) and executes Social Slicing to rectify it without human intervention.
 Predictive Modeling Displays a 24-hour traffic forecast using deterministic algorithms.

### 2. 🎛️ Manual Control Center (Simulator Mode)

 Operator Control Manually inject traffic loads (Gaming vs. Critical) to stress-test the network.
 Visual Proof Watch the status turn from STABLE to CRITICAL FAILURE and trigger the AI solution manually.
 Deep Packet Inspection (DPI) View real-time breakdown of protocols (UDP, TCP, DICOM) and how the AI compresses them.

### 3. 📍 3D Digital Twin (Pydeck)

 Interactive Map A layered 3D visualization of the VIT Vellore Campus.
 Dynamic Coloring Buildings change color based on network health (Red = Critical, Green = Optimized).
 Data Flow Arcs Visualizes traffic congestion paths between residential blocks and critical infrastructure.

### 4. 🏦 Integrated DeFi Economy

 Node Wallet Simulate a Web3 wallet (0x71...9A2).
 Staking & Yield Users can Stake tokens to become Guardian Nodes.
 Incentive Layer The system automatically pays $RNET tokens to users who help decongest the network during crises.

---

## 🛠️ Tech Stack

 Core Engine Python 3.10+
 Frontend Framework Streamlit (Custom CSS for GlassmorphismGemini UI)
 Geospatial Visualization Pydeck (Deck.gl) for 3D mapping.
 Data Analytics Plotly Graph Objects & Pandas.
 Simulation Logic NumPy (Deterministic Physics Modeling).
 Time Sync Pytz (AsiaKolkata Timezone).

---

## 📦 Installation & Setup

1. Clone the Repository
```bash
git clone httpsgithub.comyourusernameResiliNet.git
cd ResiliNet

```


2. Install Dependencies
ResiliNet requires specific libraries for the 3D map and dashboard.
```bash
pip install streamlit pandas numpy plotly pydeck pytz

```


3. Run the Application
```bash
streamlit run app.py

```


4. Access the Dashboard
The app will open automatically in your browser at `httplocalhost8501`.

---

## 📖 Usage Guide

Step 1 The Intro

 Wait for the Blade Slice animation to complete and reveal the RESILINET logo.

Step 2 Choose Your Mode

 🎛️ MANUAL SIMULATION Best for demos. Use sliders to force the network into a Critical state (Red). Click EXECUTE SOCIAL SLICE to see the AI fix it and reward your wallet.
 🤖 LIVE AI GUARDIAN Best for idle display. The AI monitors real-time traffic based on the actual clock time. If you run this at 800 PM (Peak Time), you will see the AI actively slicing traffic.

Step 3 DeFi Interaction

 Go to the DeFi Liquidity tab in Live Mode to Stake or Withdraw your fake $RNET tokens to simulate the economic model.

---

## 🔮 Future Roadmap

 Hardware Integration Deploying the Python logic onto Raspberry Pi 5 nodes acting as local 5G Small Cells.
 Real Blockchain Migrating the simulated ledger to the Polygon (Matic) testnet for actual ERC-20 token transactions.
 LoRaWAN Backup Adding a low-frequency emergency signal layer for when the main 6G grid fails completely.

---

## 👥 Team Orange (YANTRA 26)

 Lead Developer Kumar Sahil (23BEC0369)
 Domain Electronics & Communication (ECE)
 Focus AIML in Telecommunications

 Building a network that cares.