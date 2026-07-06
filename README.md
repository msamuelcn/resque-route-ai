# 🛰️ ResqueRoute

### Next-Gen Decision Intelligence for Hyper-Local Disaster Response and Resource Dispatch

[![Deployed Link](https://img.shields.io/badge/Live_Demo-Streamlit-FF4B4B?logo=streamlit&style=for-the-badge)][DEPLOYED_LINK]
[![Demo Video](https://img.shields.io/badge/Demo_Video-Watch_Now-red?logo=youtube&style=for-the-badge)][VIDEO_LINK]

---

## 📌 Executive Summary
During severe typhoons and flash floods, traditional emergency response models collapse under an information paradox: there is an overwhelming surge of fragmented, unstructured citizen communications (SMS, social media distress posts) combined with a critical shortage of verified operational intelligence.

**ResqueRoute** is a zero-cost, serverless Decision Intelligence platform designed to bridge this gap. It instantly digests chaotic raw citizen feeds, transforms them into structured geo-coordinates and urgency vectors using LLMs, and maps them directly onto flood-resilient infrastructure layouts—safeguarding lives when every second counts.

---

## ❌ The Problem: The Disaster Information Bottleneck
1. **Context-Blind Routing:** Traditional emergency dispatchers route evacuees to the nearest building on a grid, ignoring whether that structure is a single-story community hall already underwater or a safe multi-story complex.
2. **The Unstructured Data Trap:** Disaster distress signals are highly unstructured texts containing human panic. Manually verifying, sorting, and geolocating these records takes emergency personnel hours they do not have.
3. **Demographic Blindspots:** Coordination teams lack instant visibility into localized densities of highly vulnerable groups (the elderly, infants, or disabled citizens) during flash deployments.

---

## 🚀 Our Solution: The ResqueRoute Engine
ResqueRoute approaches the challenge by establishing an automated, real-time context extraction pipeline that turns unstructured raw text into immediate dispatch logistics.

### Key Features
* **AI Distress Parser:** Strips conversational noise out of raw citizen text to instantly extract precise location coordinates, severe hazards, and family count parameters.
* **Context-Aware Structural Routing (USP):** Dynamically filters and favors multi-story concrete structures (`amenity=school`) over vulnerable single-story structures during active flood surges.
* **Vulnerability Overlay:** Integrates UN OCHA subnational census patterns to highlight and prioritize emergency assets toward high-density clusters of children and elderly residents.
* **Serverless Scale Blueprint:** Engineered to scale to absolute zero maintenance costs when idle, and immediately handle spikes of thousands of requests concurrently during a climate crisis.

---

## 🖼️ Wireframes & Dashboard Mockup

The interface is structured as a low-latency tactical emergency console designed for rapid triage under pressure.

```text
+--------------------------------------------------------------------------------------------------+
| 🛰️ ResqueRoute Commander Dashboard                              [ LIVE STATUS: ACTIVE EMERGENCY ]|
| Active Incidents: 42 (Unresolved)  |  Safe Shelter Capacity: 68%  | Updated: Real-time (2026)    |
+--------------------------------------------------------------------------------------------------+
|                                                 |                                                |
|  🗺️ SPATIAL DISPATCH & MAP VIEW                 |  🔔 INCOMING AI DISPATCH QUEUE                 |
|                                                 |                                                |
|  [!] CRITICAL PIN: Rosario Sector               |  [ID: 104] ⚠️ CRITICAL - 2 mins ago             |
|   │   Coordinate: [14.5812, 121.0634]            |   Raw text: "Water rising rapidly, 2 seniors   |
|   ▼ Safe Path Routing Calculated                 |   trapped on 2nd floor near bridge."           |
|  [H] TARGET SHELTER: Pasig Central School       |   ──────────────────────────────────────────   |
|   │   Status: Multi-story / High ground         |   Parsed Coordinates: [14.5812, 121.0634]      |
|   │   Capacity: Available                       |   Assigned Destination: Pasig Central School   |
|   └─► Dispatching Watercraft Team Alpha         |   [ APPROVE DISPATCH ROUTE ]  [ RE-ROUTE ]     |
|                                                 |                                                |
| ─────────────────────────────────────────────── | ────────────────────────────────────────────── |
|  📊 URBAN INFRASTRUCTURE METRIX (OSM Data)       |  👥 REGIONAL VULNERABILITY OVERLAY (UN HDX)     |
|  - Pasig Central School: 120/500 pax (Safe)      |  - Rosario District: High Density Elderly      |
|  - Rosario Barangay Gym: FLOOD RISK WARNING      |  - Santolan District: High Infant Density      |
+--------------------------------------------------------------------------------------------------+
```
