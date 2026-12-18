# AI Model Documentation

The AI module (`backend/app/modules/ai/`) turns raw user complaints into structured operational intelligence through three focused components:

## 1. Issue Classifier (`classifier.py`)
- **Goal**: Map free-text report title + description (+ optional asset category context) into standardized maintenance categories:
  `electrical`, `network_wifi`, `av_projector`, `lab_equipment`, `hvac`, `plumbing`, `furniture_civil`, `software_it`, `other`.
- **Stage 1 (Pilot MVP)**: Deterministic keyword/rule baseline + TF-IDF + Logistic Regression trained on seeded campus incident data.
- **Stage 2 (Scale)**: Fine-tuned lightweight transformer / zero-shot embedding classifier with confidence calibration.
- **Output**: `{ category, confidence, suggested_trade }`.

## 2. Duplicate Detection (`duplicate_detection.py`)
- **Goal**: Prevent 10 students from creating 10 separate work orders for the same broken projector or dead lab Wi-Fi AP.
- **Algorithm**:
  1. Candidate retrieval: fetch open/in-progress reports from the **same `asset_id`** or **same `location_id`** within a 7-day window.
  2. Semantic similarity: compute cosine similarity over text embeddings (TF-IDF character/word n-grams in MVP; sentence-transformers in Stage 2).
  3. Thresholding:
     - `>= 0.82` on same asset → auto-flag as likely duplicate & suggest linking to existing `WorkOrder`.
     - `0.65 – 0.81` → surface "Possible Related Reports" to supervisor during triage.

## 3. Priority Prediction (`priority_prediction.py`)
- **Goal**: Rank urgency (`low`, `medium`, `high`, `critical`) for SLA routing.
- **Signals**:
  - Safety/hazard keywords (`sparking`, `burning smell`, `water leak near panel`, `shock`) → immediate `critical`.
  - Asset criticality (`critical` server/lab equipment vs. `low` chair).
  - Duplicate report count (e.g., 5+ reports on same classroom projector raises urgency).
  - Historical failure frequency of the asset in the past 30 days.

## 4. Human-in-the-Loop Feedback
Every time a supervisor overrides an AI category, merges/unmerges a duplicate, or adjusts priority, the correction is logged so future model retrains improve on real campus language.
