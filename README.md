# Purchase Order Item Categorization Challenge  
*Aajil Accelerate – Data Science & AI Internship*

---

## 📌 Overview
This project addresses the task of **categorizing unstructured, multilingual (Arabic + English) purchase order item descriptions** into logical groups. The goal is to uncover **spending patterns** and **identify anomalies** to support better credit decisions and procurement analysis.

The focus is not only on final accuracy but on **documenting the thought process, iterations, and trade-offs** — as requested in the challenge.

---

## 🚀 Approach & Methodology

### 1. Data Loading & Cleaning
- Loaded the provided Excel dataset (`purchase-order-items.xlsx`).  
- Normalized text:
  - Applied Unicode normalization (NFKC) to fix Arabic presentation forms (e.g., `ﻣ ﺳ` → `مس`).  
  - Removed Arabic diacritics and tatweel.  
  - Unified variants (e.g., `أ/إ/آ → ا`, `ى → ي`).  
  - Standardized Arabic-Indic digits (`١٢٣٤` → `1234`).  
- Created multiple text streams:
  - `text_raw` → original text.  
  - `text_for_emb` → normalized text for embeddings (Arabic stays Arabic, English stays English).  
  - `text_for_rules` → translated/normalized text for keyword rules.  

### 2. Embedding Generation
- Used **multilingual-e5-base** sentence transformer model.  
- Encoded item descriptions into 768-dim vectors with `"passage: "` prefix.  
- Normalized embeddings for cosine similarity.

### 3. Clustering Approaches
We experimented with **multiple clustering methods** to illustrate iteration:

1. **PCA + KMeans (sklearn)**  
   - Tried `k=5–20`, evaluated with silhouette score.  
   - Some interpretable clusters emerged (PVC, Rebar, Cables), but many forced groupings.

2. **PCA + DBSCAN (sklearn)**  
   - Density-based approach.  
   - Silhouette remained low, with ~40% noise → unsuitable due to varying density.

3. **UMAP + HDBSCAN (final choice)**  
   - Reduced embeddings to 15D using UMAP (cosine metric).  
   - Clustered with HDBSCAN, which allows variable density and labels noise.  
   - Produced clean, interpretable groups.

### 4. Cluster Interpretation
- Applied **class-based TF-IDF** to extract top terms per cluster.  
- Mapped clusters to business categories:  
  - Rebar / Steel  
  - Sheet Metal  
  - Pipes & Fittings  
  - Electrical Cables  
  - Bearings & Mechanical  
  - Construction Materials  
  - Noise / Misc (uncategorized items)  

### 5. Spend Analysis
- Aggregated `Total Bcy` (final spend amount) per cluster.  
- Calculated proportions of total spend.  
- Found that **Rebar/Steel dominates (~65% of spend)**, followed by Sheet Metal and Pipes.  
- Produced bar and pie charts for visualization.

### 6. Anomaly Detection
- Used **outlier detection per category** (IQR method).  
- Highlighted unusually high/low spend line items.  
- Example: Rebar cluster had consistent purchases around 10–20k Bcy, but one outlier at 250k Bcy → possible bulk contract or data error.

---

## 📊 Results & Insights
- **Patterns**:
  - Spend is heavily concentrated in **Rebar/Steel**.  
  - Purchases split by vendor (`سابك`, `اتفاق`, `وطني`), indicating vendor dependence.  
  - Clustered items by **size (8mm, 10mm, 12mm)** show standardization in orders.  

- **Anomalies**:
  - Several line items flagged as outliers by spend amount.  
  - Noise cluster contains OCR artifacts and single-unit tokens (“mm”, “ﻣ ﺳ”).  
  - ~8% of rows missing `Item Name`.  

---

## 🔮 Future Improvements

- Incorporate LLM-based zero-shot classification to directly map items into categories.

- Build a hybrid pipeline: rules for high-precision matches, embeddings for the rest.

- Standardize units & quantities (normalize mm, inch, kg).

- Deploy as a service with real-time categorization API.
